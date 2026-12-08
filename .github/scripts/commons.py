import json, re, urllib.parse, urllib.request, os
UA = {"User-Agent": "yenilikci-finans-blog/1.0 (static blog build; https://yenilikcifinans.org)"}
OK = ("cc0", "public domain", "cc by", "cc-by", "pd")
BAD = ("nc", "nd", "fair use")
QUERIES = {
 "gelir-bazli": "seedlings growing soil",
 "borc-ve-hisse": "footbridge over river",
 "islami-finans": "mosque dome interior Istanbul",
 "geri-alinabilir-hisse": "tree roots forest floor",
 "esg": "wind turbines green hills",
}
def get(url, binary=False):
    r = urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=60).read()
    return r if binary else json.loads(r)
def strip(h): return re.sub(r"<[^>]+>", "", h or "").strip()
os.makedirs("candidates", exist_ok=True)
meta = {}
for key, q in QUERIES.items():
    found = []
    for extra in (' incategory:"Quality images"', ""):
        api = ("https://commons.wikimedia.org/w/api.php?action=query&generator=search&gsrnamespace=6&gsrlimit=30"
               "&prop=imageinfo&iiprop=url|size|mime|extmetadata&iiurlwidth=1600&format=json&gsrsearch="
               + urllib.parse.quote(q + " filetype:bitmap" + extra))
        d = get(api).get("query", {}).get("pages", {})
        for p in sorted(d.values(), key=lambda x: x.get("index", 99)):
            ii = p["imageinfo"][0]; md = ii["extmetadata"]
            lic = md.get("LicenseShortName", {}).get("value", "").lower()
            if ii["mime"] != "image/jpeg" or ii["width"] < 1600 or ii["height"] > ii["width"]: continue
            if not any(o in lic for o in OK) or any(b in lic.replace("by-sa", "") for b in BAD): continue
            found.append((p["title"], ii, md))
        if len(found) >= 3: break
    for i, (title, ii, md) in enumerate(found[:3]):
        name = f"{key}-{i+1}.jpg"
        open(f"candidates/{name}", "wb").write(get(ii["thumburl"], True))
        meta[name] = {"title": title, "license": md["LicenseShortName"]["value"], "artist": strip(md.get("Artist", {}).get("value")),
                      "page": ii["descriptionurl"], "desc": strip(md.get("ImageDescription", {}).get("value"))[:160]}
json.dump(meta, open("candidates/meta.json", "w"), ensure_ascii=False, indent=1)
print(len(meta), "candidates")
