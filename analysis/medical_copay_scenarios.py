"""医療の自己負担を 50% に引き上げる時期のシナリオごとに、国の医療保険の給付の費用がどう動くかを試算する。

決定済み方針（policy/decisions.md「社会保障」）は、医療の自己負担を、後期高齢者を含めすべての世代で 50% とし、
その時期を、ただちに引き上げる形と、段階を踏んで引き上げる形の、複数のシナリオで示すとしている。
歳出の試算（analysis/friedman_items.py）は、HSA への移行を終えた後の形として、医療保険給付諸費を 0 にしている。
ここでは、HSA への移行を終えるまでの間に、自己負担の引き上げで国の費用がどう下がるかを示す。

前提
- 起点の自己負担の割合は、令和5年度の国民医療費の財源別の「患者負担」の割合 11.8% とする。
- 国の医療保険給付諸費（令和8年度予算 108,248億円）は、医療費のうち保険などが給付する割合（1−自己負担の割合）に比例するとする。
- 医療費の総額と、受診の量は、自己負担の引き上げで変わらないとする。高額療養費の上限は扱わない。
- 引き上げは 2027年度に始める。
- シナリオ
  - ただちに：2027年度から 50%
  - 段階（5年）：2027〜2031年度に、毎年同じ幅で引き上げ、2031年度に 50%
  - 段階（10年）：2027〜2036年度に、毎年同じ幅で引き上げ、2036年度に 50%

出典
- 厚生労働省「令和５（2023）年度 国民医療費の概況」（財源別国民医療費、患者負担 5兆6,865億円、構成割合 11.8%）
- 令和8年度一般会計予算 厚生労働省 医療保険給付諸費（output/friedman_items_r8.csv）

出力
- output/medical_copay_scenarios.csv
"""
import csv
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, 'output', 'medical_copay_scenarios.csv')

BASE_SPENDING = 108248   # 億円。医療保険給付諸費（令和8年度予算）
C0 = 0.118               # 起点の自己負担の割合
TARGET = 0.5
YEARS = range(2027, 2037)
SCENARIOS = {'ただちに': 1, '段階（5年）': 5, '段階（10年）': 10}


def copay(year, steps):
    k = min(year - 2026, steps)
    return C0 + (TARGET - C0) * k / steps


def main():
    rows = []
    for name, steps in SCENARIOS.items():
        total = 0
        for y in YEARS:
            c = copay(y, steps)
            spend = BASE_SPENDING * (1 - c) / (1 - C0)
            total += spend
            rows.append((name, y, round(100 * c, 1), round(spend), round(BASE_SPENDING - spend)))
        rows.append((name, '2027〜2036年度の計', '', round(total), round(BASE_SPENDING * len(YEARS) - total)))

    with open(OUT, 'w', encoding='utf-8-sig', newline='') as f:
        w = csv.writer(f)
        w.writerow(['シナリオ', '年度', '自己負担の割合(%)', '国の医療保険給付諸費(億円)', '令和8年度予算からの減少(億円)'])
        w.writerows(rows)

    for r in rows:
        print(' | '.join(str(x) for x in r))


if __name__ == '__main__':
    main()
