import hashlib,sys,subprocess,time,urllib.parse
name=sys.argv[1].replace(" ","_"); w=sys.argv[2]; out=sys.argv[3]
h=hashlib.md5(name.encode()).hexdigest(); q=urllib.parse.quote(name)
url=f"https://thumb.wikimedia.org/wikipedia/commons/thumb/{h[0]}/{h[:2]}/{q}/{w}px-{q}"
for i in range(4):
    subprocess.run(["curl","-s","-A","design-research/1.0","-o",out,url])
    if open(out,"rb").read(2)==b"\xff\xd8": print("ok",out); break
    time.sleep(6)
else: print("fail",url)
