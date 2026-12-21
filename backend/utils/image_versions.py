# ============================================================
# backend/utils/image_versions.py
# KrashiMitra: new pictures at old addresses reach every visitor
#
# Site images are served with a one-year "immutable" cache header, so
# Cloudflare and browsers keep the bytes they first saw at an address. When a
# picture is replaced IN PLACE (same file name, new bytes), visitors keep
# seeing the old one until that cache is purged.
#
# This module gives each replaced picture a new address instead: every page,
# script or JSON response that names one of the files below gets "?v=N"
# appended to it on its way out (PhotoCreditMiddleware calls version_images).
# A new address is a cache miss everywhere, so the new picture is what loads,
# with no cache purge and no edit to the pages, builders or data files.
#
# To replace a picture in place later: add its path here (or raise its number
# if it is already here). Paths are relative to frontend/, without a leading
# slash.
# ============================================================

import re

# Replaced on 21 Dec 2026 (commit 398e270): product pictures with no known
# source, a few Commons photographs, and the article pictures cut from them.
VERSIONS = {p: 2 for p in (
    "images/Ganna/ganna-SAP.webp",
    "images/Pesticides/carbendazim.webp",
    "images/Pesticides/chlorocil.webp",
    "images/Pesticides/neem-oil.webp",
    "images/Pesticides/trichoderma-viride.webp",
    "images/animal_food/MilkoMore.webp",
    "images/animal_food/kapila.webp",
    "images/animal_food/khhal.webp",
    "images/animal_food/mineral-mixture-food.webp",
    "images/articles/DAP-guide-up-card.webp",
    "images/articles/DAP-guide-up.webp",
    "images/articles/MOP-guide-card.webp",
    "images/articles/MOP-guide.webp",
    "images/articles/beej-upchar-vidhi-card.webp",
    "images/articles/beej-upchar-vidhi.webp",
    "images/articles/body-chemical-fertilizers.webp",
    "images/articles/ganna-pricing-analytics-up-card.webp",
    "images/articles/ganna-pricing-analytics-up.webp",
    "images/articles/haldi-lagvad-sangli-card.webp",
    "images/articles/haldi-lagvad-sangli.webp",
    "images/articles/jaivik-khad-card.webp",
    "images/articles/jaivik-khad.webp",
    "images/articles/keet-niyantran-card.webp",
    "images/articles/keet-niyantran.webp",
    "images/articles/lahsun-thrips-baingani-dhabba-card.webp",
    "images/articles/lahsun-thrips-baingani-dhabba.webp",
    "images/articles/makka-guide-up-card.webp",
    "images/articles/makka-guide-up.webp",
    "images/articles/nano-urea-nano-dap-card.webp",
    "images/articles/nano-urea-nano-dap.webp",
    "images/articles/npk-complex-khad-guide-card.webp",
    "images/articles/npk-complex-khad-guide.webp",
    "images/articles/papita-ki-kheti-card.webp",
    "images/articles/papita-ki-kheti.webp",
    "images/articles/prakritik-kheti-jeevamrit-card.webp",
    "images/articles/prakritik-kheti-jeevamrit.webp",
    "images/articles/pyaj-kharif-kheti-bhandaran-card.webp",
    "images/articles/pyaj-kharif-kheti-bhandaran.webp",
    "images/articles/soyabean-pila-mozek-mp-card.webp",
    "images/articles/soyabean-pila-mozek-mp.webp",
    "images/articles/ssp-khad-guide-card.webp",
    "images/articles/ssp-khad-guide.webp",
    "images/articles/sulphur-gandhak-ki-kami-card.webp",
    "images/articles/sulphur-gandhak-ki-kami.webp",
    "images/articles/urea-ammonium-sulphate-can-tulna-card.webp",
    "images/articles/urea-ammonium-sulphate-can-tulna.webp",
    "images/articles/urea-bori-rate-subsidy-card.webp",
    "images/articles/urea-bori-rate-subsidy.webp",
    "images/articles/urea-chhidkav-ghol-matra-card.webp",
    "images/articles/urea-chhidkav-ghol-matra.webp",
    "images/articles/zinc-ki-kami-fasal-card.webp",
    "images/articles/zinc-ki-kami-fasal.webp",
    "images/fertilizers/DAP.webp",
    "images/fertilizers/MOP.webp",
    "images/fertilizers/NPK.webp",
    "images/fertilizers/SSP.webp",
    "images/fertilizers/Urea.webp",
    "images/fertilizers/ammonium-sulphate.webp",
    "images/fertilizers/micronutrient-mix.webp",
    "images/fertilizers/vermicompost.webp",
    "images/fertilizers/zinc_sulphate.jpg",
    "images/seeds/makka-hybrid-crop.webp",
    "images/seeds/onion-seed-nasik-red.webp",
    "images/seeds/soyabean-js-335.webp",
    "images/seeds/wheat-seed-HD-2967.webp",
    "images/seeds/wheat-seed-hd2967-card.webp",
    "images/tools/HTP-high-pressure-sprayer.webp",
    "images/tools/battery-sprayer-12V.webp",
    "images/tools/drip-irrigation-kit_1_acre.webp",
    "images/tools/khurpa.webp",
    "images/tools/mini-thermometer.webp",
    "images/tools/mrada-parikshan-kit.webp",
    "images/tools/neptune-16.webp",
    "images/tools/sprayer-battery-charger.webp",
    "images/tools/sprayer-parts-kit.webp",
    "images/tools/usb-rechargable-sprayer-12V.webp",
    "images/yojana/sinchai.webp",
)}

# An image path as pages, scripts and JSON write it: "/images/x.webp",
# "images/x.webp", "../images/x.webp" or "https://krashimitra.in/images/x.webp".
# Not when it already carries a query string.
_PATH_RE = re.compile(
    r"(?<![A-Za-z0-9_\-])(images/[A-Za-z0-9_\-./]+?\.(?:webp|jpe?g|png))(?![A-Za-z0-9_?])")


def _versioned(m: re.Match) -> str:
    path = m.group(1)
    n = VERSIONS.get(path)
    return f"{path}?v={n}" if n else path


def version_images(text: str) -> str:
    """Append ?v=N to every replaced picture named in text."""
    if "images/" not in text:
        return text
    return _PATH_RE.sub(_versioned, text)
