# -*- coding: utf-8 -*-
"""所得税・住民税の所得割・法人税を1つの式で決める場合の税収のシナリオ

税率の決まり
  - 所得税は一律の税率 t とする。
  - 住民税の所得割の税率の上限 r は、標準税率（10%。道府県と市町村の合計）か、標準税率に 0.1% を足した率とする。
  - 法人税率は t + r とする（法人住民税の法人税割は国の法人税に統合する）。
控除
  - 所得税と住民税の所得割の控除は、基礎控除だけとする。生活保護の生活水準まで課税しないことを目的とし、
    200万円を仮の値として、150万円と250万円も計算する。
課税の区切り（どちらにするかは、これから検討する）
  A 個人と法人：個人の給与・事業・不動産・雑・譲渡などの所得と金融所得に、t + r をかける。法人の所得に t + r をかける。
  B 給与と事業：個人の給与・雑（公的年金など）の所得に、基礎控除を引いて t + r をかける。
    事業の所得（法人、個人の事業・不動産）には、控除なしで t + r を国がかける。利子・配当・譲渡の所得には、個人の段階ではかけない。
即時償却（法人の設備投資を、買った年に全額差し引く）
  - 入れない
  - 定常状態：毎年の差し引きの増加は、設備投資と減価償却費の差である。
  - 導入した年の上限：新しい設備投資の全額を差し引き、前からの資産の減価償却も続く。差し引きの増加は、最大で設備投資の額になる。
  個人の事業の設備投資には、当てはめていない。
  導入した年の上限は、その年だけの値なので、返済の年数は計算しない。
地方法人税（旧交付税特別会計の借入金の返済に充てる）
  連動：法人税額の 10.3%（現行の税率）とする。
  額で固定：令和8年度の予算額 24,499億円になるよう、移行の時に税率を決める。
  返し終わるまでの年数は、残高 226,178億円、利率は令和8年度の利子 3,773億円の残高に対する割合とし、地方法人税の全額を充てる。
国の所得税の税率 t は、5〜15% の間で動かす。あわせて、次の2つの額と同じ税収になる t を求める。
  - 令和8年度の予算の所得税と法人税の合計
  - いまの改革案の所得税と法人税の合計（policy/revenue_reform_policy.yaml）
前提は flat_tax_model.py と同じく、令和6年の統計を年3%で令和9年に伸ばす。給与は民間給与実態統計による（公務員の給与を含まない）。
申告の所得は、申告納税額のある者の分（令和6年分 申告所得税標本調査 第1表）である。
出力：output/income_corporate_tax_scenarios.csv
"""
import csv
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from flat_tax_model import (salary_units_r9, FINANCIAL_R9, CORP_INCOME_BASE_R6, g,
                            R8_BUDGET_INCOME_TAX, CORP_TAX_R8_BUDGET)

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data/flat_tax"
OUT = ROOT / "output/income_corporate_tax_scenarios.csv"

GROWTH = (1 + g) ** 3
DEDUCTIONS = (150, 200, 250)         # 万円
LOCAL_CAPS = (0.100, 0.101)
RATES = (0.05, 0.075, 0.10, 0.125, 0.15)
REFORM_NOW = (148512 + 87360) / 1e4  # いまの改革案の所得税＋法人税（兆円）
BUDGET_NOW = R8_BUDGET_INCOME_TAX + CORP_TAX_R8_BUDGET
DEBT, DEBT_INTEREST, LCT_AMOUNT, LCT_RATE = 22.6178, 0.3773, 2.4499, 0.103


def read_units():
    units = {}
    for r in csv.DictReader(open(DATA / "nta_shinkoku_r6_table1.csv", encoding="utf-8-sig")):
        p, amt = float(r["人員"]), float(r["合計所得_百万円"])
        if p > 0:
            units.setdefault(r["所得者区分"], []).append((p, amt * 100 / p * GROWTH))
    return units


def base(units, ded):
    return sum(p * max(y - ded, 0) for p, y in units) / 1e8  # 兆円


def main():
    u = read_units()
    inv = {r["項目"].split("（")[0]: float(r["令和6年度_億円"]) / 1e4
           for r in csv.DictReader(open(DATA / "mof_hojin_r6.csv", encoding="utf-8"))}
    corp = CORP_INCOME_BASE_R6 * GROWTH
    exp_cut = {"入れない": 0.0,
               "定常状態": (inv["設備投資"] - inv["減価償却費"]) * GROWTH,
               "導入した年の上限": inv["設備投資"] * GROWTH}
    wage = salary_units_r9
    biz = u["事業所得者"] + u["不動産所得者"]
    pen = u["雑所得者"]
    other = u["他の区分に該当しない所得者"]

    def compute(frame, ded, t, r, cut):
        c = max(corp - cut, 0)
        if frame.startswith("A"):
            ind = base(wage + biz + pen + other, ded) + FINANCIAL_R9
            national_ind, local, bizinc = ind * t, ind * r, 0.0
        else:
            ind = base(wage + pen, ded)
            bizinc = base(biz, 0) * (t + r)
            national_ind, local = ind * t, ind * r
        ct = c * (t + r)
        return ind, national_ind, local, bizinc, ct

    def years(pay):
        if pay <= DEBT_INTEREST:
            return None
        bal, i, n = DEBT, DEBT_INTEREST / DEBT, 0
        while bal > 0 and n < 200:
            bal = bal * (1 + i) - pay
            n += 1
        return n

    rows = []
    for frame in ("A 個人と法人", "B 給与と事業"):
        for ded in DEDUCTIONS:
            for r in LOCAL_CAPS:
                for ex, cut in exp_cut.items():
                    def total(t):
                        _, a, _, b, c = compute(frame, ded, t, r, cut)
                        return a + b + c
                    solved = {}
                    for name, target in (("予算と同額", BUDGET_NOW), ("いまの改革案と同額", REFORM_NOW)):
                        t0, t1 = total(0.0), total(1.0)
                        solved[name] = (target - t0) / (t1 - t0)
                    for label, t in [(f"{x:.1%}", x) for x in RATES] + list(solved.items()):
                        ind, a, loc, b, c = compute(frame, ded, t, r, cut)
                        lct = c * LCT_RATE
                        rows.append({
                            "課税の区切り": frame, "基礎控除(万円)": ded, "住民税所得割の上限": f"{r:.1%}",
                            "法人の即時償却": ex, "tの置き方": label, "所得税率t": round(t, 5),
                            "法人税率": round(t + r, 5), "個人の課税ベース(兆円)": round(ind, 1),
                            "所得税(兆円)": round(a, 2), "個人事業への国の課税(兆円)": round(b, 2),
                            "法人税(兆円)": round(c, 2), "国の計(兆円)": round(a + b + c, 2),
                            "住民税所得割(兆円)": round(loc, 2),
                            "地方法人税・連動(兆円)": round(lct, 2), "連動の返済年数": years(lct) if ex != "導入した年の上限" else "",
                            "地方法人税・額で固定の税率": round(LCT_AMOUNT / c, 4) if c else "",
                            "額で固定の返済年数": years(LCT_AMOUNT)})
    with open(OUT, "w", newline="", encoding="utf-8-sig") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
        w.writeheader()
        w.writerows(rows)

    print(f"法人の所得 {corp:.1f}兆円、即時償却の差し引き増 " + "、".join(f"{k} {v:.1f}" for k, v in exp_cut.items()))
    print(f"個人の所得（令和9年）：給与 {base(wage,0):.1f}、事業 {base(u['事業所得者'],0):.1f}、不動産 {base(u['不動産所得者'],0):.1f}、"
          f"雑 {base(pen,0):.1f}、その他 {base(other,0):.1f}、金融 {FINANCIAL_R9:.1f}")
    print(f"目標：予算 {BUDGET_NOW:.2f}、いまの改革案 {REFORM_NOW:.2f}")
    for x in rows:
        if x["基礎控除(万円)"] == 200 and x["住民税所得割の上限"] == "10.0%" and x["tの置き方"] in ("10.0%", "予算と同額", "いまの改革案と同額"):
            print(x["課税の区切り"], x["法人の即時償却"], x["tの置き方"], f"t={x['所得税率t']:.2%}", "個人ベース", x["個人の課税ベース(兆円)"],
                  "所得税", x["所得税(兆円)"], "個人事業", x["個人事業への国の課税(兆円)"], "法人税", x["法人税(兆円)"], "国計", x["国の計(兆円)"],
                  "住民税", x["住民税所得割(兆円)"], "地法連動", x["地方法人税・連動(兆円)"], x["連動の返済年数"], "固定率", x["地方法人税・額で固定の税率"], x["額で固定の返済年数"])


if __name__ == "__main__":
    main()
