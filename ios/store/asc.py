"""Pushes App Store listing data to App Store Connect with the API key:
screenshots (6.7"/6.9" iPhone), Arabic subtitle + privacy URL, categories, content-rights answer."""
import hashlib, json, os, sys, time, glob
import jwt, requests

KEY_ID = os.environ["ASC_KEY_ID"]; ISSUER = os.environ["ASC_ISSUER_ID"]; KEY = open(os.environ["KEY_PATH"]).read()
APP_ID = "6849849166"
API = "https://api.appstoreconnect.apple.com/v1"

def tok():
    now = int(time.time())
    return jwt.encode({"iss": ISSUER, "iat": now, "exp": now + 1100, "aud": "appstoreconnect-v1"}, KEY, algorithm="ES256",
                      headers={"kid": KEY_ID, "typ": "JWT"})

def note(msg):
    print("::notice::" + msg.replace("\n", " ")[:900])

def call(method, path, body=None, ok=(200, 201, 204)):
    url = path if path.startswith("http") else API + path
    r = requests.request(method, url, headers={"Authorization": "Bearer " + tok(), "Content-Type": "application/json"},
                         data=json.dumps(body) if body is not None else None, timeout=60)
    if r.status_code not in ok:
        print(f"!! {method} {path} -> {r.status_code}: {r.text[:800]}")
        note(f"ERR {method} {path.split('?')[0]} {r.status_code}: " + " | ".join(e.get("detail", e.get("title", "")) for e in (r.json().get("errors", []) if r.text.startswith("{") else [])))
        return None
    return r.json() if r.text else {}

def step(name, fn):
    print(f"== {name}")
    try: fn()
    except Exception as e: print(f"!! {name} failed: {e}")

app = call("GET", f"/apps/{APP_ID}")
print("app:", app and app["data"]["attributes"]["name"], app and app["data"]["attributes"]["bundleId"])

def content_rights():
    call("PATCH", f"/apps/{APP_ID}", {"data": {"type": "apps", "id": APP_ID,
         "attributes": {"contentRightsDeclaration": "USES_THIRD_PARTY_CONTENT"}}})

def app_info():
    infos = call("GET", f"/apps/{APP_ID}/appInfos")["data"]
    info = next((i for i in infos if i["attributes"].get("appStoreState") in ("PREPARE_FOR_SUBMISSION", None) or
                 i["attributes"].get("state") in ("PREPARE_FOR_SUBMISSION",)), infos[0])
    iid = info["id"]
    call("PATCH", f"/appInfos/{iid}", {"data": {"type": "appInfos", "id": iid, "relationships": {
        "primaryCategory": {"data": {"type": "appCategories", "id": "BUSINESS"}},
        "secondaryCategory": {"data": {"type": "appCategories", "id": "SOCIAL_NETWORKING"}}}}})
    locs = call("GET", f"/appInfos/{iid}/appInfoLocalizations")["data"]
    for l in locs:
        loc = l["attributes"]["locale"]
        attrs = {"privacyPolicyUrl": "https://ugc-arabia.com/privacy"}
        if loc.startswith("ar"):
            attrs.update({"name": "UGC ARABIA", "subtitle": "منصة صنّاع محتوى UGC العرب"})
        call("PATCH", f"/appInfoLocalizations/{l['id']}", {"data": {"type": "appInfoLocalizations", "id": l["id"], "attributes": attrs}})
        print("   info localization", loc, "updated")

def screenshots():
    vers = call("GET", f"/apps/{APP_ID}/appStoreVersions?filter[platform]=IOS")["data"]
    v = next(x for x in vers if x["attributes"]["appStoreState"] in ("PREPARE_FOR_SUBMISSION", "DEVELOPER_REJECTED", "REJECTED", "METADATA_REJECTED"))
    locs = call("GET", f"/appStoreVersions/{v['id']}/appStoreVersionLocalizations")["data"]
    files = sorted(glob.glob(os.path.join(os.path.dirname(__file__), "screenshots", "*.png")))
    for l in locs:
        sets = call("GET", f"/appStoreVersionLocalizations/{l['id']}/appScreenshotSets")["data"]
        s = next((x for x in sets if x["attributes"]["screenshotDisplayType"] == "APP_IPHONE_67"), None)
        if s is None:
            s = call("POST", "/appScreenshotSets", {"data": {"type": "appScreenshotSets",
                     "attributes": {"screenshotDisplayType": "APP_IPHONE_67"},
                     "relationships": {"appStoreVersionLocalization": {"data": {"type": "appStoreVersionLocalizations", "id": l["id"]}}}}})["data"]
        existing = call("GET", f"/appScreenshotSets/{s['id']}/appScreenshots")["data"]
        for e in existing:
            call("DELETE", f"/appScreenshots/{e['id']}")
        for f in files:
            data = open(f, "rb").read()
            res = call("POST", "/appScreenshots", {"data": {"type": "appScreenshots",
                       "attributes": {"fileName": os.path.basename(f), "fileSize": len(data)},
                       "relationships": {"appScreenshotSet": {"data": {"type": "appScreenshotSets", "id": s["id"]}}}}})["data"]
            for op in res["attributes"]["uploadOperations"]:
                chunk = data[op["offset"]: op["offset"] + op["length"]]
                h = {x["name"]: x["value"] for x in op.get("requestHeaders", [])}
                r = requests.request(op["method"], op["url"], headers=h, data=chunk, timeout=120)
                r.raise_for_status()
            call("PATCH", f"/appScreenshots/{res['id']}", {"data": {"type": "appScreenshots", "id": res["id"],
                 "attributes": {"uploaded": True, "sourceFileChecksum": hashlib.md5(data).hexdigest()}}})
            print("   uploaded", l["attributes"]["locale"], os.path.basename(f))

HERE = os.path.dirname(os.path.abspath(__file__))

def current_version():
    vers = call("GET", f"/apps/{APP_ID}/appStoreVersions?filter[platform]=IOS")["data"]
    return next(x for x in vers if x["attributes"]["appStoreState"] in ("PREPARE_FOR_SUBMISSION", "DEVELOPER_REJECTED", "REJECTED", "METADATA_REJECTED"))

def version_meta():
    v = current_version()
    call("PATCH", f"/appStoreVersions/{v['id']}", {"data": {"type": "appStoreVersions", "id": v["id"],
         "attributes": {"copyright": "2026 UGC ARABIA", "releaseType": "AFTER_APPROVAL"}}})
    for l in call("GET", f"/appStoreVersions/{v['id']}/appStoreVersionLocalizations")["data"]:
        if not l["attributes"]["locale"].startswith("ar"): continue
        call("PATCH", f"/appStoreVersionLocalizations/{l['id']}", {"data": {"type": "appStoreVersionLocalizations", "id": l["id"], "attributes": {
            "description": open(os.path.join(HERE, "description_ar.txt"), encoding="utf-8").read().strip(),
            "keywords": "يوجيسي,صناع محتوى,كريتور,مؤثرين,انفلونسر,بلوجر,اعلانات,براند,تسويق,حملات,فيديو,ريلز,تيك توك,UGC",
            "promotionalText": "أول منصة عربية لصنّاع محتوى UGC — البراندات بتلاقي الـCreators المناسبين، وصنّاع المحتوى بيلاقوا حملات مدفوعة حقيقية. التسجيل مجاني.",
            "supportUrl": "https://ugc-arabia.com/contact",
            "marketingUrl": "https://ugc-arabia.com"}}})
        print("   version localization", l["attributes"]["locale"], "updated")

def review_detail():
    v = current_version()
    attrs = {"contactFirstName": "Islam", "contactLastName": "Mohamed", "contactEmail": "ctrlsolutions.eg@gmail.com",
             "notes": open(os.path.join(HERE, "review_notes.txt"), encoding="utf-8").read().strip(),
             "demoAccountRequired": False}
    phone = os.environ.get("REVIEW_PHONE", "").strip()
    if phone: attrs["contactPhone"] = phone
    cur = call("GET", f"/appStoreVersions/{v['id']}/appStoreReviewDetail", ok=(200, 404))
    if cur and cur.get("data"):
        call("PATCH", f"/appStoreReviewDetails/{cur['data']['id']}", {"data": {"type": "appStoreReviewDetails", "id": cur["data"]["id"], "attributes": attrs}})
    else:
        call("POST", "/appStoreReviewDetails", {"data": {"type": "appStoreReviewDetails", "attributes": attrs,
             "relationships": {"appStoreVersion": {"data": {"type": "appStoreVersions", "id": v["id"]}}}}})
    print("   review details saved (phone set: %s)" % bool(phone))

def builds():
    bs = call("GET", f"/builds?filter[app]={APP_ID}&sort=-uploadedDate&limit=5")["data"]
    for b in bs:
        a = b["attributes"]
        print("   build", a["version"], a["processingState"], a.get("uploadedDate"))

def attach_build():
    v = current_version()
    bs = call("GET", f"/builds?filter[app]={APP_ID}&filter[processingState]=VALID&sort=-uploadedDate&limit=1")["data"]
    if not bs: print("   no valid build yet"); return
    b = bs[0]
    call("PATCH", f"/appStoreVersions/{v['id']}/relationships/build", {"data": {"type": "builds", "id": b["id"]}})
    print("   attached build", b["attributes"]["version"])
    note("attached build " + b["attributes"]["version"])

def status():
    vers = call("GET", f"/apps/{APP_ID}/appStoreVersions?filter[platform]=IOS&limit=3")["data"]
    for v in vers:
        note("STATUS version " + v["attributes"]["versionString"] + ": " + v["attributes"]["appStoreState"])

def submit():
    v = current_version()
    note("version state " + v["attributes"]["appStoreState"] + " " + v["attributes"]["versionString"])
    if os.environ.get("SUBMIT") != "1": return
    subs = call("GET", f"/reviewSubmissions?filter[app]={APP_ID}&filter[platform]=IOS&filter[state]=READY_FOR_REVIEW,WAITING_FOR_REVIEW,IN_REVIEW,UNRESOLVED_ISSUES")
    sub = subs["data"][0] if subs and subs.get("data") else None
    if sub and sub["attributes"]["state"] in ("WAITING_FOR_REVIEW", "IN_REVIEW"):
        note("already submitted: " + sub["attributes"]["state"]); return
    if not sub:
        sub = call("POST", "/reviewSubmissions", {"data": {"type": "reviewSubmissions", "attributes": {"platform": "IOS"},
              "relationships": {"app": {"data": {"type": "apps", "id": APP_ID}}}}})
        if not sub: return
        sub = sub["data"]
    items = call("GET", f"/reviewSubmissions/{sub['id']}/items")
    if not items or not items.get("data"):
        it = call("POST", "/reviewSubmissionItems", {"data": {"type": "reviewSubmissionItems",
             "relationships": {"reviewSubmission": {"data": {"type": "reviewSubmissions", "id": sub["id"]}},
                               "appStoreVersion": {"data": {"type": "appStoreVersions", "id": v["id"]}}}}})
        if not it: return
    res = call("PATCH", f"/reviewSubmissions/{sub['id']}", {"data": {"type": "reviewSubmissions", "id": sub["id"], "attributes": {"submitted": True}}})
    if res: note("SUBMITTED for review: state " + res["data"]["attributes"]["state"])

step("status", status)
if os.environ.get("STATUS_ONLY") == "1":
    print("done"); sys.exit(0)
step("attach newest build", attach_build)
step("version metadata", version_meta)
step("builds", builds)
step("content rights", content_rights)
step("app info", app_info)
if os.environ.get("SKIP_SCREENSHOTS") != "1": step("screenshots", screenshots)
step("submit", submit)
print("done")
