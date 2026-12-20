"""年金の移行の債務を地価税で賄う場合の世代別の負担を、複数のシナリオで試算する。

analysis/pension_transition_burden.py の地価税の配分は、土地の持ち主を世帯主とみなし、
課税する期間に世代が年を取ることを扱わない、1つの置き方だけを示している。
ここでは、決め手のない点を次の軸に分け、組み合わせごとに計算する。

地価税の課税対象
  主なシナリオは、国公有地以外の土地すべてに一律に課税する形とする（地価税を採る理由は、死荷重がないことにあるため）。
  国と地方公共団体と公的企業が持つ土地は除く。比較のため、家計が持つ土地だけに課税する形も計算する。
  民間の部門別の土地の額は、国民経済計算（2023年末）による。
  法人が持つ土地の税は、株主が負うとし、家計の株式の保有（世帯主の年齢別）で配る。海外の株主の分は分けていない。
  対家計民間非営利団体が持つ土地にも課税するが、だれが負うかは置かず、配分からは除く。
固定資産税との関係
  A1 固定資産税はそのままで、地価税を上乗せする。
  A2 固定資産税の土地の分（令和8年度 38,902億円）を廃止し、その分も地価税で賄う。
  A3 固定資産税の土地と建物の分（建物は家屋の分、令和8年度 44,750億円）を廃止し、その分も地価税で賄う。
  廃止する固定資産税の課税標準は、住宅の敷地には住宅用地の特例（小規模住宅用地 1/6、一般住宅用地 1/3）がかかり、
  ほかの土地と建物は評価額どおりとした。家計の現住居の宅地を住宅の敷地とみなし、特例の割合は 1/6 と 1/3 の両方で計算する。
  建物は、家計の住宅と、民間の法人の住宅・住宅以外の建物とした（国民経済計算の固定資本ストック）。法人の分は株主が負うとする。
地価の粘着性 ε（0〜1）
  ε は、地価が税に応じて動きにくい度合いである。差し引きで増えた税のうち、割合 1−ε は地価に織り込まれ、
  導入した時点（2027年）の持ち主が負う。残りの割合 ε は、課税する各年の持ち主が負う。
  ε=0 は地価がすぐ動く場合、ε=1 は地価がまったく動かない場合である。ε は 0、0.25、0.5、0.75、1 で計算する。
将来推計人口（ε が 0 より大きいとき、課税する各年の持ち主の人数に使う）
  出生中位と出生低位

共通の置き方
- 負担するのは持ち主である。公式統計の資産の保有は世帯単位でしか集計されていないので、持ち主を世帯主とみなす。
- 保有の年齢別の形は、2019年全国家計構造調査の世帯主の年齢階級別の値を使い、2027年の年齢とみなす。
- 年齢階級の中では、各年齢に等しく分ける（世帯主30歳未満は20〜29歳、85歳以上は85〜99歳とした）。
- 各年の持ち主に配る部分では、1人当たりの保有を年齢ごとに固定し（2027年の人口で割った値）、各年の年齢別人口に掛けた額で、その年の税を配る。
  税は、2028〜2090年に毎年同じ額を集めるとした。
- 地価に織り込まれた分は、持ち主の資産が下がることで、持ち主が負う。相続する世代の遺産が減るのは同じ下落なので、別に数えない。
- 固定資産税を廃止する分にも、同じ置き方を当てはめる。

入力
- data/pension_burden/estat_kakei_2019_by_age.csv
- data/pension_burden/esri_sna_2023_land_buildings.csv
- data/pension_burden/ipss_2023_medium_pop_2027_2090.csv、ipss_2023_low_pop_2027_2090.csv

出力
- output/pension_land_tax_scenarios.csv
"""
import csv
import os

from pension_transition_burden import COHORTS, FUTURE, DEBT, BASE_YEAR, DATA, ROOT, read_csv

OUT = os.path.join(ROOT, 'output', 'pension_land_tax_scenarios.csv')

LEVY_YEARS = range(2028, 2091)
LAND_TAX = 3.8902             # 兆円。固定資産税の土地の分（令和8年度 地方税収入見込額）
BUILDING_TAX = 4.4750         # 兆円。固定資産税の家屋の分（同）
K_SPECIAL = ('1/6', '1/3')    # 住宅用地の課税標準の割合（小規模住宅用地 1/6、一般住宅用地 1/3）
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
    sna = read_csv(os.path.join(DATA, 'esri_sna_2023_land_buildings.csv'))
    pops = {'出生中位': read_csv(os.path.join(DATA, 'ipss_2023_medium_pop_2027_2090.csv')),
            '出生低位': read_csv(os.path.join(DATA, 'ipss_2023_low_pop_2027_2090.csv'))}

    # 年齢別の保有（持ち主を世帯主とみなす）
    h = {
        '宅地（現住居）': holdings_by_age(kakei, lambda r: int(r['land_residence_thousand_yen'])),
        '宅地（現住居以外）': holdings_by_age(kakei, lambda r: int(r['land_other_thousand_yen'])),
        '住宅': holdings_by_age(kakei, lambda r: int(r['house_residence_thousand_yen']) + int(r['house_other_thousand_yen'])),
        '株式': holdings_by_age(kakei, lambda r: int(r['stocks_thousand_yen'])),
    }
    res_ratio = sum(h['宅地（現住居）'].values()) / (sum(h['宅地（現住居）'].values()) + sum(h['宅地（現住居以外）'].values()))

    # 民間の部門の土地と建物（兆円）
    def total(col, sectors):
        return sum(float(r[col]) for r in sna if r['sector'] in sectors) / 1000
    HH, CORP = ['家計（個人企業を含む）'], ['民間非金融法人企業', '民間金融機関']
    land_hh, land_corp = total('land', HH), total('land', CORP)
    bldg_hh = total('dwellings', HH) + total('other_buildings', HH)
    bldg_corp = total('dwellings', CORP) + total('other_buildings', CORP)

    net = DEBT / len(LEVY_YEARS)  # 差し引きで毎年増える税（兆円）
    bases = {
        '国公有地以外の土地すべて': True,
        '家計の土地だけ': False,
    }
    relations = {
        '上乗せ（A1）': (0.0, 0.0),
        '土地の分を廃止（A2）': (LAND_TAX, 0.0),
        '土地と建物の分を廃止（A3）': (LAND_TAX, BUILDING_TAX),
    }

    results = []
    for base_key, with_corp in bases.items():
        for rel_key, (cut_land, cut_bldg) in relations.items():
            for k in (K_SPECIAL if cut_land else ('-',)):
                for eps in EPSILONS:
                    for e in (('出生中位', '出生低位') if eps > 0 else ('-',)):
                        memo = {}

                        def sh(name):
                            if name not in memo:
                                cap = to_cohorts(h[name]) if eps < 1 else [0.0] * (len(COHORTS) + 1)
                                yr = yearly(h[name], pops[e]) if eps > 0 else [0.0] * (len(COHORTS) + 1)
                                memo[name] = [(1 - eps) * x + eps * y for x, y in zip(cap, yr)]
                            return memo[name]

                        def mix(parts):
                            w = sum(v for _, v in parts)
                            return [sum(v * sh(n)[i] for n, v in parts) / w for i in range(len(COHORTS) + 1)]

                        hh_land = [('宅地（現住居）', land_hh * res_ratio), ('宅地（現住居以外）', land_hh * (1 - res_ratio))]
                        lvt = mix(hh_land + ([('株式', land_corp)] if with_corp else []))
                        vec = [(net + cut_land + cut_bldg) * x for x in lvt]
                        if cut_land:
                            kk = {'1/6': 1 / 6, '1/3': 1 / 3}[k]
                            pt_land = mix([('宅地（現住居）', land_hh * res_ratio * kk),
                                           ('宅地（現住居以外）', land_hh * (1 - res_ratio)), ('株式', land_corp)])
                            vec = [v - cut_land * x for v, x in zip(vec, pt_land)]
                        if cut_bldg:
                            pt_bldg = mix([('住宅', bldg_hh), ('株式', bldg_corp)])
                            vec = [v - cut_bldg * x for v, x in zip(vec, pt_bldg)]
                        results.append((base_key, rel_key, k, f'{eps:g}', e, [v / net for v in vec]))

    names = [x[0] for x in COHORTS] + [FUTURE]
    with open(OUT, 'w', encoding='utf-8-sig', newline='') as f:
        w = csv.writer(f)
        w.writerow(['地価税の課税対象', '固定資産税との関係', '住宅用地の課税標準の割合', '地価の粘着性ε', '将来推計人口']
                   + [f'{n}(%)' for n in names] + ['50歳以上(%)', '35歳未満と将来の世代(%)'])
        for row in results:
            v = row[-1]
            w.writerow(list(row[:-1]) + [round(100 * x, 1) for x in v]
                       + [round(100 * sum(v[3:6]), 1), round(100 * (v[0] + v[1] + v[6]), 1)])

    print(f'差し引きで毎年増える税 {net:.2f}兆円。民間の土地：家計 {land_hh:.0f}兆円、法人 {land_corp:.0f}兆円。'
          f'民間の建物：家計 {bldg_hh:.0f}兆円、法人 {bldg_corp:.0f}兆円')
    print('課税対象 | 固定資産税 | 住宅用地 | ε | 人口 | 50歳以上 | 35歳未満と将来の世代')
    for row in results:
        v = row[-1]
        print(' | '.join(row[:-1]) + f' | {100 * sum(v[3:6]):.1f} | {100 * (v[0] + v[1] + v[6]):.1f}')


if __name__ == '__main__':
    main()
