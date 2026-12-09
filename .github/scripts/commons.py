import json,re,urllib.parse,urllib.request,os
UA={"User-Agent":"yenilikci-finans-blog/1.0 (https://yenilikcifinans.org)"}
OK=("cc0","public domain","cc by","cc-by","pd");BAD=("nc","nd","fair use")
Q={"bog":["Boğaziçi Köprüsü inşaatı","Bosphorus Bridge construction 1972","Bosphorus Bridge under construction","Bosporus Brücke Bau 1972","Boğaz Köprüsü yapım aşaması 1971","Fatih Sultan Mehmet Köprüsü inşaat","Fatih Sultan Mehmet Bridge construction 1987","Bosphorus Bridge construction deck sections","1973 Bosphorus Bridge opening construction history"]}
def get(u,b=False):
    r=urllib.request.urlopen(urllib.request.Request(u,headers=UA),timeout=60).read();return r if b else json.loads(r)
strip=lambda h:re.sub(r"<[^>]+>","",h or "").strip()
os.makedirs("alt10",exist_ok=True);meta={}
for key,qs in Q.items():
    for qi,q in enumerate(qs):
        found=[]
        for extra in (' incategory:"Quality images"',""):
            api=("https://commons.wikimedia.org/w/api.php?action=query&generator=search&gsrnamespace=6&gsrlimit=40&prop=imageinfo&iiprop=url|size|mime|extmetadata&iiurlwidth=900&format=json&gsrsearch="+urllib.parse.quote(q+" filetype:bitmap"+extra))
            try:d=get(api).get("query",{}).get("pages",{})
            except Exception as e:print("ERR",q,e);d={}
            for p in sorted(d.values(),key=lambda x:x.get("index",99)):
                ii=p["imageinfo"][0];md=ii["extmetadata"];lic=md.get("LicenseShortName",{}).get("value","").lower()
                if ii["mime"]!="image/jpeg" or ii["width"]<800 or ii["height"]>ii["width"]*1.2:continue
                if not any(o in lic for o in OK) or any(b in lic.replace("by-sa","") for b in BAD):continue
                if any(p["title"]==f[0] for f in found):continue
                found.append((p["title"],ii,md))
            if len(found)>=2:break
        for i,(t,ii,md) in enumerate(found[:2]):
            n=f"{key}-{qi+1:02d}{'ab'[i]}.jpg"
            try:open(f"alt10/{n}","wb").write(get(ii["thumburl"],True))
            except Exception as e:print("ERR",n,e);continue
            meta[n]={"title":t,"q":q,"license":md["LicenseShortName"]["value"],"artist":strip(md.get("Artist",{}).get("value")),"page":ii["descriptionurl"]}
json.dump(meta,open("alt10/meta.json","w"),ensure_ascii=False,indent=1);print(len(meta))
