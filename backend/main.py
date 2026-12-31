# ============================================================
# Krishi Mitra — Backend API
# Framework: FastAPI | AI: Ollama (qwen:14b)
# Database: PostgreSQL | ORM: SQLAlchemy
# ============================================================
# Modularization status:
#   ✅ weather    → routes/weather.py    + services/weather_service.py
#   ✅ mandi      → routes/mandi.py      + services/mandi_service.py
#   ✅ fertilizer → routes/fertilizer.py + services/fertilizer_service.py
#   ✅ chatbot    → routes/chatbot.py    + services/chatbot_service.py  (async)
#   ✅ auth       → routes/auth.py
#   ✅ profile    → routes/profile.py
#   ✅ search     → routes/search.py     + services/search_service.py
#   ⚠️  chat.py   → REMOVED (duplicated /ask from chatbot.py, caused route conflict)
# ============================================================

import asyncio
import logging
import os
import stat
from pathlib import Path

import anyio
from dotenv import load_dotenv
from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse
from fastapi.staticfiles import StaticFiles
from starlette.responses import Response
from starlette.types import Scope
import uvicorn

load_dotenv()

# Quieter HuggingFace loads (skip telemetry round-trips on model init)
os.environ.setdefault("HF_HUB_DISABLE_TELEMETRY", "1")

# Configure logging BEFORE importing any router: modules that call
# logging.getLogger() at import time must inherit our handler, not the root
# default that prints unformatted WARNING+ only.
from backend.utils.logging_config import setup_logging

setup_logging()
log = logging.getLogger(__name__)

from backend.routes import cart  # ensure CartItem model registered before create_all
from backend.utils.security import (
    RequestContextMiddleware,
    SecurityHeadersMiddleware,
    api_docs_urls,
    assert_secrets_configured,
)

# Fail fast in production if JWT_SECRET / ADMIN_PASS are unset or still the
# public repo defaults. Raises here, before any router is mounted, so a
# misconfigured deploy never serves a request with a forgeable token.
assert_secrets_configured()

BASE_DIR = Path(__file__).resolve().parents[1]
APP_HOST = os.getenv("APP_HOST", "0.0.0.0")
APP_PORT = int(os.getenv("APP_PORT", "8000"))
DEBUG    = os.getenv("DEBUG", "true").lower() == "true"

# (An earlier build copied a Janmashtami image in from a hardcoded path on
# one developer's D: drive. It could never resolve on Render, and the
# festival it served ended on 5 Sep 2026. Festival art is uploaded through
# /admin now and lands in frontend/images/festivals/.)

from backend.database.db import MandiPrice, get_db, init_db

from backend.database.db import engine, Base

# ── Routers ──────────────────────────────────────────────────
from backend.routes.weather    import router as weather_router
from backend.routes.mandi      import router as mandi_router
from backend.routes.fertilizer import router as fertilizer_router
from backend.routes.chatbot    import router as chatbot_router
from backend.routes.auth       import router as auth_router
from backend.routes.profile    import router as profile_router
from backend.routes.search     import router as search_router   # NEW
from backend.routes.cart       import router as cart_router     # CART
from backend.routes.order      import router as order_router    # ORDER

from backend.services.weather_scheduler import start_scheduler  # WEATHER CACHE
from backend.services.mandi_scheduler   import start_scheduler as start_mandi_scheduler  # MANDI CACHE
from backend.services.gsc_scheduler     import start_scheduler as start_gsc_scheduler  # GSC RECRAWL SWEEP
from backend.services.ganna_mill_scheduler import start_scheduler as start_mill_scheduler  # SUGAR-MILL REGISTER
from backend.services.poultry_scheduler   import start_scheduler as start_poultry_scheduler  # NECC EGG RATES
from backend.services.news_auto_scheduler import start_scheduler as start_news_scheduler  # AI NEWS AUTO-PILOT
from backend.routes.news_curate import router as news_curate_router  # AI NEWS AUTO-PILOT & FUNNEL
from backend.routes.festival import router as festival_router  # FESTIVAL WISHES MANAGEMENT

app = FastAPI(
    title="KrashiMitra API",
    description="Hindi-first Agriculture Intelligence Platform for Indian Farmers",
    version="0.1.0",
    **api_docs_urls(),
)

# ── Response compression ─────────────────────────────────────────────
# Added first (only the ETag layer, which re-emits the body as one message,
# sits inside it) => innermost, so it sees a route's response as one whole body
# message and can set a real Content-Length. Sitting it outside either
# BaseHTTPMiddleware below would mean compressing an already-streaming
# response, which drops Content-Length and forces chunked transfer on every
# page Netlify's CDN caches.
#
# Why this exists at all: Render suspended the workspace on 16 Aug 2026 for
# blowing the 5 GB/month bandwidth cap, and nothing here had ever compressed
# a response. Hindi is the worst case for that — Devanagari is 3 bytes per
# character in UTF-8, and _doc() inlines a 43 KB CSS blob into every
# server-rendered page. A measured article page is 106,601 bytes raw against
# 18,971 gzipped: a 5.6x multiplier applied to the whole /bhav + /naksha +
# /ganna + /sawal + /product tree, all of which Netlify proxies to Render.
#
# Level 6 rather than the library default of 9: on a free instance CPU is the
# scarce resource, and 9 buys a couple of percent for several times the work.
# Images and PDFs off the static mounts get compressed too for no real gain,
# which is a few wasted milliseconds on paths the production domain serves
# from Netlify anyway — not worth a content-type allowlist to dodge.
from fastapi.middleware.gzip import GZipMiddleware

# ETag + 304 for server-rendered pages, so the edge re-checking an unchanged
# page costs ~0.3 KB instead of the whole page. Added BEFORE gzip, i.e. inside
# it: the ETag is a hash of the uncompressed body. See
# backend/utils/conditional_get.py.
from backend.utils.conditional_get import ConditionalGetMiddleware

# Photo credits written into every page that shows a CC photograph, next to
# the work they credit. Added before ConditionalGet, i.e. inside it, so the
# ETag hashes the page as sent. See backend/utils/photo_credits.py.
from backend.utils.photo_credits import PhotoCreditMiddleware
from backend.utils.script_versions import SCRIPTS, script_version

app.add_middleware(PhotoCreditMiddleware)
app.add_middleware(ConditionalGetMiddleware)
app.add_middleware(GZipMiddleware, minimum_size=500, compresslevel=6)

# ── frontend/_redirects, on this origin ──────────────────────────────
# Netlify answered those 300-odd rules until 16 Sep 2026, when the site moved
# to Cloudflare DNS → Render and Netlify left the request path. 35 indexed URLs
# 404'd the moment it did. See backend/utils/netlify_redirects.py for what the
# file means and which rules are skipped as already-routed.
#
# Added here, second only to gzip, so it sits INSIDE the security-header and
# request-id middleware: a 301 it generates still carries both. It has to be
# middleware rather than a route because a forced rule must win against the
# static mount at "/" — otherwise /shop keeps serving frontend/shop.html.
from backend.utils.netlify_redirects import NetlifyRedirectMiddleware

app.add_middleware(NetlifyRedirectMiddleware)

# ── CORS ─────────────────────────────────────────────────────────────
from fastapi.middleware.cors import CORSMiddleware
from urllib.parse import urlparse

from backend.origin import backend_origin

raw_origins = os.getenv(
    "CORS_ORIGINS",
    ",".join([
        "https://krashimitra.in",
        "https://www.krashimitra.in",
        # Never hardcoded: Render reassigns this subdomain when the service is
        # recreated, and a stale value here would reject the browser's calls
        # from the app's own domain. See config/backend-origin.txt.
        backend_origin(),
        "http://localhost:5173",
        "http://localhost:3000",
        "http://127.0.0.1:5173",
        "http://localhost:8000",
        "http://127.0.0.1:8000",
    ]),
).split(",")

cors_origins = []
for origin in raw_origins:
    origin = origin.strip()
    if not origin:
        continue
    # Extract only scheme://netloc to ignore trailing slashes and paths
    try:
        parsed = urlparse(origin)
        if parsed.scheme and parsed.netloc:
            cors_origins.append(f"{parsed.scheme}://{parsed.netloc}")
        else:
            cors_origins.append(origin)
    except Exception:
        cors_origins.append(origin)

# In local development (not running on Render) also accept file:// pages
# (Origin header is the literal "null") and any LAN-IP host, so the frontend
# opened straight from disk or over the local network can reach the API.
# api-config.js treats the same hosts as "local" — localhost / 127.0.0.1 /
# 192.168.* / 10.* / 172.16–31.* — so keep both sides in sync.
IS_PROD = bool(os.getenv("RENDER"))
if not IS_PROD:
    cors_origins.append("null")  # file:// pages send Origin: null

# Remove duplicates while preserving order
cors_origins = list(dict.fromkeys(cors_origins))

# Accept any port for local dev (Live Server hops between 5500/5501/… when a
# port is busy). In dev this also covers LAN IPs so a phone on the same Wi-Fi
# can hit the API; in production only localhost is allowed via regex and the
# real origins come from the explicit allow_origins list above.
if IS_PROD:
    # Anchored: without ^...$ this would also be a prefix of hostile origins
    # like http://localhost.attacker.com (Starlette fullmatch()es today, but
    # don't leave the pattern depending on that).
    local_origin_regex = r"^http://(localhost|127\.0\.0\.1)(:\d+)?$"
else:
    local_origin_regex = (
        r"^https?://("
        r"localhost|127\.0\.0\.1|"
        r"192\.168\.\d{1,3}\.\d{1,3}|"
        r"10\.\d{1,3}\.\d{1,3}\.\d{1,3}|"
        r"172\.(1[6-9]|2\d|3[01])\.\d{1,3}\.\d{1,3}"
        r")(:\d+)?$"
    )

app.add_middleware(
    CORSMiddleware,
    allow_origins=cors_origins,
    allow_origin_regex=local_origin_regex,
    allow_methods=["*"],
    allow_headers=["*"],
    allow_credentials=True,
    expose_headers=["*"],
)

app.add_middleware(SecurityHeadersMiddleware)

# Added last => outermost. The request id must be set before anything else
# runs, so every log line from CORS handling inward carries it.
app.add_middleware(RequestContextMiddleware)

# Origin lock + per-IP flood guard. Outside the request-id/logging layer so a
# flood of refused requests costs no log line each, but inside the bandwidth
# meter so an attack still shows up on /admin/bandwidth. See
# backend/utils/edge_guard.py.
from backend.utils.edge_guard import EdgeGuardMiddleware

app.add_middleware(EdgeGuardMiddleware)

# Outside even that, so it counts the final bytes of every response — gzip'd
# bodies, redirects, errors — which is exactly what Render bills against the
# 5 GB/month cap. See services/bandwidth_meter.py and /admin/bandwidth.
from backend.services.bandwidth_meter import BandwidthMeterMiddleware

app.add_middleware(BandwidthMeterMiddleware)


@app.exception_handler(Exception)
async def unhandled_exception_handler(request: Request, exc: Exception):
    """Log the full traceback, return the house-format error envelope.

    Starlette's default turns an unhandled exception into a bare 500 with the
    traceback on stderr in a shape nothing else here uses. Farmers get the
    Hindi message; we get a request-id-tagged traceback to grep for. The
    exception detail is deliberately NOT echoed to the client — it leaks
    table names and file paths.
    """
    log.exception(
        "unhandled exception on %s %s", request.method, request.url.path
    )
    return JSONResponse(
        status_code=500,
        content={
            "success": False,
            "message": "सर्वर में कुछ गड़बड़ हुई। कृपया थोड़ी देर बाद पुनः प्रयास करें।",
            "data": {},
        },
    )


async def _warm_up_models():
    """
    Pre-load the sentence-transformer embedding model used by the semantic
    cache and RAG retriever. Without this, the FIRST /ask request pays the
    full cold-load cost (model download/load + first encode), which can
    exceed the 50s pipeline timeout — so the request dies before ever
    reaching Gemini. Runs in a background thread so boot isn't blocked.
    """
    def _load():
        from backend.config import get_setting
        if get_setting("cache_semantic_enabled", True):
            try:
                from cache.cache_engine import _get_model
                _get_model()  # loads cache embedding model
            except Exception as e:
                log.warning(f"⚠️ Cache model warm-up failed (non-fatal): {e}")
        else:
            log.info("[Cache] semantic disabled via CACHE_SEMANTIC_ENABLED=false — "
                  "skipping model warm-up (fuzzy text match only)")
        if not get_setting("rag_enabled", True):
            log.info("[RAG] disabled via RAG_ENABLED=false — skipping warm-up")
            return
        try:
            from rag.indexer import get_collection
            get_collection()  # loads ChromaDB (reuses cache's embedding model)
        except Exception as e:
            log.warning(f"⚠️ RAG model warm-up failed (non-fatal): {e}")

    await asyncio.to_thread(_load)
    log.info("🔥 Embedding models warmed up — first /ask will be fast.")


@app.on_event("startup")
async def startup():
    try:
        Base.metadata.create_all(bind=engine)   # ← create tables (cart, etc.)
        init_db()
        log.info("✅ Krishi Mitra database initialized.")
    except Exception as e:
        log.warning(f"⚠️ DB startup error (non-fatal): {e}")
    # Articles written in the admin panel live in Postgres; the file under
    # frontend/articles/ is a copy, and Render replaces the filesystem with a
    # fresh git checkout on every restart. Re-lay them now, before the first
    # request — sitemap.py, llms.txt, /articles/meta and the article hub all
    # read the directory, so a page that is not on disk is a page that has
    # silently left the site.
    try:
        from backend.database.db import SessionLocal
        from backend.services.article_publish import restore_all
        _db = SessionLocal()
        try:
            _r = restore_all(_db)
        finally:
            _db.close()
        if _r["restored"]:
            log.info(f"📰 {len(_r['restored'])} panel article(s) re-laid on disk: "
                     f"{', '.join(_r['restored'])}")
        for _f in _r["failed"]:
            log.warning(f"⚠️ Panel article not restored — {_f}")
    except Exception as e:
        log.warning(f"⚠️ Article restore skipped (non-fatal): {e}")
    # Say out loud where listing photos are going. Render's disk is wiped on
    # every redeploy, so an unconfigured bucket is a silent data-loss setting —
    # it is how every bazar photo posted before 14 Sep 2026 was lost, and
    # nothing in the logs ever said so.
    try:
        from backend.services import media_store
        if media_store.enabled():
            log.info("📦 Listing media → R2 at %s", media_store.public_url(""))
        else:
            log.warning("⚠️ R2 is not configured — listing photo uploads are "
                        "disabled in production (set R2_ACCOUNT_ID, "
                        "R2_ACCESS_KEY_ID, R2_SECRET_ACCESS_KEY, R2_BUCKET, "
                        "R2_PUBLIC_BASE). See backend/services/media_store.py.")
    except Exception as e:
        log.warning(f"⚠️ Media store check skipped (non-fatal): {e}")
    # Warm up embedding models in the background so the first question is fast
    asyncio.create_task(_warm_up_models())
    try:
        await start_scheduler()  # WEATHER CACHE — starts scheduler + immediate first fetch
    except Exception as e:
        log.warning(f"⚠️ Scheduler startup error (non-fatal): {e}")
    try:
        await start_mandi_scheduler()  # MANDI — daily fetch + immediate fetch if snapshot empty
    except Exception as e:
        log.warning(f"⚠️ Mandi scheduler startup error (non-fatal): {e}")
    try:
        await start_gsc_scheduler()  # GSC — daily /bhav staleness sweep + recrawl requests
    except Exception as e:
        log.warning(f"⚠️ GSC scheduler startup error (non-fatal): {e}")
    try:
        await start_mill_scheduler()  # /ganna — weekly sugar-mill register refresh
    except Exception as e:
        log.warning(f"⚠️ Mill register scheduler startup error (non-fatal): {e}")
    try:
        await start_poultry_scheduler()  # /pashupalan — daily NECC egg-rate fetch
    except Exception as e:
        log.warning(f"⚠️ Poultry scheduler startup error (non-fatal): {e}")
    try:
        await start_news_scheduler()  # AI NEWS AUTO-PILOT — 3-4 day staging & Day 5 fallback
    except Exception as e:
        log.warning(f"⚠️ News auto-pilot scheduler startup error (non-fatal): {e}")
    # MSP hides any crop it can't vouch for (unconfirmed figure, or a marketing
    # season past its valid_until). That silence is correct but invisible, so say
    # it out loud once at boot — otherwise a lapsed season is discovered by a
    # farmer seeing a missing block, not by us.
    try:
        from backend.services import msp as _msp
        _p = _msp.pending()
        if any(_p.values()):
            log.info(f"ℹ️ MSP block hidden for — unverified: {_p['unverified'] or '—'}; "
                  f"season expired: {_p['expired'] or '—'}; ending soon: {_p['ending'] or '—'} "
                  f"(fix in backend/data/msp_rates.json)")
    except Exception as e:
        log.warning(f"⚠️ MSP config check skipped (non-fatal): {e}")


@app.on_event("shutdown")
async def _flush_bandwidth_meter():
    # Render restarts the process on every deploy; without this the last
    # hour's byte counts would be lost each time.
    try:
        from backend.services.bandwidth_meter import flush
        await asyncio.to_thread(flush)
    except Exception as e:
        log.warning(f"⚠️ Bandwidth meter flush on shutdown failed: {e}")

# @app.post("/ask")
# async def ask(data: dict):
#     # Your logic here
#     return {"source": "manual", "answer": "Hello world", "cached": False}

# Register all routers
app.include_router(weather_router)
app.include_router(mandi_router)
app.include_router(fertilizer_router)
app.include_router(chatbot_router)
app.include_router(auth_router)
from backend.routes.account_delete import router as account_delete_router
app.include_router(account_delete_router)  # /account/delete/* — खाता हटाएँ (password + OTP)
app.include_router(profile_router)
app.include_router(search_router)   # NEW
app.include_router(cart_router)     # CART
app.include_router(order_router)    # ORDER
app.include_router(news_curate_router) # AI NEWS AUTO-PILOT & FUNNEL
app.include_router(festival_router)    # FESTIVAL WISHES DYNAMIC CONTROL
# NOTE: chat.py router deliberately NOT registered — chatbot.py has the full
# pipeline (Cache→RAG→Gemini→Ollama). chat.py was an older simplified version
# that duplicated POST /ask and caused routing conflicts.

from backend.routes import admin as admin_route
app.include_router(admin_route.router)

from backend.routes import share as share_route
app.include_router(share_route.router)  # OG link previews for shared mandi links

# Before bhav_route: its /bhav/{c_slug}/{x_slug} would otherwise swallow /bhav/api/ask.
from backend.routes import smart_search as smart_search_route
app.include_router(smart_search_route.router)  # स्मार्ट खोज — /bhav/api/ask price answer card

from backend.routes import bhav as bhav_route
app.include_router(bhav_route.router)   # SEO price pages (/bhav/*) + /bhav/sitemap.xml

from backend.routes import news_page as news_page_route
app.include_router(news_page_route.router)  # SSR Krashi News hub (/krashi_news, /krashi_news.html, /news)

from backend.routes import bazar as bazar_route
app.include_router(bazar_route.router)  # KRASHI BAZAR — social crop marketplace

from backend.routes import crop_calendar as crop_calendar_route
app.include_router(crop_calendar_route.router)  # मेरी फसल — crop calendar (stage timeline + tasks)

from backend.routes import alerts as alerts_route
app.include_router(alerts_route.router)  # 🔔 mandi bhav price alerts (web push)

from backend.routes import appeal as appeal_route
app.include_router(appeal_route.router)  # बेचना/खरीदना है — sell/buy appeals raised on /bhav pages

from backend.routes import dukanlisting as dukanlisting_route
app.include_router(dukanlisting_route.router)   # अपनी दुकान लिस्ट करें — login-gated, paid dealer subscriptions (/dukanlisting)

from backend.routes import pay as pay_route
app.include_router(pay_route.router)     # /pay hub + /pay/{source}/{key} payer pages (noindex); /donate → 410

from backend.routes import verify as verify_route
app.include_router(verify_route.router)  # /verify — blue-tick application + fee (noindex)


# /sponsor — the brand-facing media kit and rate card (English, on purpose).
# Held back until its figures have been verified by hand, so the module is
# gitignored and this import is allowed to fail: a clone without it boots
# normally and /sponsor simply 404s. Remove the guard when the page ships.
try:
    from backend.routes import sponsor as sponsor_route
    app.include_router(sponsor_route.router)
except ImportError:
    log.info("routes/sponsor.py absent — /sponsor is not served")

from backend.routes import product as product_route
app.include_router(product_route.router)  # SEO shop-product pages (/product/*) + /product/sitemap.xml

# Must follow product_route: krashi_dukan imports its card/hero CSS so the two
# catalogues render identically. A different business from both /product (our
# own catalogue) and /dukanlisting (/bhav ad slots) — see the module header.
from backend.routes import krashi_dukan as krashi_dukan_route
app.include_router(krashi_dukan_route.router)  # कृषि दुकान — local shop directory (/krashi_dukan/*)

# Must follow product_route for the same reason krashi_dukan does: rental
# imports its card/hero CSS so the equipment cards render identically to the
# product cards. No DB of its own — the registry is data/rental_equipment.json,
# read live by mtime (services/rental.py).
from backend.routes import rental as rental_route
app.include_router(rental_route.router)  # किराये की मशीनें — farm equipment hire (/rental/*)

from backend.routes import poultry as poultry_route
app.include_router(poultry_route.router)  # पशुपालन — /pashupalan/* (+ 301s from the old /farm/*)

from backend.routes import admin_dukan as admin_dukan_route
app.include_router(admin_dukan_route.router)   # /admin/dukan/* — shops, catalogue, prices, UPI collect

from backend.routes import admin_rental as admin_rental_route
app.include_router(admin_rental_route.router)   # /admin/rental/* — machine owners, rates, UPI collect

# /admin/sponsor/* — site sponsors, category exclusivity, UPI collect, kit links.
# Optional for the same reason /sponsor is: the section is self-contained and a
# deployment without it must still boot.
try:
    from backend.routes import admin_sponsor as admin_sponsor_route
    app.include_router(admin_sponsor_route.router)
except ImportError:
    log.info("routes/admin_sponsor.py absent — the sponsor panel is not served")

from backend.routes import admin_reports as admin_reports_route
app.include_router(admin_reports_route.router)  # /admin/bazar-reports — कृषि बाज़ार complaints queue

from backend.routes import admin_ledger as admin_ledger_route
app.include_router(admin_ledger_route.router)  # /admin/ledger/* — हिसाब: every payment, CSV for the CA

from backend.routes import admin_pay as admin_pay_route
app.include_router(admin_pay_route.router)  # /admin/pay/link — a signed one-off /pay/link/{token} with its QR

from backend.routes import admin_articles as admin_articles_route
app.include_router(admin_articles_route.router)  # /admin/articles/* — write and publish an article with no deploy

from backend.routes import admin_products as admin_products_route
app.include_router(admin_products_route.router)  # /admin/catalogue/* — add/edit /product catalogue items with no deploy

from backend.routes import credits as credits_route
app.include_router(credits_route.router)  # /articles/credits — Commons photo attribution the licences require (noindex)

# MUST follow credits: articles.py owns /articles/{slug}, which would otherwise
# swallow /articles/credits — FastAPI matches routes in registration order, and
# a path parameter matches anything.
from backend.routes import articles as articles_route
app.include_router(articles_route.router)  # /articles/meta + the article pages themselves

from backend.routes import naksha as naksha_route
app.include_router(naksha_route.router)  # /naksha, /naksha/{state}[/jile] + /map — state district maps

from backend.routes import zameen as zameen_route
app.include_router(zameen_route.router)  # /bigha-calculator — ज़मीन इकाई कैलकुलेटर (बीघा ↔ एकड़, per state)

from backend.routes import msp as msp_route
app.include_router(msp_route.router)  # /msp + /msp/{crop} — MSP rates per season, read against the week's mandi prices

from backend.routes import sawal as sawal_route
app.include_router(sawal_route.router)  # /sawal — removed 2026-09-28; every URL answers 410

from backend.routes import ganna as ganna_route
app.include_router(ganna_route.router)  # /ganna — cane SAP/FRP per state + /ganna/sitemap.xml

from backend.routes import sitemap as sitemap_route
app.include_router(sitemap_route.router)  # /sitemap.xml — generated from the pages/articles on disk

from backend.routes import llms as llms_route
app.include_router(llms_route.router)   # /llms.txt — AI-agent site guide, generated like the sitemap

from backend.routes import international as international_route
app.include_router(international_route.router)  # /international + /{cc} for every page tools/build_international.py writes

from backend.routes import health as health_route
app.include_router(health_route.router)  # /health (page + liveness), /health/checks, /health/data

# ── Run locally ──────────────────────────────────────────────────────
if __name__ == "__main__":
    uvicorn.run(
        "backend.main:app",
        host=APP_HOST,
        port=APP_PORT,
        reload=DEBUG,
    )



# ── Frontend mount ──────────────────────────────────────────────────
# Commented out root JSON route so it serves index.html instead
# @app.get("/")
# async def root():
#     return {
#         "app": "KrashiMitra",
#         "status": "API is running! 🌾",
#         "version": "0.1.0",
#         "message": "किसान का डिजिटल साथी",
#     }
#
# /health, /health/checks and /health/data now live in routes/health.py —
# see the header there for why /health stays database-free for the keep-alive
# ping while the same URL serves a full status page to a browser.

# Add this AFTER all app.include_router() lines, at the bottom
app.mount("/admin", StaticFiles(directory=BASE_DIR / "admin", html=True), name="admin")

# Bazar post photos/videos (uploads/bazar/*) — dir is created by routes/bazar.py
#
# CachedStaticFiles vs plain StaticFiles: the uploads directory holds only
# UUID-keyed files (bazar photos + avatars). A UUID filename is content-addressed
# by definition — the bytes at a given URL can never change — so immutable
# Cache-Control is correct and lets Cloudflare hold every uploaded file at the
# edge indefinitely. Without this, every feed scroll re-fetched the same bazar
# photo from Render and counted against the 5 GB/month bandwidth cap.
# The /uploads tree also holds two large PDFs (Sugarcane.pdf at 7.3 MB,
# Wheat.pdf at 973 KB) that previously had no cache header and hit Render
# fresh on every click.

# Extension → (browser Cache-Control, CDN-Cache-Control)
_UPLOADS_CACHE = {
    # Images — immutable (UUID filename, bytes never change at this URL)
    ".webp":  ("public, max-age=31536000, immutable",
               "public, max-age=31536000, immutable"),
    ".jpg":   ("public, max-age=31536000, immutable",
               "public, max-age=31536000, immutable"),
    ".jpeg":  ("public, max-age=31536000, immutable",
               "public, max-age=31536000, immutable"),
    ".png":   ("public, max-age=31536000, immutable",
               "public, max-age=31536000, immutable"),
    # Videos — also UUID-named, but Cloudflare free plan prohibits using it as a
    # video-streaming CDN (ToS §2.8). These land here only on the local disk
    # fallback (dev) — on production the IS_PROD block in bazar.py returns 503
    # for video when R2 is off. Still stamp the header so the dev server behaves
    # sensibly and there is no surprise if the rule ever changes.
    ".mp4":   ("public, max-age=31536000, immutable",
               "public, max-age=31536000, immutable"),
    ".webm":  ("public, max-age=31536000, immutable",
               "public, max-age=31536000, immutable"),
    ".mov":   ("public, max-age=31536000, immutable",
               "public, max-age=31536000, immutable"),
    # PDFs — large reference documents that change rarely; cache for 30 days
    # at the browser and 1 year at the edge (Cloudflare will serve stale on
    # cache miss anyway, but a stale-while-revalidate avoids a thundering herd
    # on a cache expiry for a 7 MB file).
    ".pdf":   ("public, max-age=2592000",
               "public, max-age=31536000"),
}


class CachedStaticFiles(StaticFiles):
    """StaticFiles that stamps Cache-Control + CDN-Cache-Control on uploads.

    Every file in the uploads tree is UUID-named and therefore content-addressed:
    the bytes at a given URL never change. `immutable` is safe for all media
    types and means Cloudflare can hold them at the edge indefinitely, so a
    returning visitor's feed scroll costs zero Render egress.
    """

    async def get_response(self, path: str, scope: Scope) -> Response:
        response = await super().get_response(path, scope)
        if response.status_code < 400:
            suffix = Path(path).suffix.lower()
            pair = _UPLOADS_CACHE.get(suffix)
            if pair:
                response.headers["Cache-Control"] = pair[0]
                response.headers["CDN-Cache-Control"] = pair[1]
        return response


app.mount("/uploads", CachedStaticFiles(directory=BASE_DIR / "uploads"), name="uploads")

# ── Clean URLs, the way Netlify serves them ─────────────────────────
# Every canonical core-page URL on this site is extensionless: sitemap.py
# emits /krashi_bajar, _redirects 301s /krashi_bajar.html onto it, and every
# SSR page the backend renders links to it that way (bhav.py, news_page.py,
# ecosystem.py, llms.py). Netlify resolves those natively from the .html file.
# Starlette's StaticFiles never appends ".html", so on THIS origin all of them
# came back as 404.html instead — invisible in production while Netlify sits
# out front, but it meant local dev 404'd on half the site, and a Netlify
# outage (11 Aug 2026) would 404 every canonical URL on the fallback origin.
#
# The plain path is looked up first, so a real file or a real directory always
# wins (/dukanlisting is a directory, not dukanlisting.html); only a path that
# would otherwise have 404'd is retried with ".html". Nothing that worked
# before changes, and no list of page names has to be kept in sync — a new
# .html file in frontend/ is reachable at its clean URL the moment it lands.
#
# Cache headers
# -------------
# Starlette's StaticFiles serves assets with NO Cache-Control by default,
# so Cloudflare's proxy treats every response as uncacheable at the edge —
# the 🟠 on the DNS record buys nothing if the origin does not opt in.
# Worse, .geojson is not in Cloudflare's default "always-cacheable"
# extension list (unlike .png/.js/.css which Cloudflare caches even without
# a header), so every district map fetch went straight through to Render.
#
# Images/fonts: 30-day immutable (the file content never changes at a URL;
#   a changed image gets a new filename or ?v= from the pages that embed it).
# GeoJSON:      7-day edge + browser cache (district boundaries rarely move,
#   and the 917 KB Andhra Pradesh file is the single largest non-image asset).
# JS/CSS:       1-day browser, 7-day edge (shell scripts like api-config.js
#   are already network-first in the service worker; edge caching is safe).
# HTML:         5-min browser, 3-hour edge + 1-day stale-while-revalidate.
#
# CDN-Cache-Control is the vendor-neutral header Cloudflare honours — it
# controls the edge TTL independently of the browser TTL in Cache-Control.
# It is the same header bhav.py already sends for every SSR page.

# File-extension → (browser Cache-Control, CDN-Cache-Control).
# Checked tail-first, so the first suffix match wins.
_STATIC_CACHE = {
    # images + fonts — immutable
    ".webp":   ("public, max-age=2592000, immutable",
                "public, max-age=2592000, immutable"),
    ".png":    ("public, max-age=2592000, immutable",
                "public, max-age=2592000, immutable"),
    ".jpg":    ("public, max-age=2592000, immutable",
                "public, max-age=2592000, immutable"),
    ".jpeg":   ("public, max-age=2592000, immutable",
                "public, max-age=2592000, immutable"),
    ".svg":    ("public, max-age=2592000, immutable",
                "public, max-age=2592000, immutable"),
    ".ico":    ("public, max-age=2592000, immutable",
                "public, max-age=2592000, immutable"),
    ".woff2":  ("public, max-age=2592000, immutable",
                "public, max-age=2592000, immutable"),
    ".woff":   ("public, max-age=2592000, immutable",
                "public, max-age=2592000, immutable"),
    # GeoJSON district boundaries
    ".geojson": ("public, max-age=604800",
                 "public, max-age=604800"),
    # scripts + stylesheets
    ".js":     ("public, max-age=86400",
                "public, max-age=604800"),
    ".css":    ("public, max-age=86400",
                "public, max-age=604800"),
    # static HTML (core pages like index.html, weather.html, etc.)
    # 3 h at the edge (was 1 h until 25 Sep 2026): these files change only
    # on a deploy, and their live numbers are fetched by JS, not baked in.
    ".html":   ("public, max-age=300",
                "public, max-age=10800, stale-while-revalidate=86400"),
}

# Scripts whose new version has to reach every visitor within minutes of a
# deploy, not a week later. The 7-day edge TTL above is fine for ordinary
# scripts and wrong for these three:
#   ads.js          the ad guards. After the 26 Nov 2026 deploy Cloudflare kept
#                   serving the 4 Oct copy, with no bot check at all, to every
#                   page except /bhav (the only page that asks for ads.js?v=),
#                   while AdSense had the account limited for invalid traffic.
#   drawer-menu.js  loads ads.js on every other page.
#   sw.js           a cache-name bump does nothing while the edge holds an old
#                   copy (seen 24 Oct: a 5-day-old sw.js).
# One hour at the edge, chosen against Render's 5 GB/month cap. Measured
# 26 Nov 2026: a refresh of all three costs ~1 KB when unchanged (Cloudflare
# revalidates with the ETag and gets a bodiless 304) and ~40 KB gzipped if it
# ever re-downloads in full. Hourly, across ~20 Cloudflare data centres, that is
# ~14 MB/month expected and under 0.6 GB/month even if every refresh were a
# full download. Ten minutes would have been six times that. After a deploy,
# old ad code is gone from every page within the hour.
_SHELL_SCRIPTS = frozenset({"ads.js", "drawer-menu.js", "sw.js"})
_SHELL_CACHE = ("public, max-age=300", "public, max-age=3600")
# Pages ask for ads.js and drawer-menu.js at ?v=<hash of their contents>
# (backend/utils/script_versions.py). At exactly that address the bytes never
# change, so they keep a long lifetime. Any other ?v= gets the short one: a
# page from another deploy must not pin this deploy's copy at its address.
_VERSIONED_CACHE = ("public, max-age=86400", "public, max-age=604800")


class CleanURLStaticFiles(StaticFiles):
    """StaticFiles that also serves `foo.html` at `/foo` and stamps
    Cache-Control + CDN-Cache-Control on every response."""

    async def get_response(self, path: str, scope: Scope) -> Response:
        if (
            path
            and scope["method"] in ("GET", "HEAD")
            and "." not in path.rsplit("/", 1)[-1]  # no extension asked for
        ):
            try:
                _full, found = await anyio.to_thread.run_sync(self.lookup_path, path)
                if found is None:
                    _full, as_html = await anyio.to_thread.run_sync(
                        self.lookup_path, f"{path}.html"
                    )
                    if as_html is not None and stat.S_ISREG(as_html.st_mode):
                        path = f"{path}.html"
            except OSError:
                pass  # unreadable or absurdly long — let StaticFiles answer it
        response = await super().get_response(path, scope)
        # Stamp cache headers on successful responses only — a 404 must not be
        # cached at the edge, or a missing file is a permanent absence.
        if response.status_code < 400:
            matched = False
            for ext, (browser, cdn) in _STATIC_CACHE.items():
                if path.endswith(ext):
                    name = path.replace("\\", "/").lstrip("/")
                    if name in _SHELL_SCRIPTS:
                        browser, cdn = _SHELL_CACHE
                        if (name in SCRIPTS and scope.get("query_string", b"")
                                == f"v={script_version()}".encode()):
                            browser, cdn = _VERSIONED_CACHE
                    response.headers["Cache-Control"] = browser
                    response.headers["CDN-Cache-Control"] = cdn
                    matched = True
                    break
            # The homepage ("/") and clean-URL requests ("/weather",
            # "/krashi_bajar") arrive here with an empty or extensionless
            # path — StaticFiles resolves them to index.html internally, but
            # `path` is still "" or "weather", so no extension matches above.
            # Fall back to the content-type to decide.
            if not matched:
                ct = response.headers.get("content-type", "")
                if "text/html" in ct:
                    b, c = _STATIC_CACHE[".html"]
                    response.headers["Cache-Control"] = b
                    response.headers["CDN-Cache-Control"] = c
        return response


# Serve the entire frontend directly at root
app.mount("/", CleanURLStaticFiles(directory=BASE_DIR / "frontend", html=True), name="frontend")