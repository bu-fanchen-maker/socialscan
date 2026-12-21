"""Sensor Tower mobile cards (ids `m_*`): breakout downloads/revenue 30d in midcore genres.

Harvest is still assisted (no SENSORTOWER_TOKEN / API yet): Bu Fan pulls the numbers in a
Claude session with the Sensor Tower MCP and the session writes the cards. Whether the card
comes from harvest() or from an assisted session, build its links with top_link()/store_links()
so CLAUDE.md rule 9 holds: `top.url` opens something specific to the game — the Sensor Tower
app page when the unified app id is known, else the App Store / Google Play page, else the
game's top Bilibili clip. Never a bare chart homepage like https://app.sensortower.com/.
"""
import os

ST_APP_PAGE = "https://app.sensortower.com/overview/{uid}?country={country}"
APPSTORE = "https://apps.apple.com/{cc}/app/id{ios_id}"
PLAY = "https://play.google.com/store/apps/details?id={pkg}"


def store_links(ios_id=None, android_pkg=None, region="Global"):
    """[label, url] pairs for the card's `more` list. storeLink() in web/template.html
    recognizes apps.apple.com / play.google.com there and shows the Store button."""
    cc = "cn" if region == "CN" else "us"
    links = []
    if ios_id: links.append(["App Store", APPSTORE.format(cc=cc, ios_id=ios_id)])
    if android_pkg: links.append(["Google Play", PLAY.format(pkg=android_pkg)])
    return links


def top_link(label, unified_id=None, ios_id=None, android_pkg=None, region="Global", more=None):
    """The card's `top` dict, or None when nothing specific exists (then ship no top
    rather than a homepage). `more` is the card's existing [label, url] list."""
    country = "CN" if region == "CN" else "US"
    if unified_id:
        return {"platform": "article", "label": label,
                "url": ST_APP_PAGE.format(uid=unified_id, country=country)}
    stores = store_links(ios_id, android_pkg, region)
    if stores:
        return {"platform": "article", "label": label, "url": stores[0][1]}
    for _name, url in (more or []):
        if "bilibili.com/video/" in url:
            return {"platform": "bili", "label": label, "url": url}
    return None


def harvest():
    if not os.getenv("SENSORTOWER_TOKEN"):
        print("[sensortower] skipped: no token (cards come from assisted sessions; build links with top_link/store_links)")
        return []
    raise NotImplementedError("wire the API: top breakouts 30d -> cards with top_link()/store_links()")
