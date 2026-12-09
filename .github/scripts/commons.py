import json,re,urllib.parse,urllib.request,os
UA={"User-Agent":"yenilikci-finans-blog/1.0 (https://yenilikcifinans.org)"}
OK=("cc0","public domain","cc by","cc-by","pd");BAD=("nc","nd","fair use")
Q={"borc":["bridge construction final segment lifted into place","bridge closure segment midspan joining","bridge deck segment lifting construction","cantilever bridge construction two halves meeting","Yavuz Sultan Selim Bridge construction deck","Osmangazi Bridge construction deck","1915 Çanakkale Bridge construction","bridge construction keystone arch centering","suspension bridge deck erection","Golden Gate Bridge construction 1936 joining"]}
def get(u,b=False):
    r=urllib.request.urlopen(urllib.request.Request(u,headers=UA),timeout=60).read();return r if b else json.loads(r)
strip=lambda h:re.sub(r"<[^>]+>","",h or "").strip()
os.makedirs("alt8",exist_ok=True);meta={}
for key,qs in Q.items():
    for qi,q in enumerate(qs):
        found=[]
        for extra in (' incategory:"Quality images"',""):
            api=("https://commons.wikimedia.org/w/api.php?action=query&generator=search&gsrnamespace=6&gsrlimit=40&prop=imageinfo&iiprop=url|size|mime|extmetadata&iiurlwidth=900&format=json&gsrsearch="+urllib.parse.quote(q+" filetype:bitmap"+extra))
            try:d=get(api).get("query",{}).get("pages",{})
            except Exception as e:print("ERR",q,e);d={}
            for p in sorted(d.values(),key=lambda x:x.get("index",99)):
                ii=p["imageinfo"][0];md=ii["extmetadata"];lic=md.get("LicenseShortName",{}).get("value","").lower()
                if ii["mime"]!="image/jpeg" or ii["width"]<1400 or ii["height"]>ii["width"]:continue
                if not any(o in lic for o in OK) or any(b in lic.replace("by-sa","") for b in BAD):continue
                if any(p["title"]==f[0] for f in found):continue
                found.append((p["title"],ii,md))
            if len(found)>=2:break
        for i,(t,ii,md) in enumerate(found[:2]):
            n=f"{key}-{qi+1:02d}{'ab'[i]}.jpg"
            try:open(f"alt8/{n}","wb").write(get(ii["thumburl"],True))
            except Exception as e:print("ERR",n,e);continue
            meta[n]={"title":t,"q":q,"license":md["LicenseShortName"]["value"],"artist":strip(md.get("Artist",{}).get("value")),"page":ii["descriptionurl"]}
json.dump(meta,open("alt8/meta.json","w"),ensure_ascii=False,indent=1);print(len(meta))
