#!/usr/bin/env python3
# ============================================================
# tools/make_district_outlines.py
# Small district outlines for the /bhav map card preview.
#
# The district price page shows a little drawing of the district with its
# mandis as dots, on the card that opens the satellite map. That drawing must
# come from the repo's own district GeoJSON (LEGAL_RULES §6: India's outline
# only from this data, never from third-party tiles), and it must never be
# derived per request: the 36 GeoJSON files are up to 200 KB each, and parsing
# them on a page view would make /bhav the slowest page on the site. So this
# script runs once, offline, and writes one small JSON the page reads from
# memory.
#
# Matching: the mandi feed's district names do not match the GeoJSON's names
# ("Kanpur" vs "Kanpur Nagar", old spellings, renamed districts). Instead of
# fuzzy name matching, each feed district's centroid (data/district_coords.json,
# same key the rest of the site uses) is placed in whichever GeoJSON polygon
# contains it. A centroid that lands in no polygon gets no outline, and the card
# simply shows no drawing for that district.
#
# Output: backend/data/district_outlines.json
#   { "<state>|<district>": {"d": "<svg path>", "t": [minlon, maxlat, k, ox, oy, cos]} }
#   The path is drawn in a 100×70 box. `t` maps a mandi's (lat, lon) into the
#   same box: x = ox + (lon - minlon) * cos * k,  y = oy + (maxlat - lat) * k.
#
# Run after district_coords.json gains districts, or after a GeoJSON changes:
#   python tools/make_district_outlines.py
# ============================================================

import json
import math
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
GEO_DIR = ROOT / "frontend" / "data"
COORDS = ROOT / "backend" / "data" / "district_coords.json"
OUT = ROOT / "backend" / "data" / "district_outlines.json"

BOX_W, BOX_H, PAD = 100.0, 70.0, 5.0
EPS = 1.0          # simplification tolerance, in box units (the card draws ~1.2 px per unit)
MIN_RING_SHARE = 0.04   # drop islands smaller than 4% of the largest ring


def _rings(geom: dict) -> list:
    """Exterior rings only, as lists of (lon, lat)."""
    if not geom:
        return []
    if geom["type"] == "Polygon":
        return [geom["coordinates"][0]]
    if geom["type"] == "MultiPolygon":
        return [poly[0] for poly in geom["coordinates"]]
    return []


def _inside(lon: float, lat: float, ring: list) -> bool:
    hit = False
    j = len(ring) - 1
    for i in range(len(ring)):
        xi, yi = ring[i][0], ring[i][1]
        xj, yj = ring[j][0], ring[j][1]
        if (yi > lat) != (yj > lat) and lon < (xj - xi) * (lat - yi) / ((yj - yi) or 1e-12) + xi:
            hit = not hit
        j = i
    return hit


def _area(pts: list) -> float:
    return abs(sum(pts[i][0] * pts[i - 1][1] - pts[i - 1][0] * pts[i][1]
                   for i in range(len(pts)))) / 2


def _rdp(pts: list, eps: float) -> list:
    """Ramer–Douglas–Peucker, iterative."""
    if len(pts) < 3:
        return pts
    keep = [False] * len(pts)
    keep[0] = keep[-1] = True
    stack = [(0, len(pts) - 1)]
    while stack:
        a, b = stack.pop()
        ax, ay = pts[a]
        bx, by = pts[b]
        dx, dy = bx - ax, by - ay
        norm = math.hypot(dx, dy) or 1e-12
        far, idx = 0.0, -1
        for i in range(a + 1, b):
            px, py = pts[i]
            d = abs(dy * px - dx * py + bx * ay - by * ax) / norm
            if d > far:
                far, idx = d, i
        if far > eps and idx > 0:
            keep[idx] = True
            stack += [(a, idx), (idx, b)]
    return [p for p, k in zip(pts, keep) if k]


def _shape(rings: list) -> dict:
    lons = [p[0] for r in rings for p in r]
    lats = [p[1] for r in rings for p in r]
    minlon, maxlon, minlat, maxlat = min(lons), max(lons), min(lats), max(lats)
    cos = math.cos(math.radians((minlat + maxlat) / 2))
    w = (maxlon - minlon) * cos or 1e-9
    h = (maxlat - minlat) or 1e-9
    k = min((BOX_W - 2 * PAD) / w, (BOX_H - 2 * PAD) / h)
    ox = (BOX_W - w * k) / 2
    oy = (BOX_H - h * k) / 2

    def proj(p):
        return (ox + (p[0] - minlon) * cos * k, oy + (maxlat - p[1]) * k)

    projected = [[proj(p) for p in r] for r in rings]
    biggest = max(_area(r) for r in projected)
    parts = []
    for r in projected:
        if _area(r) < biggest * MIN_RING_SHARE:
            continue
        # A ring is closed (first point == last), which gives RDP a zero-length
        # base line and makes it drop everything. Split at the point farthest
        # from the start and simplify the two open halves.
        x0, y0 = r[0]
        far = max(range(len(r)), key=lambda i: (r[i][0] - x0) ** 2 + (r[i][1] - y0) ** 2)
        s = _rdp(r[:far + 1], EPS)[:-1] + _rdp(r[far:], EPS)
        if len(s) < 4:
            continue
        parts.append("M" + "L".join(f"{x:.1f},{y:.1f}" for x, y in s[:-1]) + "Z")
    return {"d": "".join(parts),
            "t": [round(minlon, 5), round(maxlat, 5), round(k, 4),
                  round(ox, 2), round(oy, 2), round(cos, 5)]}


def main() -> None:
    features = []
    for f in sorted(GEO_DIR.glob("*-districts.geojson")):
        g = json.loads(f.read_text(encoding="utf-8"))
        for ft in g.get("features", []):
            rings = _rings(ft.get("geometry"))
            if not rings:
                continue
            lons = [p[0] for r in rings for p in r]
            lats = [p[1] for r in rings for p in r]
            features.append((rings, (min(lons), min(lats), max(lons), max(lats))))

    coords = json.loads(COORDS.read_text(encoding="utf-8"))
    out, missed = {}, []
    for key, c in sorted(coords.items()):
        try:
            lat, lon = float(c[0]), float(c[1])
        except (TypeError, ValueError, IndexError):
            continue
        found = None
        for rings, (x0, y0, x1, y1) in features:
            if x0 <= lon <= x1 and y0 <= lat <= y1 and any(_inside(lon, lat, r) for r in rings):
                found = rings
                break
        if found is None:
            missed.append(key)
            continue
        out[key] = _shape(found)

    OUT.write_text(json.dumps(out, ensure_ascii=False, separators=(",", ":"), sort_keys=True),
                   encoding="utf-8")
    size = OUT.stat().st_size
    print(f"{len(out)} outlines, {len(missed)} centroids outside every polygon, "
          f"{size / 1024:.0f} KB → {OUT.relative_to(ROOT)}")
    for k in missed[:20]:
        print("  no outline:", k)


if __name__ == "__main__":
    main()
