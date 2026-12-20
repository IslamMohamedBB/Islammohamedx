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

def call(method, path, body=None, ok=(200, 201, 204)):
    url = path if path.startswith("http") else API + path
    r = requests.request(method, url, headers={"Authorization": "Bearer " + tok(), "Content-Type": "application/json"},
                         data=json.dumps(body) if body is not None else None, timeout=60)
    if r.status_code not in ok:
        print(f"!! {method} {path} -> {r.status_code}: {r.text[:800]}")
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

step("content rights", content_rights)
step("app info", app_info)
step("screenshots", screenshots)
print("done")
