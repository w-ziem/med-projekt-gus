# Shared BDL API client: every response is cached in data/raw/bdl_cache/ (file name = md5 of URL),
# so reruns send no requests. Uses curl because the GUS WAF rejects Python urllib (see notes/bdl_api.md).
import hashlib, json, os, subprocess, time

API = "https://bdl.stat.gov.pl/api/v1"
CACHE_DIR = "data/raw/bdl_cache"
KEY = next((l.split("=", 1)[1].strip().strip('"') for l in open(".env", encoding="utf-8") if l.startswith("BDL_API_KEY=")), None)
DELAY = 2.0 if KEY else 9.5  # anonymous limit is 100 requests / 15 min
MAX_REQ = 200  # safety cap per run
n_req = 0


def fetch(url):
    global n_req
    f = os.path.join(CACHE_DIR, hashlib.md5(url.encode()).hexdigest() + ".json")
    if os.path.exists(f):
        return json.load(open(f, encoding="utf-8"))
    n_req += 1
    if n_req > MAX_REQ:
        raise SystemExit("request cap hit")
    cmd = ["curl", "-s", "-f", "--retry", "1", "--retry-delay", "20", "-H", "Accept: application/json"]
    if KEY:
        cmd += ["-H", f"X-ClientId: {KEY}"]
    r = subprocess.run(cmd + [url], capture_output=True, check=True)
    d = json.loads(r.stdout.decode("utf-8"))
    os.makedirs(CACHE_DIR, exist_ok=True)
    json.dump(d, open(f, "w", encoding="utf-8"), ensure_ascii=False)
    time.sleep(DELAY)
    return d


def get(path):
    """All pages of a list endpoint, e.g. get("subjects?parent-id=K3")."""
    res, page = [], 0
    while True:
        d = fetch(f"{API}/{path}&lang=pl&format=json&page-size=100&page={page}")
        res += d["results"]
        if "next" not in d.get("links", {}):
            return res
        page += 1
