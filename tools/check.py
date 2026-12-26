"""Pre-deploy checks on dist/: internal links, anchors, JSON-LD, one H1, title/description lengths, duplicates, forbidden claims."""
import json, os, re, sys
from html.parser import HTMLParser
D = sys.argv[1]
BASE = "https://e3lan.ctrlsolutions-eg.com"
class P(HTMLParser):
    def __init__(s):
        super().__init__(convert_charrefs=True); s.links=[]; s.h1=0; s.ids=set(); s.ld=[]; s.title=""; s.meta={}; s.can=None
        s._t=None; s.imgs=[]; s.text=[]; s._skip=0; s.h=[]; s._h=None
    def handle_starttag(s,t,a):
        a=dict(a)
        if a.get("id"):
            if a["id"] in s.ids: s.dup=getattr(s,"dup",[])+[a["id"]]
            s.ids.add(a["id"])
        if t=="a" and a.get("href"): s.links.append(("a",a["href"]))
        if t in("img","script") and a.get("src"): s.links.append((t,a["src"]))
        if t=="link" and a.get("href"): 
            s.links.append(("link",a["href"]))
            if a.get("rel")=="canonical": s.can=a["href"]
        if t=="img": s.imgs.append(a)
        if t=="h1": s.h1+=1
        if t in("h1","h2","h3"): s._h=[t,""]
        if t=="title": s._t="title"
        if t=="script" and a.get("type")=="application/ld+json": s._t="ld"; s.ld.append("")
        if t in("script","style"): s._skip+=1
        if t=="meta" and a.get("name"): s.meta[a["name"]]=a.get("content","")
    def handle_endtag(s,t):
        if t in("title","script"): s._t=None
        if t in("script","style"): s._skip-=1
        if s._h and t==s._h[0]: s.h.append(tuple(s._h)); s._h=None
    def handle_data(s,d):
        if s._t=="title": s.title+=d
        elif s._t=="ld": s.ld[-1]+=d
        elif not s._skip: s.text.append(d)
        if s._h: s._h[1]+=d
errs=[]; warn=[]; pages={}
for r,_,fs in os.walk(D):
    for f in fs:
        if f.endswith(".html"):
            p=os.path.relpath(os.path.join(r,f),D); x=P(); x.feed(open(os.path.join(r,f),encoding="utf-8").read()); pages[p]=x
def target(h,cur):
    h=h.split("?")[0]
    if h.startswith(BASE): h=h[len(BASE):] or "/"
    if re.match(r"^(https?:|mailto:|tel:|data:|//)",h): return None
    path,_,frag=h.partition("#")
    if not path: return cur,frag
    q=path.lstrip("/")
    if q=="" or q.endswith("/"): q+="index.html"
    return q,frag
titles={}; descs={}
inl={p:set() for p in pages}
for p,x in sorted(pages.items()):
    for t,h in x.links:
        r=target(h,p)
        if r is None: continue
        q,frag=r
        if not os.path.exists(os.path.join(D,q)): errs.append(f"{p}: broken {t} {h}"); continue
        if frag and q in pages and frag not in pages[q].ids: errs.append(f"{p}: missing anchor {h}")
        if t=="a" and q in pages and q!=p: inl[q].add(p)
    if x.h1!=1: errs.append(f"{p}: {x.h1} h1")
    for l in x.ld:
        try: json.loads(l)
        except Exception as e: errs.append(f"{p}: JSON-LD {e}")
    if getattr(x,"dup",None): errs.append(f"{p}: duplicate ids {x.dup}")
    for i in x.imgs:
        if "alt" not in i: errs.append(f"{p}: img without alt {i.get('src')}")
        if not (i.get("width") and i.get("height")): errs.append(f"{p}: img without size {i.get('src')}")
    if p!="404.html":
        tl,dl=len(x.title),len(x.meta.get("description",""))
        if tl>62: warn.append(f"{p}: title {tl} chars")
        if dl>158 or dl<70: warn.append(f"{p}: description {dl} chars")
        if x.title in titles: errs.append(f"{p}: duplicate title with {titles[x.title]}")
        titles[x.title]=p
        d=x.meta.get("description","")
        if d in descs: errs.append(f"{p}: duplicate description with {descs[d]}")
        descs[d]=p
        want=BASE+"/"+("" if p=="index.html" else p[:-10])
        if x.can!=want: errs.append(f"{p}: canonical {x.can}")
        if x.meta.get("robots","").startswith("noindex"): errs.append(f"{p}: noindex")
    txt=" ".join(x.text)
    # Fawry (decided 2026-12-27 on Islam's delegation): only as Meta's / TikTok's own payment method for people who pay
    # the platform themselves, on these pages. CTRL itself takes Vodafone Cash, InstaPay or bank transfer, never Fawry.
    FAWRY_OK = ("pay-without-visa/index.html", "tiktok-ads/index.html", "tiktok-promote/index.html", "page-promotion/index.html")
    bads = ("أرخص شركة","أفضل شركة","رقم 1","رقم واحد","مضمونة 100") + (() if p in FAWRY_OK else ("فوري ","فوري.","فوري،"))
    for bad in bads:
        if re.search(re.escape(bad)+(r"(?!\d)" if bad[-1].isdigit() else ""),txt): warn.append(f"{p}: contains '{bad.strip()}'")
    if p in FAWRY_OK and re.search(r"(تحوّل|حوّل)[^.]{0,40}(لينا|لنا)[^.]{0,40}فوري", txt): warn.append(f"{p}: Fawry next to paying us")
sm=open(os.path.join(D,"sitemap.xml"),encoding="utf-8").read()
locs=re.findall(r"<loc>(.*?)</loc>",sm)
for p in pages:
    if p=="404.html": continue
    u=BASE+"/"+("" if p=="index.html" else p[:-10])
    if u not in locs: errs.append(f"{p}: not in sitemap")
for u in locs:
    if not os.path.exists(os.path.join(D,(u[len(BASE)+1:] or "")+"index.html")): errs.append(f"sitemap: missing {u}")
for p,x in sorted(pages.items()):
    w=len(" ".join(x.text).split())
    print(f"{p:42s} title {len(x.title):3d} desc {len(x.meta.get('description','')):3d} words {w:5d} inlinks {len(inl[p])}  | {x.title}")
print("WARN",len(warn)); [print("  ",w) for w in warn]
print("ERRORS",len(errs)); [print("  ",e) for e in errs]
sys.exit(1 if errs else 0)
