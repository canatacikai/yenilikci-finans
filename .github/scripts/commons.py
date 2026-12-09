import json, re, urllib.parse, urllib.request, os
UA = {"User-Agent": "yenilikci-finans-blog/1.0 (static blog build; https://yenilikcifinans.org)"}
OK = ("cc0", "public domain", "cc by", "cc-by", "pd")
BAD = ("nc", "nd", "fair use")
Q = {
 "mondrian": ["Piet Mondrian Composition red blue yellow"],
 "kandinsky": ["Kandinsky Composition abstract painting"],
 "klee": ["Paul Klee abstract painting"],
 "klint": ["Hilma af Klint painting"],
 "lissitzky": ["El Lissitzky Proun"],
 "malevich": ["Malevich Suprematist composition"],
 "taeuber": ["Sophie Taeuber-Arp composition"],
 "doesburg": ["Theo van Doesburg composition"],
 "ebru": ["Ebru marbling paper art"],
 "tezhip": ["Ottoman illumination tezhip"],
 "geometric": ["Islamic geometric pattern tessellation"],
 "penrose": ["Penrose tiling"],
 "fractal": ["fractal Mandelbrot detail"],
 "moire": ["moire pattern interference"],
 "voronoi": ["Voronoi diagram"],
 "stainedglass": ["stained glass abstract window geometric"],
}
def get(url, binary=False):
    r = urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=60).read()
    return r if binary else json.loads(r)
def strip(h): return re.sub(r"<[^>]+>", "", h or "").strip()
os.makedirs("alt2", exist_ok=True)
meta = {}
for key, qs in Q.items():
    for qi, q in enumerate(qs):
        found = []
        for extra in (' incategory:"Quality images"', ""):
            api = ("https://commons.wikimedia.org/w/api.php?action=query&generator=search&gsrnamespace=6&gsrlimit=40"
                   "&prop=imageinfo&iiprop=url|size|mime|extmetadata&iiurlwidth=900&format=json&gsrsearch="
                   + urllib.parse.quote(q + " filetype:bitmap" + extra))
            try: d = get(api).get("query", {}).get("pages", {})
            except Exception as e: print("ERR", q, e); d = {}
            for p in sorted(d.values(), key=lambda x: x.get("index", 99)):
                ii = p["imageinfo"][0]; md = ii["extmetadata"]
                lic = md.get("LicenseShortName", {}).get("value", "").lower()
                if ii["mime"] != "image/jpeg" or ii["width"] < 1600 or ii["height"] > ii["width"]: continue
                if not any(o in lic for o in OK) or any(b in lic.replace("by-sa", "") for b in BAD): continue
                if any(p["title"] == f[0] for f in found): continue
                found.append((p["title"], ii, md))
            if len(found) >= 2: break
        for i, (title, ii, md) in enumerate(found[:2]):
            name = f"{key}-{qi+1}{'abc'[i]}.jpg"
            try: open(f"alt2/{name}", "wb").write(get(ii["thumburl"], True))
            except Exception as e: print("ERR dl", name, e); continue
            meta[name] = {"title": title, "q": q, "license": md["LicenseShortName"]["value"], "artist": strip(md.get("Artist", {}).get("value")),
                          "page": ii["descriptionurl"], "desc": strip(md.get("ImageDescription", {}).get("value"))[:120]}
json.dump(meta, open("alt2/meta.json", "w"), ensure_ascii=False, indent=1)
print(len(meta), "alternatives")
