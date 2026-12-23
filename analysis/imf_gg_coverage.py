"""IMF「世界経済見通し」の一般政府の歳出（名目GDP比）について、国ごとの範囲の注記を一覧にする。
入力：data/imf/raw_GGX_NGDP.csv（IMF.RES:WEO）。出力：output/imf_gg_coverage.csv"""
import csv
import os

BASE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
csv.field_size_limit(10**8)
names = {}
P = os.path.join(BASE, "data/imf/weo_gg_revenue_expenditure_pct_gdp.csv")
rows = {}
for r in csv.DictReader(open(os.path.join(BASE, "data/imf/raw_GGX_NGDP.csv"), encoding="utf-8-sig")):
    if r["TIME_PERIOD"] == "2024":
        rows[r["COUNTRY"]] = r

if __name__ == "__main__":
    print(open(P, encoding="utf-8-sig").readline()[:200])
    out = []
    for c, r in rows.items():
        comp = r.get("FISCAL_SECTOR_GENERAL_GOVERNMENT_COMPOSITION") or ""
        out.append({"国": c, "歳出GDP比_2024": r["OBS_VALUE"], "一般政府の範囲": comp, "社会保障基金の記載": "あり" if "social security" in comp.lower() else ("注記なし" if not comp else "なし"),
                    "方法の注記": r.get("METHODOLOGY_NOTES") or "", "基準": r.get("METHODOLOGY") or ""})
    out.sort(key=lambda x: float(x["歳出GDP比_2024"] or 999))
    with open(os.path.join(BASE, "output/imf_gg_coverage.csv"), "w", encoding="utf-8-sig", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=list(out[0])); w.writeheader(); w.writerows(out)
    from collections import Counter
    print(len(out), Counter(x["社会保障基金の記載"] for x in out))
    want = "JPN TWN KOR SGP HKG MAC IRL CHE USA GBR DEU FRA SWE NOR DNK NLD AUS NZL CAN CHL MEX ISR ITA ESP AUT BEL FIN".split()
    for x in out:
        if (x["歳出GDP比_2024"] and float(x["歳出GDP比_2024"]) <= 25) or x["国"] in want:
            print(x["国"], x["歳出GDP比_2024"][:5], x["社会保障基金の記載"], "|", x["一般政府の範囲"][:140], "|", x["方法の注記"][:230])
