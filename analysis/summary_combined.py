"""
歳出・歳入の統合サマリー

歳出: output/friedman_items_r8.csv   一般会計の科目別の試算
歳入: output/revenue_reform_r8.csv   公課ごとの改革の試算（analysis/revenue_reform.py が作る）
名目GDP は令和8年度の政府見通し 691.9兆円。
"""
import csv
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
GDP = 6_919_000  # 億円


def load_csv(path):
    with open(path, encoding="utf-8-sig") as f:
        return list(csv.DictReader(f))


exp_rows = load_csv(ROOT / "output/friedman_items_r8.csv")
total_row = next(r for r in exp_rows if r["所管"] == "【合計】")
exp_g, exp_k = int(total_row["元額_億円"]), int(total_row["残す額_億円"])

rev_rows = load_csv(ROOT / "output/revenue_reform_r8.csv")
cats = defaultdict(lambda: [0.0, 0.0])
for r in rev_rows:
    cats[r["区分"]][0] += float(r["現行(億円)"])
    cats[r["区分"]][1] += float(r["改革後(億円)"])
rev_g = sum(v[0] for v in cats.values())
rev_k = sum(v[1] for v in cats.values())

print("=" * 65)
print("  フリードマン予算構想 令和8年度 統合サマリー")
print("=" * 65)

print("\n【歳出（一般会計、科目別）】")
print(f"  現行:   {exp_g:>12,} 億円  (GDP比 {exp_g/GDP*100:.1f}%)")
print(f"  改革後: {exp_k:>12,} 億円  (GDP比 {exp_k/GDP*100:.1f}%)")
print(f"  削減:   {exp_g-exp_k:>12,} 億円  ({(exp_g-exp_k)/exp_g*100:.1f}%削減)")

print("\n【歳入（国の公課、公課ごとの改革の試算）】")
for c, (g, k) in cats.items():
    print(f"  {c:<18} {g:>12,.0f} → {k:>12,.0f}")
print(f"  {'合計':<18} {rev_g:>12,.0f} → {rev_k:>12,.0f}")
print(f"  GDP比: {rev_g/GDP*100:.1f}% → {rev_k/GDP*100:.1f}%")

print("\n【主な減少（歳入、上位10）】")
items = sorted(rev_rows, key=lambda r: float(r["現行(億円)"]) - float(r["改革後(億円)"]), reverse=True)
for r in items[:10]:
    g, k = float(r["現行(億円)"]), float(r["改革後(億円)"])
    print(f"  {r['項目'][:28]:<30} {g:>10,.0f} → {k:>10,.0f} (▲{g-k:,.0f})")

print("\n※ 地方税と社会保障基金を含む一般政府の指標は、policy/decisions.md の「負担の大きさを測る指標」による別の試算で扱う")
