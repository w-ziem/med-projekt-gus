# Fetches variable lists (ids, dimensions, units) for shortlisted BDL subjects into data/raw/bdl_variables.json.
# Run from repo root: python src/bdl_variables.py
import json
import bdl_api

SHORTLIST = [
    # target
    "P2497", "P4609", "P4610",
    # labour market and economy structure
    "P2392", "P4334", "P4411", "P4509", "P4457", "P2419", "P3800", "P3296", "P2755", "P2321",
    # demography and urbanisation
    "P2463", "P2425", "P2427", "P2426", "P3814", "P3428", "P1356",
    # human capital
    "P4315", "P3226",
    # public finance
    "P2410", "P2627", "P2915", "P3314",
    # housing and infrastructure
    "P3788", "P2430", "P3820", "P2420", "P3173", "P2396", "P1651", "P3540", "P1410",
]

out = {p: bdl_api.get(f"variables?subject-id={p}") for p in SHORTLIST}
json.dump(out, open("data/raw/bdl_variables.json", "w", encoding="utf-8"), ensure_ascii=False, indent=0)
print("subjects:", len(out), "variables:", sum(map(len, out.values())), "requests:", bdl_api.n_req)
