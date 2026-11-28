import json,sys,urllib.parse,subprocess,time
def get(params):
    url="https://commons.wikimedia.org/w/api.php?"+urllib.parse.urlencode(params)
    for i in range(4):
        r=subprocess.run(["curl","-s","-A","design-research/1.0 (generic client)",url],capture_output=True,text=True).stdout
        try: return json.loads(r)
        except Exception: time.sleep(20)
    return {}
out=open("cats.tsv","a")
for cat in sys.argv[1:]:
    cont={}
    n=0
    while True:
        p=dict(action="query",format="json",generator="categorymembers",gcmtitle="Category:"+cat,gcmtype="file|subcat",gcmlimit="50",prop="imageinfo",iiprop="url|size|extmetadata",iiurlwidth="500",**cont)
        d=get(p); pages=(d.get("query") or {}).get("pages",{})
        for pg in pages.values():
            if pg.get("ns")==14: print("  subcat:",pg["title"]); continue
            if "imageinfo" not in pg: continue
            ii=pg["imageinfo"][0]; m=ii.get("extmetadata",{})
            if ii["width"]<1600: continue
            lic=m.get("LicenseShortName",{}).get("value","")
            out.write("\t".join([cat,pg["title"],str(ii["width"]),str(ii["height"]),lic,ii.get("thumburl",""),m.get("Artist",{}).get("value","")[:150].replace("\n"," ")])+"\n"); n+=1
        if "continue" in d and n<100: cont={"gcmcontinue":d["continue"]["gcmcontinue"]}; time.sleep(2)
        else: break
    print("==",cat,n); time.sleep(15)
