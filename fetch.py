import json, re, time, datetime as dt, urllib.request

IST = dt.timezone(dt.timedelta(hours=5, minutes=30))
day = lambda t: dt.datetime.fromtimestamp(int(t), IST).strftime("%Y-%m-%d")

def get(url, body=None):
    headers = {"User-Agent": "Mozilla/5.0", "Content-Type": "application/json", "Referer": "https://leetcode.com"}
    req = urllib.request.Request(url, json.dumps(body).encode() if body else None, headers)
    with urllib.request.urlopen(req, timeout=30) as r:
        return r.read().decode()

def codeforces(h, solved, contests):
    def api(path):
        time.sleep(2.1)  # Codeforces rate limit
        return json.loads(get("https://codeforces.com/api/" + path))["result"]
    for s in reversed(api(f"user.status?handle={h}")):
        if s.get("verdict") == "OK":
            p = s["problem"]
            solved.setdefault(f'cf:{p.get("contestId")}{p["index"]}', day(s["creationTimeSeconds"]))
    for c in api(f"user.rating?handle={h}"):
        contests[f'cf:{c["contestId"]}'] = {"name": c["contestName"], "date": day(c["ratingUpdateTimeSeconds"]),
            "rank": c["rank"], "rating": c["newRating"]}

def leetcode(u, solved, contests):
    q = """query($u:String!){
      recentAcSubmissionList(username:$u,limit:20){titleSlug timestamp}
      userContestRankingHistory(username:$u){attended rating ranking contest{title startTime}}}"""
    d = json.loads(get("https://leetcode.com/graphql", {"query": q, "variables": {"u": u}}))["data"]
    for s in reversed(d["recentAcSubmissionList"] or []):
        solved.setdefault("lc:" + s["titleSlug"], day(s["timestamp"]))
    for c in d["userContestRankingHistory"] or []:
        if c["attended"]:
            title = c["contest"]["title"]
            contests["lc:" + title] = {"name": title, "date": day(c["contest"]["startTime"]),
                "rank": c["ranking"], "rating": round(c["rating"])}

def codechef(u, solved, contests):
    html = get("https://www.codechef.com/users/" + u)
    m = re.search(r"var all_rating\s*=\s*(\[.*?\]);", html, re.S)
    if not m:
        raise ValueError("contest data not found on profile page")
    for c in json.loads(m.group(1)):
        contests["cc:" + c["code"]] = {"name": c["name"], "date": c["end_date"][:10],
            "rank": int(c["rank"]), "rating": int(c["rating"])}

try:
    old = {f["name"]: f for f in json.load(open("data.json"))["friends"]}
except (OSError, ValueError, KeyError):
    old = {}

out = []
for f in json.load(open("friends.json")):
    prev = old.get(f["name"], {})
    solved, contests, errors = prev.get("solved", {}), prev.get("contests", {}), []
    for fn in (codeforces, leetcode, codechef):
        handle = f.get(fn.__name__, "").strip()
        if handle:
            try:
                fn(handle, solved, contests)
            except Exception as e:
                errors.append(fn.__name__)
                print(f["name"], fn.__name__, "failed:", e)
    out.append({"name": f["name"], "solved": solved, "contests": contests, "errors": errors})

json.dump({"updated": dt.datetime.now(IST).strftime("%d %b, %I:%M %p IST"), "friends": out}, open("data.json", "w"))
