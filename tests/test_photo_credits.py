"""Every CC photograph is credited on the page that shows it.

CC BY / CC BY-SA ask for a Commons photograph's author, licence and source to
be stated with the work. Besides the full list on /articles/credits,
backend/utils/photo_credits.py writes each page's credits into that page.
These tests keep it there.
"""
import json
from pathlib import Path

import pytest

from backend.utils.photo_credits import add_credits, credits_for

ROOT = Path(__file__).resolve().parents[1]
IMAGES = ROOT / "frontend" / "images"


@pytest.fixture
def client(app):
    from fastapi.testclient import TestClient
    return TestClient(app)


def test_article_page_credits_its_own_photo(client):
    # chana-unnat-kheti: Roger Culos, CC BY-SA 3.0
    r = client.get("/articles/chana-unnat-kheti")
    assert r.status_code == 200
    html = r.text
    assert 'class="km-photo-credits"' in html
    block = html.split('class="km-photo-credits"', 1)[1].split("</div>", 1)[0]
    assert "Roger Culos" in block
    assert "creativecommons.org/licenses/by-sa/3.0" in block
    assert "commons.wikimedia.org/wiki/File:" in block
    # Inside the footer: ads.js never places a unit there.
    assert html.index("<footer") < html.index('class="km-photo-credits"')


def test_card_cuts_and_section_icons_are_credited():
    html = ('<img src="/images/articles/dhan-nursery-ropai-card.webp">'
            '<img src="/images/journey/rental.webp">')
    names = [r["name"] for r in credits_for(html)]
    assert "dhan-nursery-ropai" in names
    assert "tractor" in names           # the rental icon is cut from it


def test_public_domain_and_cc0_need_no_line():
    # papita-ki-kheti is CC0 since 21 Dec 2026
    rows = credits_for('<img src="/images/articles/papita-ki-kheti.webp">')
    assert rows == []


def test_block_is_written_once():
    html = '<body><footer>x</footer><img src="/images/articles/dhan-nursery-ropai.webp"></body>'
    once = add_credits(html)
    assert once.count("km-photo-credits") == 1
    assert add_credits(once) == once


def test_pages_drawing_crop_photos_in_the_browser_say_so(client):
    r = client.get("/")
    assert r.status_code == 200
    assert "फसलों की तस्वीरें" in r.text


def test_credits_page_itself_is_left_alone(client):
    r = client.get("/articles/credits")
    assert r.status_code == 200
    assert "km-photo-credits" not in r.text


def test_blocked_photographer_is_refused_and_gone():
    from tools.fetch_article_images import licence_problem
    info = {"licence": "CC BY-SA 3.0", "terms": "", "author": "Thamizhpparithi Maari"}
    assert licence_problem(info)
    for credits in IMAGES.glob("*/CREDITS.json"):
        data = json.loads(credits.read_text(encoding="utf-8"))
        for name, c in data.items():
            assert "thamizhpparithi" not in (c.get("author") or "").lower(), \
                f"{credits.parent.name}/{name}"


def test_meri_fasal_credits_its_tiles_beside_them(client):
    # Its footer is hidden on phones, so the crop-photo line sits by the grid.
    r = client.get("/meri_fasal")
    assert r.status_code == 200
    assert r.text.count("फसलों की तस्वीरें") == 1
    assert r.text.index('id="crop-grid"') < r.text.index("फसलों की तस्वीरें")


def test_hand_placed_line_does_not_hide_a_pages_own_photos():
    html = ('<p class="km-photo-credits">x</p><footer></footer>'
            '<img src="/images/articles/chana-unnat-kheti.webp">')
    out = add_credits(html)
    assert 'data-km-credits="page"' in out
    assert "Roger Culos" in out
