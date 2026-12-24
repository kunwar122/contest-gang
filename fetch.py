import json, os, re, time, datetime as dt, urllib.request

IST = dt.timezone(dt.timedelta(hours=5, minutes=30))
day = lambda t: dt.datetime.fromtimestamp(int(t), IST).strftime("%Y-%m-%d")
URL, KEY = os.environ["SUPABASE_URL"].rstrip("/"), os.environ["SUPABASE_KEY"]

def get(url, body=None, headers=None):
    h = headers or {"User-Agent": "Mozilla/5.0", "Referer": "https://leetcode.com"}
    h["Content-Type"] = "application/json"
    req = urllib.request.Request(url, json.dumps(body).encode() if body else None, h)
    with urllib.request.urlopen(req, timeout=30) as r:
        return r.read().decode()

def db(path, body=None):
    h = {"apikey": KEY, "User-Agent": "contest-gang", "Prefer": "resolution=merge-duplicates"}
    if KEY.startswith("eyJ"):
        h["Authorization"] = "Bearer " + KEY
    text = get(f"{URL}/rest/v1/{path}", body, h)
    return json.loads(text) if text else None

def codeforces(u, d):
    def api(p):
        time.sleep(2.1)
        return json.loads(get("https://codeforces.com/api/" + p))["result"]
    mine = {}
    for s in reversed(api(f"user.status?handle={u}")):
        if s.get("verdict") == "OK":
            p = s["problem"]
            mine.setdefault(f'cf:{p.get("contestId")}{p["index"]}', day(s["creationTimeSeconds"]))
    d["solved"].update(mine)
    d["total"]["cf"] = len(mine)
    for c in api(f"user.rating?handle={u}"):
        d["contests"][f'cf:{c["contestId"]}'] = {"name": c["contestName"], "date": day(c["ratingUpdateTimeSeconds"]),
            "rank": c["rank"], "rating": c["newRating"]}

def leetcode(u, d):
    q = """query($u:String!){
      matchedUser(username:$u){submitStats{acSubmissionNum{difficulty count}}}
      recentAcSubmissionList(username:$u,limit:20){titleSlug timestamp}
      userContestRankingHistory(username:$u){attended rating ranking contest{title startTime}}}"""
    r = json.loads(get("https://leetcode.com/graphql", {"query": q, "variables": {"u": u}}))["data"]
    d["total"]["lc"] = next(x["count"] for x in r["matchedUser"]["submitStats"]["acSubmissionNum"] if x["difficulty"] == "All")
    for s in reversed(r["recentAcSubmissionList"] or []):
        d["solved"].setdefault("lc:" + s["titleSlug"], day(s["timestamp"]))
    for c in r["userContestRankingHistory"] or []:
        if c["attended"]:
            t = c["contest"]["title"]
            d["contests"]["lc:" + t] = {"name": t, "date": day(c["contest"]["startTime"]),
                "rank": c["ranking"], "rating": round(c["rating"])}

def codechef(u, d):
    html = get("https://www.codechef.com/users/" + u)
    n = re.search(r"Total Problems Solved:\s*(\d+)", html)
    if n:
        d["total"]["cc"] = int(n.group(1))
    m = re.search(r"var all_rating\s*=\s*(\[.*?\]);", html, re.S)
    for c in json.loads(m.group(1)):
        d["contests"]["cc:" + c["code"]] = {"name": c["name"], "date": c["end_date"][:10],
            "rank": int(c["rank"]), "rating": int(c["rating"])}

old = {s["member_id"]: s["data"] for s in db("stats?select=*")}
for m in db("members?select=*"):
    d = old.get(m["id"], {"solved": {}, "total": {}, "contests": {}, "handles": {}})
    errors = []
    for site, fn, prefix in (("codeforces", codeforces, "cf"), ("leetcode", leetcode, "lc"), ("codechef", codechef, "cc")):
        u = m[site]
        if d["handles"].get(site, u) != u:  # username changed: drop the old data
            d["solved"] = {k: v for k, v in d["solved"].items() if not k.startswith(prefix)}
            d["contests"] = {k: v for k, v in d["contests"].items() if not k.startswith(prefix)}
            d["total"].pop(prefix, None)
        d["handles"][site] = u
        if u:
            try:
                fn(u, d)
            except Exception as e:
                errors.append(site)
                print(m["name"], site, "failed:", e)
    d["errors"] = errors
    db("stats", {"member_id": m["id"], "data": d, "updated": dt.datetime.now(IST).isoformat()})
