"""年金の移行の債務を、地価税・消費税・国債のどれで賄うかによって、世代ごとの負担がどう分かれるかを試算する。

計算の筋道は、年金の連載の報告書（公的年金改革シナリオ_財政検証.md の55節）の試算と同じである。
その試算では入力に概算の値を置いていたので、ここでは公式統計の値に置き換えた。

前提
- 移行の債務は 792兆円とする（給付水準 55%、緩和期間 10年の場合の国庫の負担。報酬比例 679兆円と基礎 113兆円の計）。
- 世代は、2027年の年齢で分ける。
- 地価税は、宅地の所有者が負担する。世帯主の年齢別の宅地の総額（2019年の全国家計構造調査）の割合で配分する。
  公式統計の土地の保有は世帯単位でしか集計されていないので、所有者を世帯主とみなしている。
- 消費税は、消費の費用を払う人が負担するとする。完全に扶養されている人の消費は、扶養する人の収入や資産から払われるからである。
  国民移転勘定（2004年、日本）の年齢別の私的消費から、世帯の中と世帯の間の私的な移転の純受取を引き、
  払っている人の年齢に付け替えた1人あたりの額を、2027年の年齢別人口に掛けて配分する。
  消費は、消費税がかからない医療と教育を除いたものを使う（持ち家の帰属家賃は除けていない）。
- 地価税と消費税は、まず、課税する期間に世代が年を取ることを扱わない形（報告書の試算と同じ置き方）で計算する。
  消費税は、地価税のシナリオ（analysis/pension_land_tax_scenarios.py）と同じ条件で比べるため、
  2028〜2090年に毎年同じ額を集め、各年の年齢別人口に1人当たりの消費を掛けた額で配る形も計算する（出生中位と出生低位）。
- 国債は、2050〜2090年に毎年同じ額を償還し、その財源をその年の 20〜64歳の人が人数に応じて負担するとする。
  人数は将来推計人口（令和5年推計）による。出生中位と出生低位（どちらも死亡中位）の2つの仮定で計算する。2027年にまだ生まれていない人の分は、将来の世代の負担とする。

入力
- data/pension_burden/estat_kakei_2019_by_age.csv（全国家計構造調査 2019年、表4-4・表6-12）
- data/pension_burden/nta_japan_2004.csv（国民移転勘定 2004年、日本）
- data/pension_burden/ipss_2023_medium_pop_2027_2090.csv（将来推計人口 令和5年推計、出生中位）
- data/pension_burden/ipss_2023_low_pop_2027_2090.csv（同、出生低位）

出力
- output/pension_transition_burden.csv
"""
import csv
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA = os.path.join(ROOT, 'data', 'pension_burden')
OUT = os.path.join(ROOT, 'output', 'pension_transition_burden.csv')

DEBT = 792.0  # 兆円
BASE_YEAR = 2027
REPAY_YEARS = range(2050, 2091)
LEVY_YEARS = range(2028, 2091)
WORK_AGES = range(20, 65)

# 世代（2027年の年齢）。世帯主の年齢階級との対応も示す。
COHORTS = [
    ('20歳未満', 0, 19, []),
    ('若年（20〜34歳）', 20, 34, ['under30', '30-34']),
    ('中堅（35〜49歳）', 35, 49, ['35-39', '40-44', '45-49']),
    ('壮年（50〜64歳）', 50, 64, ['50-54', '55-59', '60-64']),
    ('前期高齢（65〜74歳）', 65, 74, ['65-69', '70-74']),
    ('後期高齢（75歳以上）', 75, 200, ['75-79', '80-84', '85over']),
]
FUTURE = '将来の世代（2027年に未出生）'


def read_csv(path):
    with open(path, encoding='utf-8') as f:
        return list(csv.DictReader(line for line in f if not line.startswith('#')))


def shares_from_households(rows, value):
    by_class = {r['age_class']: int(r['households']) * value(r) for r in rows}
    totals = [sum(by_class[c] for c in classes) for _, _, _, classes in COHORTS]
    s = sum(totals)
    return [t / s for t in totals]


def consumption_shares(nta_rows, pop_rows):
    """払っている人の年齢に付け替えた消費で、2027年の世代に配分する。"""
    per_capita = {}
    for r in nta_rows:
        funded = (float(r['private_consumption_other'])
                  - float(r['intrahousehold_consumption_other_net'])
                  - float(r['interhousehold_net']))
        per_capita[int(r['age'])] = funded / float(r['population'])
    top = max(per_capita)
    totals = [0.0] * len(COHORTS)
    for r in pop_rows:
        if int(r['year']) != BASE_YEAR:
            continue
        a = int(r['age'])
        v = float(r['pop_thousand']) * per_capita[min(a, top)]
        for i, (_, lo, hi, _) in enumerate(COHORTS):
            if lo <= a <= hi:
                totals[i] += v
                break
    s = sum(totals)
    return [t / s for t in totals]


def consumption_yearly_shares(nta_rows, pop_rows):
    """1人当たりの消費（払っている人の年齢に付け替えたもの）を年齢ごとに固定し、各年の税を各年の人口で配る。"""
    per_capita = {}
    for r in nta_rows:
        funded = (float(r['private_consumption_other'])
                  - float(r['intrahousehold_consumption_other_net'])
                  - float(r['interhousehold_net']))
        per_capita[int(r['age'])] = funded / float(r['population'])
    top = max(per_capita)
    pop = {}
    for r in pop_rows:
        pop.setdefault(int(r['year']), {})[int(r['age'])] = float(r['pop_thousand'])
    acc = [0.0] * len(COHORTS)
    future = 0.0
    for y in LEVY_YEARS:
        paid = {a: p * per_capita[min(a, top)] for a, p in pop[y].items()}
        s = sum(paid.values())
        for a, v in paid.items():
            w = v / s / len(LEVY_YEARS)
            age_2027 = a - (y - BASE_YEAR)
            if age_2027 < 0:
                future += w
                continue
            for i, (_, lo, hi, _) in enumerate(COHORTS):
                if lo <= age_2027 <= hi:
                    acc[i] += w
                    break
    return acc, future


def bond_shares(pop_rows):
    pop = {(int(r['year']), int(r['age'])): float(r['pop_thousand']) for r in pop_rows}
    acc = [0.0] * len(COHORTS)
    future = 0.0
    for y in REPAY_YEARS:
        workers = sum(pop[(y, a)] for a in WORK_AGES)
        for a in WORK_AGES:
            w = pop[(y, a)] / workers / len(REPAY_YEARS)
            age_2027 = a - (y - BASE_YEAR)
            if age_2027 < 0:
                future += w
                continue
            for i, (_, lo, hi, _) in enumerate(COHORTS):
                if lo <= age_2027 <= hi:
                    acc[i] += w
                    break
    return acc, future


def main():
    kakei = read_csv(os.path.join(DATA, 'estat_kakei_2019_by_age.csv'))

    land = shares_from_households(
        kakei, lambda r: int(r['land_residence_thousand_yen']) + int(r['land_other_thousand_yen']))
    cons = consumption_shares(read_csv(os.path.join(DATA, 'nta_japan_2004.csv')),
                              read_csv(os.path.join(DATA, 'ipss_2023_medium_pop_2027_2090.csv')))
    names = [c[0] for c in COHORTS] + [FUTURE]
    table = {'地価税': land + [0.0], '消費税': cons + [0.0]}
    nta = read_csv(os.path.join(DATA, 'nta_japan_2004.csv'))
    for key, fname in (('消費税・各年（出生中位）', 'ipss_2023_medium_pop_2027_2090.csv'),
                       ('消費税・各年（出生低位）', 'ipss_2023_low_pop_2027_2090.csv')):
        c, cf = consumption_yearly_shares(nta, read_csv(os.path.join(DATA, fname)))
        table[key] = c + [cf]
    for key, fname in (('国債（出生中位）', 'ipss_2023_medium_pop_2027_2090.csv'),
                       ('国債（出生低位）', 'ipss_2023_low_pop_2027_2090.csv')):
        bond, bond_future = bond_shares(read_csv(os.path.join(DATA, fname)))
        table[key] = bond + [bond_future]
    keys = list(table)

    with open(OUT, 'w', encoding='utf-8-sig', newline='') as f:
        w = csv.writer(f)
        w.writerow(['世代'] + [f'{k}{u}' for k in keys for u in ('(兆円)', '(%)')])
        for i, n in enumerate(names):
            row = [n]
            for k in keys:
                row += [round(DEBT * table[k][i], 1), round(100 * table[k][i], 1)]
            w.writerow(row)

    print(f'移行の債務 {DEBT:.0f}兆円の世代別の負担（%）')
    print('世代 | ' + ' | '.join(keys))
    for i, n in enumerate(names):
        print(n + ' | ' + ' | '.join(f'{100 * table[k][i]:.1f}' for k in keys))
    older = slice(3, 6)
    younger = [0, 1, 6]
    print('\n2027年に50歳以上の世代の負担')
    for k in table:
        print(f'  {k}: {100 * sum(table[k][older]):.1f}%')
    print('2027年に35歳未満の世代と将来の世代の負担')
    for k in table:
        print(f'  {k}: {100 * sum(table[k][i] for i in younger):.1f}%')


if __name__ == '__main__':
    main()
