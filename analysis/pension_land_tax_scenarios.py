"""年金の移行の債務を地価税で賄う場合の世代別の負担を、複数のシナリオで試算する。

analysis/pension_transition_burden.py の地価税の配分は、土地の持ち主を世帯主とみなし、
課税する期間に世代が年を取ることを扱わない、1つの置き方だけを示している。
ここでは、決め手のない点を次の4つの軸に分け、組み合わせごとに計算する。

A 固定資産税との関係
  A1 固定資産税はそのままで、地価税を上乗せする。
  A2 固定資産税の土地の分を減らし、残りを地価税で上乗せする。
     差し引きで増える税は、A1 と同じく土地だけにかかるので、世代別の割合は A1 と同じになる。
  A3 固定資産税を、土地と家屋の両方で減らす。
     家屋の分を減らした額だけ、土地にかける税を増やす。負担は、家屋を持つ人から土地を持つ人に移る。
     家屋の分の減税の大きさは、家屋の固定資産税（令和8年度 44,750億円）を全額なくす場合とした。
B 地価の粘着性 ε（0〜1）
  ε は、地価が税に応じて動きにくい度合いである。差し引きで増えた税のうち、割合 1−ε は地価に織り込まれ、
  導入した時点（2027年）の土地の持ち主が負う。残りの割合 ε は、課税する各年の土地の持ち主が負う。
  ε=0 は地価がすぐ動く場合、ε=1 は地価がまったく動かない場合である。ε は 0、0.25、0.5、0.75、1 で計算する。
C 土地の持ち主
  負担するのは土地の持ち主である。公式統計の土地の保有は世帯単位でしか集計されていないので、持ち主を世帯主とみなす。
D 将来推計人口（ε が 0 より大きいとき、課税する各年の持ち主の人数に使う）
  D1 出生中位
  D2 出生低位

共通の置き方
- 土地と家屋の保有は、2019年全国家計構造調査の世帯主の年齢階級別の値を使い、2027年の年齢とみなす。
- 年齢階級の中では、各年齢に等しく分ける（世帯主30歳未満は20〜29歳、85歳以上は85〜99歳とした）。
- 各年の持ち主に配る部分では、1人当たりの保有を年齢ごとに固定し（2027年の人口で割った値）、各年の年齢別人口に掛けた額で、その年の税を配る。
  税は、2028〜2090年に毎年同じ額を集めるとした。
- 地価に織り込まれた分は、持ち主の資産が下がることで、持ち主が負う。相続する世代の遺産が減るのは同じ下落なので、別に数えない。
- 家屋の分の減税（A3）にも、土地と同じ置き方を当てはめる。

入力
- data/pension_burden/estat_kakei_2019_by_age.csv
- data/pension_burden/ipss_2023_medium_pop_2027_2090.csv、ipss_2023_low_pop_2027_2090.csv

出力
- output/pension_land_tax_scenarios.csv
"""
import csv
import os

from pension_transition_burden import COHORTS, FUTURE, DEBT, BASE_YEAR, DATA, ROOT, read_csv

OUT = os.path.join(ROOT, 'output', 'pension_land_tax_scenarios.csv')

LEVY_YEARS = range(2028, 2091)
HOUSE_TAX = 4.4750            # 兆円。家屋の固定資産税（令和8年度 地方税収入見込額）
EPSILONS = (0.0, 0.25, 0.5, 0.75, 1.0)  # 地価の粘着性
MAX_AGE = 99

CLASS_AGES = {
    'under30': (20, 29), '30-34': (30, 34), '35-39': (35, 39), '40-44': (40, 44), '45-49': (45, 49),
    '50-54': (50, 54), '55-59': (55, 59), '60-64': (60, 64), '65-69': (65, 69), '70-74': (70, 74),
    '75-79': (75, 79), '80-84': (80, 84), '85over': (85, MAX_AGE),
}


def spread(acc, lo, hi, amount, shift=0):
    """amount を lo〜hi 歳に等しく分け、shift 歳ずらして acc（年齢→額、負の年齢は未出生）に足す。"""
    n = hi - lo + 1
    for a in range(lo, hi + 1):
        b = min(a + shift, MAX_AGE)
        acc[b] = acc.get(b, 0.0) + amount / n


def holdings_by_age(rows, value):
    """資産の保有を、持ち主（世帯主とみなす）の2027年の年齢ごとの額にする。"""
    acc = {}
    for r in rows:
        lo, hi = CLASS_AGES[r['age_class']]
        spread(acc, lo, hi, int(r['households']) * value(r))
    return acc


def to_cohorts(by_age):
    """2027年の年齢ごとの額を、世代ごとの割合（最後は将来の世代）にする。"""
    out = [0.0] * (len(COHORTS) + 1)
    for a, v in by_age.items():
        if a < 0:
            out[-1] += v
            continue
        for i, (_, lo, hi, _) in enumerate(COHORTS):
            if lo <= a <= hi:
                out[i] += v
                break
    s = sum(out)
    return [x / s for x in out]


def capitalized(by_age):
    return to_cohorts(by_age)


def yearly(by_age, pop_rows):
    """1人当たりの保有を年齢ごとに固定し、各年の持ち主に毎年同じ額の税を配る。"""
    pop = {}
    for r in pop_rows:
        pop[(int(r['year']), min(int(r['age']), MAX_AGE))] = (
            pop.get((int(r['year']), min(int(r['age']), MAX_AGE)), 0.0) + float(r['pop_thousand']))
    per_capita = {a: v / pop[(BASE_YEAR, a)] for a, v in by_age.items() if a >= 0}
    acc = {}
    for y in LEVY_YEARS:
        held = {a: per_capita[a] * pop[(y, a)] for a in per_capita}
        s = sum(held.values())
        for a, h in held.items():
            b = a - (y - BASE_YEAR)
            acc[b] = acc.get(b, 0.0) + h / s / len(LEVY_YEARS)
    return to_cohorts(acc)


def main():
    kakei = read_csv(os.path.join(DATA, 'estat_kakei_2019_by_age.csv'))
    pops = {'出生中位': read_csv(os.path.join(DATA, 'ipss_2023_medium_pop_2027_2090.csv')),
            '出生低位': read_csv(os.path.join(DATA, 'ipss_2023_low_pop_2027_2090.csv'))}
    land_v = lambda r: int(r['land_residence_thousand_yen']) + int(r['land_other_thousand_yen'])
    house_v = lambda r: int(r['house_residence_thousand_yen']) + int(r['house_other_thousand_yen'])

    # A3：家屋の分の減税の大きさを、差し引きで増える税に対する比で表す
    net_per_year = DEBT / len(LEVY_YEARS)
    ratio = {'土地だけ（A1・A2）': 0.0, '家屋の分も減らす（A3）': HOUSE_TAX / net_per_year}

    land = holdings_by_age(kakei, land_v)
    house = holdings_by_age(kakei, house_v)
    results = []
    for a_key, r in ratio.items():
        for eps in EPSILONS:
            for e in (('出生中位', '出生低位') if eps > 0 else ('-',)):
                def shares(h):
                    cap = capitalized(h) if eps < 1 else [0.0] * (len(COHORTS) + 1)
                    yr = yearly(h, pops[e]) if eps > 0 else [0.0] * (len(COHORTS) + 1)
                    return [(1 - eps) * x + eps * y for x, y in zip(cap, yr)]
                sl, sh = shares(land), shares(house)
                net = [(1 + r) * x - r * y for x, y in zip(sl, sh)]
                results.append((a_key, f'{eps:g}', e, net))

    names = [x[0] for x in COHORTS] + [FUTURE]
    with open(OUT, 'w', encoding='utf-8-sig', newline='') as f:
        w = csv.writer(f)
        w.writerow(['固定資産税との関係', '地価の粘着性ε', '将来推計人口']
                   + [f'{n}(%)' for n in names] + ['50歳以上(%)', '35歳未満と将来の世代(%)'])
        for a_key, eps, e, net in results:
            w.writerow([a_key, eps, e] + [round(100 * x, 1) for x in net]
                       + [round(100 * sum(net[3:6]), 1), round(100 * (net[0] + net[1] + net[6]), 1)])

    print(f'A3 の家屋の分の減税は、差し引きで増える税（年 {net_per_year:.2f}兆円）の {HOUSE_TAX / net_per_year:.2f} 倍')
    print('A | ε | 将来推計人口 | 50歳以上 | 35歳未満と将来の世代')
    for a_key, eps, e, net in results:
        print(f'{a_key} | {eps} | {e} | {100 * sum(net[3:6]):.1f} | {100 * (net[0] + net[1] + net[6]):.1f}')


if __name__ == '__main__':
    main()
