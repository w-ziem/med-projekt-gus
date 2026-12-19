# Builds the powiat dataset for 2024 from BDL (see docs/cechy.md).
# Output: data/interim/powiaty_2024_przed_czyszczeniem.csv (raw values + attribute codes) and data/processed/powiaty_2024.csv.
# Run from repo root: python src/build_dataset.py
import datetime, os
import pandas as pd
import bdl_api

YEAR = 2024
# column name -> (BDL variable id, year); NSP education exists only for 2021
VARS = {
    "wynagrodzenie": (64428, YEAR),
    "stopa_bezrobocia": (60270, YEAR),
    "bezrobotni_na_oferte": (1702029, YEAR),
    "pct_pracujacy_A": (1725160, YEAR),
    "pct_pracujacy_BE": (1725161, YEAR),
    "pct_pracujacy_F": (1725162, YEAR),
    "pct_pracujacy_GNRU": (1725163, YEAR),
    "pct_pracujacy_OQ": (1725164, YEAR),
    "podmioty_na_10k": (60530, YEAR),
    "firmy_50plus_na_10k": (634131, YEAR),
    "kapital_zagr_na_mieszk": (395390, YEAR),
    "inwestycje_na_mieszk": (397832, YEAR),
    "produkcja_na_mieszk": (148608, YEAR),
    "pct_miasto": (63367, YEAR),
    "gestosc": (60559, YEAR),
    "pct_produkcyjny": (60566, YEAR),
    "mediana_wieku": (746289, YEAR),
    "przyrost_nat_na_1000": (450551, YEAR),
    "saldo_migracji": (202545, YEAR),
    "nsp_ludnosc_13plus": (1671256, 2021),
    "nsp_wyzsze": (1671257, 2021),
    "studenci": (377822, YEAR),
    "dochody_powiatu_na_mieszk": (60505, YEAR),
    "ue_na_mieszk": (396245, YEAR),
    "pow_mieszk_na_osobe": (60573, YEAR),
    "mieszkania_oddane_na_1000": (747060, YEAR),
    "samochody_na_1000": (60533, YEAR),
    "lekarze_na_10k": (454185, YEAR),  # already per 10k despite unit "osoba"
    "noclegi_na_1000": (60300, YEAR),
    "emisja_bez_co2": (1509, YEAR),
    "powierzchnia_km2": (2018, YEAR),
    "ludnosc_tys": (1645341, YEAR),
}
# BDL attribute codes meaning "no data" (value is reported as 0); see notes/bdl_api.md
MISSING_ATTR = {4, 14, 15, 50, 91}

# 1. long file: one row per (unit, variable)
rows = []
for col, (var_id, year) in VARS.items():
    for unit in bdl_api.get(f"data/by-variable/{var_id}?unit-level=5&year={year}"):
        for v in unit["values"]:
            rows.append({"unit_id": unit["id"], "kolumna": col, "var_id": var_id, "rok": v["year"],
                         "wartosc": v["val"], "atrybut": v["attrId"]})
long = pd.DataFrame(rows)
os.makedirs("data/interim", exist_ok=True)
long.to_csv("data/interim/powiaty_2024_przed_czyszczeniem.csv", index=False, encoding="utf-8")

# 2. wide file: one row per powiat
long.loc[long["atrybut"].isin(MISSING_ATTR), "wartosc"] = None
wide = long.pivot(index="unit_id", columns="kolumna", values="wartosc")[list(VARS)]

units = pd.DataFrame(bdl_api.get("units?level=5")).set_index("id")
df = pd.DataFrame({
    "teryt": units.index.str[2:4] + units.index.str[7:9],
    "nazwa": units["name"],
    "wojewodztwo": units.index.str[2:4],
    "podregion": units["parentId"],
    "miasto_npp": (units["kind"] == "2").astype(int),
}, index=units.index).join(wide)
df = df[df["wynagrodzenie"].notna()]  # drops historical units that have no 2024 data

sekcje = [c for c in df if c.startswith("pct_pracujacy_")]
# BE is hidden (statistical secrecy) in some powiats; shares sum to 100, so it is recoverable exactly
df["pct_pracujacy_BE"] = df["pct_pracujacy_BE"].fillna(100 - df[sekcje].drop(columns="pct_pracujacy_BE").sum(axis=1))
# cities with powiat rights have no separate powiat budget: BDL reports 0, which means "not applicable"
df.loc[df["miasto_npp"] == 1, "dochody_powiatu_na_mieszk"] = None

ludnosc = df["ludnosc_tys"] * 1000
df["saldo_migracji_na_1000"] = df["saldo_migracji"] / ludnosc * 1000
df["pct_wyzsze"] = df["nsp_wyzsze"] / df["nsp_ludnosc_13plus"] * 100
df["studenci_na_1000"] = df["studenci"].fillna(0) / ludnosc * 1000  # no university = no row in BDL
df["emisja_na_km2"] = df["emisja_bez_co2"] / df["powierzchnia_km2"]
df = df.drop(columns=["saldo_migracji", "nsp_wyzsze", "nsp_ludnosc_13plus", "studenci", "emisja_bez_co2"])
df["ludnosc"] = ludnosc.round().astype("Int64")
df = df.drop(columns="ludnosc_tys").sort_values("teryt").reset_index(drop=True)

# self-checks
assert len(df) == 380, len(df)
assert df["teryt"].is_unique
assert df["miasto_npp"].sum() == 66, df["miasto_npp"].sum()
assert df["wojewodztwo"].nunique() == 16
assert df.loc[df["teryt"] == "1465", "lekarze_na_10k"].item() > 50  # Warsaw sanity check
suma = df[sekcje].sum(axis=1)
assert ((suma - 100).abs() < 1.5).all(), suma.describe()

os.makedirs("data/processed", exist_ok=True)
df.to_csv("data/processed/powiaty_2024.csv", index=False, encoding="utf-8")
print(f"rows={len(df)} cols={df.shape[1]} requests={bdl_api.n_req} downloaded={datetime.date.today()}")
print(long.groupby("kolumna")["atrybut"].value_counts().unstack(fill_value=0).to_string())
