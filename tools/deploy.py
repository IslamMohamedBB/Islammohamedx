"""Upload changed dist files to public_html/e3lan/ with TUS. Usage: deploy.py <dist> <prev_dist> <creds.json> [--dry]"""
import json, os, subprocess, sys, urllib.parse, filecmp, time
new, prev, creds = sys.argv[1:4]; dry = "--dry" in sys.argv
ch=[]
for r,_,fs in os.walk(new):
    for f in fs:
        p=os.path.relpath(os.path.join(r,f),new); q=os.path.join(prev,p)
        if not os.path.exists(q) or not filecmp.cmp(os.path.join(new,p),q,shallow=False): ch.append(p)
# assets first, then pages, sitemap last
ch.sort(key=lambda p:(p.endswith(".html"), p=="sitemap.xml", p))
print(len(ch),"changed:",*ch,sep="\n  ")
if dry: sys.exit()
c=json.load(open(creds)); url=c["url"].rstrip("/")
H=["-H",f"X-Auth: {c['auth_key']}","-H",f"X-Auth-Rest: {c['rest_auth_key']}","-H","Tus-Resumable: 1.0.0"]
bad=[]
for p in ch:
    fp=os.path.join(new,p); size=os.path.getsize(fp)
    dst=f"{url}/e3lan/{urllib.parse.quote(p)}?override=true"
    ok=False
    for attempt in range(3):
        a=subprocess.run(["curl","-s","-m","60","-o","/dev/null","-w","%{http_code}","-X","POST",dst,*H,"-H",f"Upload-Length: {size}","-H","Upload-Offset: 0"],capture_output=True,text=True).stdout
        b=subprocess.run(["curl","-s","-m","120","-o","/dev/null","-D","-","-w","%{http_code}","-X","PATCH",dst,*H,"-H","Content-Type: application/offset+octet-stream","-H","Upload-Offset: 0","--data-binary","@"+fp],capture_output=True,text=True).stdout
        off=[l.split(":",1)[1].strip() for l in b.splitlines() if l.lower().startswith("upload-offset")]
        if a=="201" and b.strip().endswith("204") and off and off[-1]==str(size): ok=True; break
        print("retry",p,a,b[-120:].replace("\n"," ")); time.sleep(2)
    print("OK " if ok else "BAD",p,size)
    if not ok: bad.append(p)
print("failed:",bad); sys.exit(1 if bad else 0)
