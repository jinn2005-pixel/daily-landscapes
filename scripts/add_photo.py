#!/usr/bin/env python3
"""Add one new public-domain / CC0 landscape photo from Wikimedia Commons.

Picks a Featured Picture that has camera coordinates, is landscape-shaped,
is licensed CC0 or public domain, and is not in photos.json yet. Places
outside Europe are preferred. The photo is resized to 1000 px wide JPEG and
added to photos.json with its author, license and source page.
"""
import io, json, os, random, re, sys, time, urllib.parse, urllib.request
from datetime import date
from PIL import Image

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
INDEX = os.path.join(ROOT, "photos.json")
API = "https://commons.wikimedia.org/w/api.php"
REPO = os.environ.get("GITHUB_REPOSITORY", "daily-landscapes")
UA = f"DailyLandscapesBot/1.0 (https://github.com/{REPO}; GitHub Actions, one request batch per week)"
TEMPLATES = ["Cc-zero", "PD-self", "PD-author", "PD-USGov"]
WORDS = "(landscape OR mountain OR lake OR valley OR coast OR desert OR canyon OR glacier)"
SKIP_WORDS = re.compile(r"\b(portrait|people|person|man|woman|girl|boy|child|crowd|wedding|festival|selfie)\b", re.I)
OK_LICENSE = re.compile(r"CC0|Public domain", re.I)


def get(params):
    url = API + "?" + urllib.parse.urlencode({**params, "format": "json", "maxlag": "5"})
    for attempt in range(5):
        req = urllib.request.Request(url, headers={"User-Agent": UA})
        try:
            with urllib.request.urlopen(req, timeout=60) as r:
                d = json.load(r)
            if d.get("error", {}).get("code") in ("cirrussearch-too-busy-error", "maxlag"):
                print("busy, waiting:", d["error"]["code"], file=sys.stderr)
                time.sleep(20 * (attempt + 1))
                continue
            return d
        except Exception as e:  # rate limit or network hiccup
            print("retry:", e, file=sys.stderr)
            time.sleep(30 * (attempt + 1))
    raise SystemExit("Commons API kept failing")


def clean(html):
    return re.sub(r"\s+", " ", re.sub(r"<[^>]+>", "", html or "")).strip()


def candidates(template, offset):
    query = f'incategory:"Featured_pictures_on_Wikimedia_Commons" hastemplate:"{template}" {WORDS}'
    d = get({"action": "query", "generator": "search", "gsrnamespace": 6, "gsrlimit": 50,
             "gsroffset": offset, "gsrsearch": query, "prop": "imageinfo|coordinates",
             "colimit": "max", "iiprop": "extmetadata|size|url", "iiurlwidth": 1280,
             "iiextmetadatafilter": "LicenseShortName|Artist|ObjectName|ImageDescription"})
    if "error" in d:
        print("Commons API error:", d["error"], file=sys.stderr)
    pages = list(d.get("query", {}).get("pages", {}).values())
    print(f"{template} offset {offset}: {len(pages)} search results", file=sys.stderr)
    for p in pages:
        ii = p["imageinfo"][0]
        m = ii.get("extmetadata", {})
        meta = {k: clean(m.get(k, {}).get("value", "")) for k in
                ("LicenseShortName", "Artist", "ObjectName", "ImageDescription")}
        if not p.get("coordinates") or not OK_LICENSE.search(meta["LicenseShortName"]):
            continue
        if ii["width"] < ii["height"] * 1.3 or ii["width"] / ii["height"] > 2.4:
            continue
        if SKIP_WORDS.search(p["title"] + " " + meta["ImageDescription"]):
            continue
        co = p["coordinates"][0]
        yield {"page": p, "ii": ii, "meta": meta, "lat": co["lat"], "lon": co["lon"]}


def outside_europe(c):
    return not (34 <= c["lat"] <= 72 and -25 <= c["lon"] <= 45)


def main():
    index = json.load(open(INDEX, encoding="utf-8"))
    have = {x["source"] for x in index}
    tries = [(t, o) for t in TEMPLATES for o in (0, 50, 100)]
    random.shuffle(tries)
    pool = []
    for t, off in tries:
        pool = [c for c in candidates(t, off) if c["ii"]["descriptionurl"] not in have]
        print(f"  {len(pool)} usable", file=sys.stderr)
        if pool:
            break
        time.sleep(5)
    if not pool:
        print("no new photo found this time")
        return
    far = [c for c in pool if outside_europe(c)]
    c = random.choice(far or pool)
    thumb = c["ii"].get("thumburl") or c["ii"]["url"]
    thumb = thumb.split("?")[0].replace("https://thumb.wikimedia.org/", "https://upload.wikimedia.org/")
    req = urllib.request.Request(thumb, headers={"User-Agent": UA})
    with urllib.request.urlopen(req, timeout=120) as r:
        img = Image.open(io.BytesIO(r.read())).convert("RGB")
    if img.width > 1000:
        img = img.resize((1000, round(img.height * 1000 / img.width)), Image.LANCZOS)
    n = max([int(re.match(r"(\d+)", x["file"].split("/")[-1]).group(1)) for x in index] or [0]) + 1
    slug = re.sub(r"[^a-z0-9]+", "-", c["page"]["title"].split(":", 1)[1].rsplit(".", 1)[0].lower()).strip("-")[:50]
    rel = f"photos/{n:03d}-{slug}.jpg"
    img.save(os.path.join(ROOT, rel), "JPEG", quality=85, optimize=True, progressive=True)
    title = c["meta"]["ObjectName"] or c["page"]["title"].split(":", 1)[1].rsplit(".", 1)[0]
    index.append({
        "file": rel,
        "title": title,
        "place": title,
        "place_zh": "",
        "country": "",
        "country_zh": "",
        "lat": round(c["lat"], 5),
        "lon": round(c["lon"], 5),
        "author": c["meta"]["Artist"][:80],
        "license": c["meta"]["LicenseShortName"],
        "source": c["ii"]["descriptionurl"],
        "added": date.today().isoformat(),
        "auto": True,
        "width": img.width,
        "height": img.height,
    })
    json.dump(index, open(INDEX, "w", encoding="utf-8"), ensure_ascii=False, indent=2)
    open(INDEX, "a").write("\n")
    print("added", rel, title)


if __name__ == "__main__":
    main()
