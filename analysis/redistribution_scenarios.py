"""国から地方への再分配の形ごとに、国の歳出がどれだけ要るかを試算する。

決定済み方針（policy/decisions.md「国の財政の構造」）は、地方交付税・地方譲与税・地方消費税の清算を廃止し、
再分配を設ける場合は、配分の基準を人口と課税力の2つ以内とするとしている。
歳出の試算は、次の3つの形のシナリオで示す。

- 再分配を設けない形：国の歳出は 0（今の歳出の試算 analysis/friedman_items.py の形）。
- 人口と課税力を基準にする形：1人当たりの課税力が全国平均に届かない都道府県に、差額の割合 θ を、人口に応じて配る。
  課税力が全国平均を超える都道府県からは取らない。θ は 1（全国平均まで埋める）と 0.5 で計算する。
- 人口だけを基準にする形：1人当たり同じ額を、すべての都道府県に配る。
  配る総額は、人口と課税力を基準にする形と同じ総額とし、どの都道府県にどれだけ届くかを比べる。

前提
- 課税力は、都道府県の区域の地方税（都道府県税と市町村税の計、令和5年度決算）の1人当たりの額とする。
  2つの測り方で計算する。
  - 地方税計（今の地方消費税の清算後の額を含む）
  - 個人住民税・地方法人二税・固定資産税の3税（地方消費税を廃止した後の地方税の中心となる税）
- 1人当たりの額は、総務省の指数（全国を100）に、税目の総額を掛けて求める。人口の重みで平均が総額と合うように、指数を補正する。
- 都道府県の区域で計算する。区域の中の市町村の間の差は扱わない。

入力
- data/pref_tax_capacity_r5.csv（総務省「人口一人当たりの税収額の指数（令和５年度決算額）」、人口推計 2023年10月1日）
- output/friedman_items_r8.csv（一般会計の歳出の試算）

出力
- output/redistribution_scenarios.csv
"""
import csv
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA = os.path.join(ROOT, 'data', 'pref_tax_capacity_r5.csv')
ITEMS = os.path.join(ROOT, 'output', 'friedman_items_r8.csv')
OUT = os.path.join(ROOT, 'output', 'redistribution_scenarios.csv')

TOTALS = {'idx_total': 43.5, 'idx_individual_resident': 13.4, 'idx_corporate_two': 7.0, 'idx_fixed_asset': 9.9}  # 兆円
MEASURES = {
    '地方税計': ['idx_total'],
    '3税（個人住民税・地方法人二税・固定資産税）': ['idx_individual_resident', 'idx_corporate_two', 'idx_fixed_asset'],
}
THETAS = (1.0, 0.5)


def read_csv(path):
    with open(path, encoding='utf-8-sig') as f:
        return list(csv.DictReader(line for line in f if not line.startswith('#')))


def main():
    rows = read_csv(DATA)
    pop = {r['prefecture']: float(r['pop_thousand']) * 1000 for r in rows}
    n = sum(pop.values())
    items = read_csv(ITEMS)
    kept = sum(float(r['残す額_億円']) for r in items if r['所管'] == '【合計】') / 1e4  # 兆円

    out = []
    for m_name, cols in MEASURES.items():
        tot = sum(TOTALS[c] for c in cols) * 1e12  # 円
        # 1人当たりの課税力（円）：指数を人口の重みで補正
        pc = {r['prefecture']: 0.0 for r in rows}
        for c in cols:
            weighted = sum(float(r[c]) * pop[r['prefecture']] for r in rows)
            for r in rows:
                pc[r['prefecture']] += float(r[c]) * TOTALS[c] * 1e12 / weighted
        avg = tot / n
        for theta in THETAS:
            grant = {p: theta * max(0.0, avg - pc[p]) * pop[p] for p in pop}
            pool = sum(grant.values())
            receivers = sum(1 for g in grant.values() if g > 0)
            per_head = pool / n
            # 配った後の1人当たり財源の最小・最大（全国平均 = 1）
            after_cap = {p: (pc[p] + grant[p] / pop[p]) / avg for p in pop}
            after_pop = {p: (pc[p] + per_head) / avg for p in pop}
            out.append((m_name, theta, pool / 1e12, receivers,
                        min(pc.values()) / avg, max(pc.values()) / avg,
                        min(after_cap.values()), max(after_cap.values()),
                        min(after_pop.values()), max(after_pop.values()),
                        per_head))

    with open(OUT, 'w', encoding='utf-8-sig', newline='') as f:
        w = csv.writer(f)
        w.writerow(['課税力の測り方', '差額を埋める割合θ', '配る総額(兆円)', '一般会計の試算の計(兆円)', '受け取る都道府県の数',
                    '配る前の1人当たり財源 最小/平均', '配る前 最大/平均',
                    '人口と課税力で配った後 最小/平均', '同 最大/平均',
                    '人口だけで同じ総額を配った後 最小/平均', '同 最大/平均', '人口だけの形の1人当たり(円)'])
        w.writerow(['（再分配を設けない形）', '', 0, round(kept, 2), 0, '', '', '', '', '', '', 0])
        for r in out:
            w.writerow([r[0], r[1], round(r[2], 2), round(kept + r[2], 2), r[3]]
                       + [round(x, 2) for x in r[4:10]] + [round(r[10])])

    print(f'一般会計の試算の計（再分配を設けない形）：{kept:.2f}兆円')
    for r in out:
        print(f'{r[0]} θ={r[1]}: 総額 {r[2]:.2f}兆円（計 {kept + r[2]:.2f}兆円）、受け取る {r[3]}都道府県、'
              f'配る前 {r[4]:.2f}〜{r[5]:.2f}、人口と課税力 {r[6]:.2f}〜{r[7]:.2f}、人口だけ {r[8]:.2f}〜{r[9]:.2f}（1人 {r[10]:,.0f}円）')


if __name__ == '__main__':
    main()
