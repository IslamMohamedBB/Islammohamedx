"""App Store Connect automation for the CTRL Solutions iOS app (API key, no Apple ID session).

Runs the steps listed in ios/store/steps.txt, in order, one per line:
  bundle   register the bundle ID (if it is not registered yet)
  whoami   list the account's apps and bundle IDs
  status   version states + latest builds
  info     categories, name/subtitle/privacy URL per language (ar primary, en-US added)
  meta     version text per language, copyright, release type, version string = newest build
  rights   content-rights answer
  age      age-rating answers (prints the current declaration first)
  review   App Review contact + notes
  shots    screenshots per language from ios/store/screenshots/<ar|en>/*.png (6.9" class, 1290x2796)
  attach   attach the newest VALID build to the version
  territories  take listing.json excludeTerritories off sale, list availability statuses
  submit   send the version to App Review
A manual run (workflow_dispatch) can pass its own list in the STEPS env var (comma separated); it then
replaces steps.txt, so a status check never re-runs submit.
Results are printed and also written as ::notice:: annotations.
"""
import glob, hashlib, json, os, sys, time

import jwt
import requests

HERE = os.path.dirname(os.path.abspath(__file__))
KEY_ID = os.environ["ASC_KEY_ID"]
ISSUER = os.environ["ASC_ISSUER_ID"]
KEY = open(os.environ["KEY_PATH"]).read()
API = "https://api.appstoreconnect.apple.com"
CFG = json.load(open(os.path.join(HERE, "listing.json"), encoding="utf-8"))
BUNDLE_ID = CFG["bundleId"]


def tok():
    now = int(time.time())
    return jwt.encode({"iss": ISSUER, "iat": now, "exp": now + 1100, "aud": "appstoreconnect-v1"}, KEY,
                      algorithm="ES256", headers={"kid": KEY_ID, "typ": "JWT"})


def note(msg):
    print("::notice::" + str(msg).replace("\n", " ")[:900], flush=True)


def call(method, path, body=None, ok=(200, 201, 204)):
    url = path if path.startswith("http") else API + (path if path.startswith("/v") else "/v1" + path)
    r = requests.request(method, url, headers={"Authorization": "Bearer " + tok(), "Content-Type": "application/json"},
                         data=json.dumps(body) if body is not None else None, timeout=90)
    if r.status_code not in ok:
        detail = r.text[:900]
        assoc = []
        try:
            errs = r.json().get("errors", [])
            detail = " | ".join((e.get("code", "") + ": " + e.get("detail", e.get("title", ""))) for e in errs)
            # STATE_ERROR responses list what blocks the action under meta.associatedErrors {resource path: [errors]}
            for e in errs:
                for res, lst in ((e.get("meta") or {}).get("associatedErrors") or {}).items():
                    for a in lst:
                        assoc.append(f"{res}: {a.get('code', '')}: {a.get('detail', a.get('title', ''))}")
        except Exception:
            pass
        print(f"!! {method} {path} -> {r.status_code}: {detail}", flush=True)
        note(f"ERR {method} {path.split('?')[0]} {r.status_code}: {detail}")
        for a in assoc:  # one annotation per blocking item, so none is cut off
            print("   - " + a, flush=True)
            note("BLOCKER " + a)
        return None
    return r.json() if r.text else {}


def app():
    res = call("GET", f"/apps?filter[bundleId]={BUNDLE_ID}&fields[apps]=name,bundleId,sku,primaryLocale")
    data = (res or {}).get("data") or []
    if not data:
        note("APP not found for bundle " + BUNDLE_ID + " (create the app record in App Store Connect first)")
        return None
    return data[0]


def editable_version(app_id):
    vers = call("GET", f"/apps/{app_id}/appStoreVersions?filter[platform]=IOS&limit=5")["data"]
    for v in vers:
        if v["attributes"]["appStoreState"] in ("PREPARE_FOR_SUBMISSION", "DEVELOPER_REJECTED", "REJECTED",
                                                 "METADATA_REJECTED", "INVALID_BINARY"):
            return v
    return None


# ----------------------------------------------------------------------------- steps

def step_bundle():
    res = call("GET", f"/bundleIds?filter[identifier]={BUNDLE_ID}&limit=5")
    found = [b for b in (res or {}).get("data", []) if b["attributes"]["identifier"] == BUNDLE_ID]
    if found:
        note(f"BUNDLE already registered: {BUNDLE_ID} ({found[0]['attributes']['name']})")
        return
    r = call("POST", "/bundleIds", {"data": {"type": "bundleIds", "attributes": {
        "identifier": BUNDLE_ID, "name": CFG["bundleName"], "platform": "IOS"}}})
    if r:
        note(f"BUNDLE registered: {BUNDLE_ID}")


def step_whoami():
    apps = call("GET", "/apps?fields[apps]=name,bundleId,primaryLocale&limit=50")
    for a in (apps or {}).get("data", []):
        note(f"APP {a['id']} {a['attributes']['name']} [{a['attributes']['bundleId']}] {a['attributes'].get('primaryLocale')}")
    bids = call("GET", "/bundleIds?fields[bundleIds]=identifier,name,platform&limit=50")
    note("BUNDLE IDS: " + ", ".join(b["attributes"]["identifier"] for b in (bids or {}).get("data", [])))


def step_status():
    a = app()
    if not a:
        return
    note(f"APP {a['id']} {a['attributes']['name']} primaryLocale={a['attributes'].get('primaryLocale')}")
    for v in call("GET", f"/apps/{a['id']}/appStoreVersions?filter[platform]=IOS&limit=5")["data"]:
        note("STATUS version " + v["attributes"]["versionString"] + ": " + v["attributes"]["appStoreState"])
    bs = call("GET", f"/builds?filter[app]={a['id']}&sort=-uploadedDate&limit=5")
    for b in (bs or {}).get("data", []):
        at = b["attributes"]
        note(f"BUILD {at['version']} {at['processingState']} uploaded {at.get('uploadedDate')}")
    subs = call("GET", f"/reviewSubmissions?filter[app]={a['id']}&filter[platform]=IOS&limit=5")
    for s in (subs or {}).get("data", []):
        at = s["attributes"]
        note(f"REVIEW submission {at.get('state')} submitted {at.get('submittedDate')}")


def step_info():
    a = app()
    if not a:
        return
    infos = call("GET", f"/apps/{a['id']}/appInfos")["data"]
    info = next((i for i in infos if i["attributes"].get("appStoreState") not in ("READY_FOR_SALE",)), infos[0])
    iid = info["id"]
    rel = {"primaryCategory": {"data": {"type": "appCategories", "id": CFG["primaryCategory"]}}}
    if CFG.get("secondaryCategory"):
        rel["secondaryCategory"] = {"data": {"type": "appCategories", "id": CFG["secondaryCategory"]}}
    call("PATCH", f"/appInfos/{iid}", {"data": {"type": "appInfos", "id": iid, "relationships": rel}})
    locs = {l["attributes"]["locale"]: l for l in call("GET", f"/appInfos/{iid}/appInfoLocalizations")["data"]}
    for loc, t in CFG["locales"].items():
        attrs = {"name": t["name"], "subtitle": t["subtitle"], "privacyPolicyUrl": t["privacyUrl"]}
        cur = locs.get(loc)
        if cur:
            r = call("PATCH", f"/appInfoLocalizations/{cur['id']}", {"data": {"type": "appInfoLocalizations", "id": cur["id"], "attributes": attrs}})
        else:
            r = call("POST", "/appInfoLocalizations", {"data": {"type": "appInfoLocalizations", "attributes": dict(attrs, locale=loc),
                     "relationships": {"appInfo": {"data": {"type": "appInfos", "id": iid}}}}})
        note(f"INFO {loc}: {'ok' if r else 'failed'} ({t['name']} / {t['subtitle']})")


def newest_build(app_id, valid_only=True):
    q = f"/builds?filter[app]={app_id}&sort=-uploadedDate&limit=1" + ("&filter[processingState]=VALID" if valid_only else "")
    data = (call("GET", q) or {}).get("data") or []
    return data[0] if data else None


def step_meta():
    a = app()
    if not a:
        return
    v = editable_version(a["id"])
    if not v:
        note("META: no editable version")
        return
    attrs = {"copyright": CFG["copyright"], "releaseType": "AFTER_APPROVAL"}
    b = newest_build(a["id"], valid_only=False)
    if b:
        # the build's CFBundleShortVersionString lives on its preReleaseVersion
        pre = call("GET", f"/builds/{b['id']}/preReleaseVersion")
        if pre and pre.get("data"):
            want = pre["data"]["attributes"]["version"]
            if want != v["attributes"]["versionString"]:
                attrs["versionString"] = want
    call("PATCH", f"/appStoreVersions/{v['id']}", {"data": {"type": "appStoreVersions", "id": v["id"], "attributes": attrs}})
    locs = {l["attributes"]["locale"]: l for l in call("GET", f"/appStoreVersions/{v['id']}/appStoreVersionLocalizations")["data"]}
    for loc, t in CFG["locales"].items():
        body = {"description": open(os.path.join(HERE, t["descriptionFile"]), encoding="utf-8").read().strip(),
                "keywords": t["keywords"], "promotionalText": t["promotionalText"],
                "supportUrl": t["supportUrl"], "marketingUrl": t["marketingUrl"]}
        cur = locs.get(loc)
        if cur:
            r = call("PATCH", f"/appStoreVersionLocalizations/{cur['id']}", {"data": {"type": "appStoreVersionLocalizations", "id": cur["id"], "attributes": body}})
        else:
            r = call("POST", "/appStoreVersionLocalizations", {"data": {"type": "appStoreVersionLocalizations", "attributes": dict(body, locale=loc),
                     "relationships": {"appStoreVersion": {"data": {"type": "appStoreVersions", "id": v["id"]}}}}})
        note(f"META {loc}: {'ok' if r else 'failed'}")
    note("META version " + attrs.get("versionString", v["attributes"]["versionString"]))


def step_territories():
    """Take the territories in listing.json "excludeTerritories" off sale (China mainland: new apps there need
    AI-content and security-assessment filings at submission); leave every other territory as it is."""
    a = app()
    if not a:
        return
    ex = set(CFG.get("excludeTerritories", []))
    av = call("GET", f"/apps/{a['id']}/appAvailabilityV2")
    if not av:
        return
    url = f"/v2/appAvailabilities/{av['data']['id']}/territoryAvailabilities?limit=200&include=territory"
    total, on, statuses = 0, 0, {}
    while url:
        res = call("GET", url)
        if not res:
            return
        for t in res["data"]:
            terr = t["relationships"]["territory"]["data"]["id"]
            at = t["attributes"]
            total += 1
            on += 1 if at.get("available") else 0
            for s in at.get("contentStatuses") or []:
                statuses.setdefault(s, []).append(terr)
            if terr in ex and at.get("available"):
                r = call("PATCH", f"/territoryAvailabilities/{t['id']}",
                         {"data": {"type": "territoryAvailabilities", "id": t["id"], "attributes": {"available": False}}})
                note(f"TERRITORY {terr} taken off sale: " + ("ok" if r else "failed"))
            elif terr in ex:
                note(f"TERRITORY {terr} already off sale")
        url = (res.get("links") or {}).get("next")
    note(f"TERRITORIES {total} listed, {on} were available")
    for s, terrs in sorted(statuses.items()):
        note(f"TERRITORY status {s}: {len(terrs)} ({','.join(sorted(terrs)[:40])})")


def step_rights():
    a = app()
    if not a:
        return
    r = call("PATCH", f"/apps/{a['id']}", {"data": {"type": "apps", "id": a["id"], "attributes": {"contentRightsDeclaration": CFG["contentRights"]}}})
    note("RIGHTS " + CFG["contentRights"] + (" ok" if r else " failed"))


def step_age():
    a = app()
    if not a:
        return
    infos = call("GET", f"/apps/{a['id']}/appInfos")["data"]
    info = next((i for i in infos if i["attributes"].get("appStoreState") not in ("READY_FOR_SALE",)), infos[0])
    cur = call("GET", f"/appInfos/{info['id']}/ageRatingDeclaration")
    if not cur or not cur.get("data"):
        note("AGE: no declaration resource")
        return
    did, attrs = cur["data"]["id"], cur["data"]["attributes"]
    note("AGE current: " + json.dumps(attrs, ensure_ascii=False))
    booleans = {"gambling", "lootBox", "unrestrictedWebAccess", "parentalControls", "ageAssurance", "userGeneratedContent",
                "socialMedia", "socialMediaAgeRestricted", "messagingAndChat", "sharedLocation", "advertising",
                "datingAndRelationships", "healthOrWellnessTopics"}
    levels = {"profanityOrCrudeHumor", "horrorOrFearThemes", "alcoholTobaccoOrDrugUseOrReferences", "medicalOrTreatmentInformation",
              "matureOrSuggestiveThemes", "sexualContentOrNudity", "sexualContentGraphicAndNudity", "violenceCartoonOrFantasy",
              "violenceRealistic", "violenceRealisticProlongedGraphicOrSadistic", "gunsOrOtherWeapons", "gamblingSimulated", "contests"}
    want = {k: False for k in booleans if k in attrs}
    want.update({k: "NONE" for k in levels if k in attrs})
    for k, val in CFG.get("ageOverrides", {}).items():
        want[k] = val
    if all(attrs.get(k) == v for k, v in want.items()):
        note("AGE already set (4+)")
        return
    r = call("PATCH", f"/ageRatingDeclarations/{did}", {"data": {"type": "ageRatingDeclarations", "id": did, "attributes": want}})
    note("AGE set: " + ("ok" if r else "failed"))


def account_review_phone(skip_app):
    """The App Review contact phone this account already uses on its other apps (never printed)."""
    for other in (call("GET", "/apps?fields[apps]=name&limit=50") or {}).get("data", []):
        if other["id"] == skip_app:
            continue
        for v in (call("GET", f"/apps/{other['id']}/appStoreVersions?filter[platform]=IOS&limit=3") or {}).get("data", []):
            d = call("GET", f"/appStoreVersions/{v['id']}/appStoreReviewDetail", ok=(200, 404))
            ph = ((d or {}).get("data") or {}).get("attributes", {}).get("contactPhone")
            if ph:
                return ph
    return ""


def step_review():
    a = app()
    if not a:
        return
    v = editable_version(a["id"])
    if not v:
        return
    attrs = {"contactFirstName": "Islam", "contactLastName": "Mohamed", "contactEmail": CFG["reviewEmail"],
             "notes": open(os.path.join(HERE, "review_notes.txt"), encoding="utf-8").read().strip(),
             "demoAccountRequired": False}
    phone = os.environ.get("REVIEW_PHONE", "").strip() or account_review_phone(a["id"])
    if phone:
        attrs["contactPhone"] = phone
    cur = call("GET", f"/appStoreVersions/{v['id']}/appStoreReviewDetail", ok=(200, 404))
    if cur and cur.get("data"):
        r = call("PATCH", f"/appStoreReviewDetails/{cur['data']['id']}", {"data": {"type": "appStoreReviewDetails", "id": cur["data"]["id"], "attributes": attrs}})
    else:
        r = call("POST", "/appStoreReviewDetails", {"data": {"type": "appStoreReviewDetails", "attributes": attrs,
                 "relationships": {"appStoreVersion": {"data": {"type": "appStoreVersions", "id": v["id"]}}}}})
    note(f"REVIEW details {'ok' if r else 'failed'} (phone set: {bool(phone)})")


def upload_set(loc_id, display, files):
    sets = call("GET", f"/appStoreVersionLocalizations/{loc_id}/appScreenshotSets")["data"]
    s = next((x for x in sets if x["attributes"]["screenshotDisplayType"] == display), None)
    if s is None:
        s = call("POST", "/appScreenshotSets", {"data": {"type": "appScreenshotSets", "attributes": {"screenshotDisplayType": display},
                 "relationships": {"appStoreVersionLocalization": {"data": {"type": "appStoreVersionLocalizations", "id": loc_id}}}}})["data"]
    for e in call("GET", f"/appScreenshotSets/{s['id']}/appScreenshots")["data"]:
        call("DELETE", f"/appScreenshots/{e['id']}")
    n = 0
    for f in files:
        data = open(f, "rb").read()
        res = call("POST", "/appScreenshots", {"data": {"type": "appScreenshots",
                   "attributes": {"fileName": os.path.basename(f), "fileSize": len(data)},
                   "relationships": {"appScreenshotSet": {"data": {"type": "appScreenshotSets", "id": s["id"]}}}}})["data"]
        for op in res["attributes"]["uploadOperations"]:
            chunk = data[op["offset"]: op["offset"] + op["length"]]
            h = {x["name"]: x["value"] for x in op.get("requestHeaders", [])}
            requests.request(op["method"], op["url"], headers=h, data=chunk, timeout=180).raise_for_status()
        call("PATCH", f"/appScreenshots/{res['id']}", {"data": {"type": "appScreenshots", "id": res["id"],
             "attributes": {"uploaded": True, "sourceFileChecksum": hashlib.md5(data).hexdigest()}}})
        n += 1
    return n


def step_shots():
    a = app()
    if not a:
        return
    v = editable_version(a["id"])
    if not v:
        return
    locs = {l["attributes"]["locale"]: l for l in call("GET", f"/appStoreVersions/{v['id']}/appStoreVersionLocalizations")["data"]}
    for loc, t in CFG["locales"].items():
        files = sorted(glob.glob(os.path.join(HERE, "screenshots", t["shots"], "*.png")))
        if loc not in locs or not files:
            note(f"SHOTS {loc}: skipped (localization {'ok' if loc in locs else 'missing'}, {len(files)} files)")
            continue
        n = upload_set(locs[loc]["id"], "APP_IPHONE_67", files)
        note(f"SHOTS {loc}: uploaded {n}")


def step_attach():
    a = app()
    if not a:
        return
    v = editable_version(a["id"])
    b = newest_build(a["id"])
    if not v or not b:
        note("ATTACH: " + ("no editable version" if not v else "no VALID build yet"))
        return
    r = call("PATCH", f"/appStoreVersions/{v['id']}/relationships/build", {"data": {"type": "builds", "id": b["id"]}})
    note(f"ATTACH build {b['attributes']['version']}: {'ok' if r is not None else 'failed'}")


def step_submit():
    a = app()
    if not a:
        return
    v = editable_version(a["id"])
    if not v:
        note("SUBMIT: no editable version")
        return
    subs = call("GET", f"/reviewSubmissions?filter[app]={a['id']}&filter[platform]=IOS&filter[state]=READY_FOR_REVIEW,WAITING_FOR_REVIEW,IN_REVIEW,UNRESOLVED_ISSUES")
    sub = subs["data"][0] if subs and subs.get("data") else None
    if sub and sub["attributes"]["state"] in ("WAITING_FOR_REVIEW", "IN_REVIEW"):
        note("SUBMIT already submitted: " + sub["attributes"]["state"])
        return
    if not sub:
        sub = call("POST", "/reviewSubmissions", {"data": {"type": "reviewSubmissions", "attributes": {"platform": "IOS"},
                   "relationships": {"app": {"data": {"type": "apps", "id": a["id"]}}}}})
        if not sub:
            return
        sub = sub["data"]
    items = call("GET", f"/reviewSubmissions/{sub['id']}/items")
    if not items or not items.get("data"):
        it = call("POST", "/reviewSubmissionItems", {"data": {"type": "reviewSubmissionItems", "relationships": {
            "reviewSubmission": {"data": {"type": "reviewSubmissions", "id": sub["id"]}},
            "appStoreVersion": {"data": {"type": "appStoreVersions", "id": v["id"]}}}}})
        if not it:
            return
    res = call("PATCH", f"/reviewSubmissions/{sub['id']}", {"data": {"type": "reviewSubmissions", "id": sub["id"], "attributes": {"submitted": True}}})
    if res:
        note("SUBMITTED for review: state " + res["data"]["attributes"]["state"])


STEPS = {k[5:]: v for k, v in globals().items() if k.startswith("step_")}

if __name__ == "__main__":
    override = os.environ.get("STEPS", "").strip()
    if override:
        wanted = [s.strip() for s in override.replace("\n", ",").split(",") if s.strip()]
    else:
        wanted = [l.strip() for l in open(os.path.join(HERE, "steps.txt")) if l.strip() and not l.startswith("#")]
    for name in wanted:
        print(f"== {name}", flush=True)
        try:
            STEPS[name]()
        except Exception as e:  # keep going so one failing step doesn't hide the others
            print(f"!! {name} failed: {e!r}", flush=True)
            note(f"STEP {name} crashed: {e!r}")
    print("done")
