import json,sys,urllib.parse,subprocess,time
def sug(q):
    url="https://suggestqueries.google.com/complete/search?client=firefox&hl=ar&gl=eg&ie=utf-8&oe=utf-8&q="+urllib.parse.quote(q)
    r=subprocess.run(["curl","-s","-m","20","-A","Mozilla/5.0",url],capture_output=True)
    try:
        t=r.stdout.decode("utf-8","replace"); return json.loads(t)[1]
    except Exception as e:
        return ["ERR "+r.stdout[:200].decode("utf-8","replace")+r.stderr[:200].decode("utf-8","replace")]
if __name__=="__main__":
    for q in sys.argv[1:]:
        print("##",q)
        for s in sug(q): print("   ",s)
        time.sleep(0.3)
