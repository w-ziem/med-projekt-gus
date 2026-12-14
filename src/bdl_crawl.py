# Crawls the BDL subject tree K -> G -> P for selected categories into data/raw/bdl_subjects.json.
# Run from repo root: python src/bdl_crawl.py
import json
from bdl_api import get
import bdl_api

ORDER = ["K40", "K4", "K3", "K25", "K27", "K28", "K48", "K11", "K31", "K20", "K8", "K22", "K12", "K18", "K1", "K9", "K21"]
rows = []
for k in ORDER:
    for g in get(f"subjects?parent-id={k}"):
        if max(g.get("levels") or [0]) < 5:  # levels = lowest levels with data; 5 = powiat
            continue
        for p in get(f"subjects?parent-id={g['id']}"):
            rows.append({"K": k, "G": g["id"], "Gname": g["name"], "P": p["id"], "Pname": p["name"],
                         "levels": p.get("levels"), "hasVariables": p.get("hasVariables")})
    print(k, len(rows), "requests:", bdl_api.n_req, flush=True)
json.dump(rows, open("data/raw/bdl_subjects.json", "w", encoding="utf-8"), ensure_ascii=False, indent=0)
