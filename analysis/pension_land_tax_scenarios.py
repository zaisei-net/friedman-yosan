"""年金の移行の債務を地価税で賄う場合の世代別の負担を、複数のシナリオで試算する。

analysis/pension_transition_burden.py の地価税の配分は、土地の持ち主を世帯主とみなし、
課税する期間に世代が年を取ることを扱わない、1つの置き方だけを示している。
ここでは、決め手のない点を次の5つの軸に分け、組み合わせごとに計算する。

A 固定資産税との関係
  A1 固定資産税はそのままで、地価税を上乗せする。
  A2 固定資産税の土地の分を減らし、残りを地価税で上乗せする。
     差し引きで増える税は、A1 と同じく土地だけにかかるので、世代別の割合は A1 と同じになる。
  A3 固定資産税を、土地と家屋の両方で減らす。
     家屋の分を減らした額だけ、土地にかける税を増やす。負担は、家屋を持つ人から土地を持つ人に移る。
     家屋の分の減税の大きさは、家屋の固定資産税（令和8年度 44,750億円）を全額なくす場合とした。
B 地価に織り込まれるかどうか
  B1 差し引きで増えた税は、すべて地価に織り込まれる。負担は、導入した時点（2027年）の土地の持ち主にかかる。
  B2 まったく織り込まれない。負担は、課税する各年の土地の持ち主にかかる。
  B3 その中間とし、半分が織り込まれるとした。
C 世帯の中のだれの負担とするか
  C1 世帯主
  C2 同居する高齢の世帯員。世帯主が65歳未満の世帯では、1世帯当たりの65歳以上の人数（1を上限）の割合で、
     土地を、世帯主より親子の年齢差だけ年上の人に割り当てる。
  C3 世帯員の全員で、人数で等しく分ける。18歳未満の世帯員は20歳未満の世代とする。
     世帯主が65歳未満の世帯では、65歳以上の世帯員は世帯主より親子の年齢差だけ年上、ほかの世帯員は世帯主と同じ年齢とする。
     世帯主が65歳以上の世帯では、65歳以上の世帯員は世帯主と同じ年齢、ほかの世帯員は世帯主より親子の年齢差だけ年下とする。
D 相続による受け渡し（地価に織り込まれる部分だけに関わる）
  D1 地価の下落の分は、持ち主の世代が負う。
  D2 地価の下落の分は、すべて相続する世代（持ち主より親子の年齢差だけ年下）が負う。
E 将来推計人口（B2・B3 の、課税する各年の持ち主の人数に使う）
  E1 出生中位
  E2 出生低位

共通の置き方
- 土地と家屋の保有は、2019年全国家計構造調査の世帯主の年齢階級別の値を使い、2027年の年齢とみなす。
- 年齢階級の中では、各年齢に等しく分ける（世帯主30歳未満は20〜29歳、85歳以上は85〜99歳とした）。
- 親子の年齢差は 30歳とした。
- B2 では、1人当たりの保有を年齢ごとに固定し（2027年の人口で割った値）、各年の年齢別人口に掛けた額で、その年の税を配る。
  税は、2028〜2090年に毎年同じ額を集めるとした。
- 家屋の分の減税（A3）にも、土地と同じ B・C・D の置き方を当てはめる。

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

GAP = 30                      # 親子の年齢差
LEVY_YEARS = range(2028, 2091)
HOUSE_TAX = 4.4750            # 兆円。家屋の固定資産税（令和8年度 地方税収入見込額）
CAP_B3 = 0.5                  # B3 で地価に織り込まれる割合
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


def holdings_by_age(rows, value, rule):
    """資産の保有を、2027年の年齢ごとの額にする。rule は C1・C2・C3。"""
    acc = {}
    for r in rows:
        lo, hi = CLASS_AGES[r['age_class']]
        total = int(r['households']) * value(r)
        n, kids, old = float(r['members']), float(r['members_under18']), float(r['members_65over'])
        if rule == 'C1':
            spread(acc, lo, hi, total)
        elif rule == 'C2':
            moved = min(old, 1.0) if lo < 65 else 0.0
            spread(acc, lo, hi, total * (1 - moved))
            spread(acc, lo, hi, total * moved, GAP)
        elif rule == 'C3':
            others = max(n - kids - old, 0.0)
            spread(acc, 0, 17, total * kids / n)
            if lo < 65:
                spread(acc, lo, hi, total * old / n, GAP)
                spread(acc, lo, hi, total * others / n)
            else:
                spread(acc, lo, hi, total * old / n)
                spread(acc, lo, hi, total * others / n, -GAP)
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


def capitalized(by_age, inherit):
    if not inherit:
        return to_cohorts(by_age)
    return to_cohorts({a - GAP: v for a, v in by_age.items()})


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
    pops = {'E1': read_csv(os.path.join(DATA, 'ipss_2023_medium_pop_2027_2090.csv')),
            'E2': read_csv(os.path.join(DATA, 'ipss_2023_low_pop_2027_2090.csv'))}
    land_v = lambda r: int(r['land_residence_thousand_yen']) + int(r['land_other_thousand_yen'])
    house_v = lambda r: int(r['house_residence_thousand_yen']) + int(r['house_other_thousand_yen'])

    # A3：家屋の分の減税の大きさを、差し引きで増える税に対する比で表す
    net_per_year = DEBT / len(LEVY_YEARS)
    ratio = {'A1・A2': 0.0, 'A3': HOUSE_TAX / net_per_year}

    results = []
    for a_key, r in ratio.items():
        for c in ('C1', 'C2', 'C3'):
            land = holdings_by_age(kakei, land_v, c)
            house = holdings_by_age(kakei, house_v, c)
            for b in ('B1', 'B2', 'B3'):
                for d in (('D1', 'D2') if b != 'B2' else ('-',)):
                    for e in (('E1', 'E2') if b != 'B1' else ('-',)):
                        def shares(h):
                            cap = capitalized(h, d == 'D2') if b != 'B2' else None
                            yr = yearly(h, pops[e]) if b != 'B1' else None
                            if b == 'B1':
                                return cap
                            if b == 'B2':
                                return yr
                            return [CAP_B3 * x + (1 - CAP_B3) * y for x, y in zip(cap, yr)]
                        sl, sh = shares(land), shares(house)
                        net = [(1 + r) * x - r * y for x, y in zip(sl, sh)]
                        results.append((a_key, b, c, d, e, net))

    names = [x[0] for x in COHORTS] + [FUTURE]
    with open(OUT, 'w', encoding='utf-8-sig', newline='') as f:
        w = csv.writer(f)
        w.writerow(['固定資産税との関係', '地価への織り込み', '世帯の中の負担', '相続', '将来推計人口']
                   + [f'{n}(%)' for n in names] + ['50歳以上(%)', '35歳未満と将来の世代(%)'])
        for a_key, b, c, d, e, net in results:
            w.writerow([a_key, b, c, d, e] + [round(100 * x, 1) for x in net]
                       + [round(100 * sum(net[3:6]), 1), round(100 * (net[0] + net[1] + net[6]), 1)])

    print(f'A3 の家屋の分の減税は、差し引きで増える税（年 {net_per_year:.2f}兆円）の {ratio["A3"]:.2f} 倍')
    print('A | B | C | D | E | 50歳以上 | 35歳未満と将来の世代')
    for a_key, b, c, d, e, net in results:
        print(f'{a_key} | {b} | {c} | {d} | {e} | {100 * sum(net[3:6]):.1f} | {100 * (net[0] + net[1] + net[6]):.1f}')


if __name__ == '__main__':
    main()
