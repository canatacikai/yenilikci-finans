import json,urllib.parse,urllib.request,os
UA={"User-Agent":"yenilikci-finans-blog/1.0 (https://yenilikcifinans.org)"}
Q=["1973 Istanbul Turkey brug in aanbouw over de Bosporus","Bosporus brug in aanbouw","Bosphorus Bridge 1972 construction","Bosphorus Bridge 1971 under construction","Boğaziçi Köprüsü 1972","Boğaziçi Köprüsü inşaatı 1971","Bosporusbrücke 1972 Bau","Istanbul Bosphorus Bridge construction workers deck section","SALT Research Bosphorus Bridge construction","Boğaziçi Köprüsü yapımı tabliye","Bosphorus Bridge cable spinning construction","Bosphorus Bridge deck lifting 1972","Bosphorus Bridge 1973 Istanbul opening ceremony","Boğaz Köprüsü inşaat arşiv"]
os.makedirs("alt13",exist_ok=True);out={}
for q in Q:
    u="https://commons.wikimedia.org/w/api.php?action=query&generator=search&gsrnamespace=6&gsrlimit=30&prop=imageinfo&iiprop=size|mime&format=json&gsrsearch="+urllib.parse.quote(q)
    try:d=json.loads(urllib.request.urlopen(urllib.request.Request(u,headers=UA),timeout=60).read()).get("query",{}).get("pages",{})
    except Exception as e:print("ERR",q,e);continue
    for p in d.values():out[p["title"]]=q
json.dump(out,open("alt13/titles.json","w"),ensure_ascii=False,indent=0);print(len(out))
