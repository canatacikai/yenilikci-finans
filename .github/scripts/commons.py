import json,re,urllib.parse,urllib.request,os
UA={"User-Agent":"yenilikci-finans-blog/1.0 (https://yenilikcifinans.org)"}
def get(u,b=False):
    r=urllib.request.urlopen(urllib.request.Request(u,headers=UA),timeout=60).read();return r if b else json.loads(r)
strip=lambda h:re.sub(r"<[^>]+>","",h or "").strip()
os.makedirs("alt11",exist_ok=True)
cats=["Bosphorus Bridge","History of the Bosphorus Bridge","Construction of the Bosphorus Bridge","Bosphorus Bridge under construction","Fatih Sultan Mehmet Bridge","Construction of the Fatih Sultan Mehmet Bridge","Yavuz Sultan Selim Bridge under construction","Construction of the Yavuz Sultan Selim Bridge","Construction of the 1915 Çanakkale Bridge","Bridges under construction in Turkey","Bridges under construction","Suspension bridges under construction","Construction of suspension bridges"]
seen=set();rows=[]
def cm(cat,typ):
    u="https://commons.wikimedia.org/w/api.php?action=query&list=categorymembers&cmtype="+typ+"&cmlimit=200&format=json&cmtitle="+urllib.parse.quote("Category:"+cat)
    try:return get(u)["query"]["categorymembers"]
    except Exception as e:print("ERR",cat,e);return []
for c in cats:
    subs=[s["title"][9:] for s in cm(c,"subcat")]
    print("CAT",c,"subs:",subs[:15])
    for cc in [c]+subs[:8]:
        for f in cm(cc,"file"):
            if f["title"] in seen:continue
            seen.add(f["title"]);rows.append((cc,f["title"]))
print(len(rows))
json.dump(rows,open("alt11/titles.json","w"),ensure_ascii=False,indent=0)
