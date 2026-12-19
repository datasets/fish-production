"""Build world and country fish production (capture fisheries and aquaculture) since 1950, from the FAO Global
Fishery and Aquaculture Production statistics (FishStat), release 2026.1.0.

Reads Global_production_quantity.csv (one row per country, species, fishing area, production source and year)
from the release zip, keeps quantities in tonnes live weight (drops counts of animals, such as crocodiles and
pearls) and sums by country and year into four columns, using FAO's yearbook groups:
  capture / aquaculture: aquatic animals (fish, crustaceans, molluscs and other aquatic animals), as in the FAO
    Yearbook totals; aquaculture is freshwater, brackishwater and marine combined
  algae_capture / algae_aquaculture: seaweeds and other aquatic plants
Other aquatic products (aquatic mammals, crocodiles, corals, sponges, pearls and shells) are left out, as in the
Yearbook. Writes data/fish-production-by-country.csv and data/fish-production-world.csv.
Standard library only. Run: python3 scripts/build.py [path/to/GlobalProduction.zip]
"""
import collections
import csv
import io
import sys
import urllib.request
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
URL = "https://www.fao.org/fishery/static/Data/GlobalProduction_2026.1.0.zip"
UA = "datahub-commons-refresh/1.0 (+https://github.com/datasets; hello@datahub.io)"
GROUPS = {"Aquatic animals (Fish, crustaceans and molluscs, etc.)": "", "Algae (Aquatic plants)": "algae_"}
COLS = ["capture", "aquaculture", "algae_capture", "algae_aquaculture"]


def table(z, name):
    return csv.DictReader(io.TextIOWrapper(z.open(name), encoding="utf-8-sig"))


def tonnes(v):
    """FAO values are tonnes, mostly whole; keep up to two decimals, without trailing zeros."""
    t = f"{round(v, 2):.2f}".rstrip("0").rstrip(".")
    return "0" if t in ("-0", "") else t


def main():
    if len(sys.argv) > 1:
        z = zipfile.ZipFile(sys.argv[1])
    else:
        req = urllib.request.Request(URL, headers={"User-Agent": UA})
        z = zipfile.ZipFile(io.BytesIO(urllib.request.urlopen(req, timeout=300).read()))
    species = {r["3A_Code"]: r["Yearbook_Group_En"] for r in table(z, "CL_FI_SPECIES_GROUPS.csv")}
    countries = {r["UN_Code"]: r for r in table(z, "CL_FI_COUNTRY_GROUPS.csv")}
    sums = collections.defaultdict(lambda: dict.fromkeys(COLS, 0.0))
    for r in table(z, "Global_production_quantity.csv"):
        if r["MEASURE"] != "Q_tlw":
            continue
        prefix = GROUPS.get(species[r["SPECIES.ALPHA_3_CODE"]])
        if prefix is None:
            continue
        source = "capture" if r["PRODUCTION_SOURCE_DET.CODE"] == "CAPTURE" else "aquaculture"
        assert r["PRODUCTION_SOURCE_DET.CODE"] in ("CAPTURE", "FRESHWATER", "BRACKISHWATER", "MARINE"), r
        sums[(r["COUNTRY.UN_CODE"], int(r["PERIOD"]))][prefix + source] += float(r["VALUE"] or 0)
    keys = sorted(sums, key=lambda k: (countries[k[0]]["Name_En"], k[1]))
    with open(ROOT / "data" / "fish-production-by-country.csv", "w", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["country_code", "country", "year", *COLS])
        for code, year in keys:
            if not any(sums[(code, year)].values()):
                continue  # FAO lists some territories with all-zero years (Netherlands Antilles after 2010)
            c = countries[code]
            w.writerow([c["ISO3_Code"] or code, c["Name_En"], year, *(tonnes(sums[(code, year)][k]) for k in COLS)])
    world = collections.defaultdict(lambda: dict.fromkeys(COLS, 0.0))
    for (code, year), v in sums.items():
        for k in COLS:
            world[year][k] += v[k]
    years = sorted(world)
    assert years[0] == 1950 and years == list(range(1950, years[-1] + 1)), years[:3]
    with open(ROOT / "data" / "fish-production-world.csv", "w", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["year", *COLS])
        for y in years:
            w.writerow([y, *(tonnes(world[y][k]) for k in COLS)])
    assert len({(countries[c]["ISO3_Code"] or c) for c, _ in keys}) == len({c for c, _ in keys})
    print(f"{len(keys)} country-years, {years[0]}..{years[-1]}")


if __name__ == "__main__":
    main()
