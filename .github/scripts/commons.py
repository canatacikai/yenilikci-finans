import json,urllib.parse,urllib.request,os
UA={"User-Agent":"yenilikci-finans-blog/1.0 (https://yenilikcifinans.org)"}
sel=json.load(open(".github/scripts/final.json"));os.makedirs("final",exist_ok=True)
for k,v in sel.items():
    u="https://commons.wikimedia.org/w/api.php?action=query&prop=imageinfo&iiprop=url|size&iiurlwidth=1600&format=json&titles="+urllib.parse.quote(v["title"])
    ii=list(json.loads(urllib.request.urlopen(urllib.request.Request(u,headers=UA),timeout=60).read())["query"]["pages"].values())[0]["imageinfo"][0]
    open(f"final/{k}.jpg","wb").write(urllib.request.urlopen(urllib.request.Request(ii.get("thumburl") or ii["url"],headers=UA),timeout=180).read());print(k,ii["width"],ii["height"])
