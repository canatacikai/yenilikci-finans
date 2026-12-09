import json,re,urllib.parse,urllib.request,os
UA={"User-Agent":"yenilikci-finans-blog/1.0 (https://yenilikcifinans.org)"}
strip=lambda h:re.sub(r"<[^>]+>","",h or "").strip()
T=["File:1973, Istanbul, Turkey, brug in aanbouw over de Bosporus.jpg","File:Bosphorus Bridge Opening Day, İstanbul (13079997445).jpg","File:Bosphorus Bridge, İstanbul (13080110613).jpg","File:Bosphorus Bridge, İstanbul (13080111123).jpg","File:Bosphorus Bridge, İstanbul (13080301674).jpg","File:Bosphorus Bridge, İstanbul (13080304154).jpg"]
os.makedirs("alt12",exist_ok=True);meta={}
for i,t in enumerate(T):
    u="https://commons.wikimedia.org/w/api.php?action=query&prop=imageinfo&iiprop=url|size|mime|extmetadata&iiurlwidth=1600&format=json&titles="+urllib.parse.quote(t)
    ii=list(json.loads(urllib.request.urlopen(urllib.request.Request(u,headers=UA),timeout=60).read())["query"]["pages"].values())[0]["imageinfo"][0];md=ii["extmetadata"]
    n=f"bog-{i}.jpg"
    open(f"alt12/{n}","wb").write(urllib.request.urlopen(urllib.request.Request(ii.get("thumburl") or ii["url"],headers=UA),timeout=180).read())
    meta[n]={"title":t,"license":md.get("LicenseShortName",{}).get("value"),"artist":strip(md.get("Artist",{}).get("value")),"desc":strip(md.get("ImageDescription",{}).get("value"))[:200],"page":ii["descriptionurl"],"size":[ii["width"],ii["height"]]}
json.dump(meta,open("alt12/meta.json","w"),ensure_ascii=False,indent=1)
