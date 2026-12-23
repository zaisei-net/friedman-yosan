"""台湾の一般政府の歳出を、社会保険を足し戻して日本と比べる。値の出典は docs/taiwan_comparison.md に書く。
出力：docs/taiwan_comparison.md の数値の確かめ（標準出力）"""

GDP_TW = 25737.1     # 2024年、10億台湾元（衛生福利部の国民医療保健支出の報告に載る主計総処の値）
# 各級政府歳出浄額（2024年度、財政部「113年財政統計年報」表1-3、10億台湾元）
NET = {"一般政務": 470.224, "国防": 467.937, "教育・科学・文化": 989.581, "経済発展": 780.923, "社会福利": 923.761,
       "地域開発・環境保護": 93.363, "退休撫卹（公務員の年金など）": 229.916, "債務の利子など": 100.015, "その他": 18.448}
NET_TOTAL = 4074.169
IN_BUDGET_INSURANCE = 586.102        # 社会福利のうち社会保険支出（政府が負担する保険料や基金への繰入れ）
# 社会保障支出（2024年、主計総処、表3、10億台湾元）
INS = {"労工保険": 557.908, "就業保険": 25.525, "公教人員保険": 39.537, "農民健康保険": 10.944, "全民健康保険": 817.339,
       "軍人保険": 8.960, "農民退休基金": 0.130, "国民年金保険": 102.150}
CIVIL_PENSION = 325.518
WELFARE, WELFARE_SPECIAL_FUNDS = 571.965, 187.024
PENSION = 554.623 + 39.244 + 8.824 + 0.128 + 323.219 + 100.568

GDP_JP24, GDP_JP25 = 649.3197, 679.4595   # 兆円
JP = {"社会保護": 17759.8 + 54.3 + 74529.7 + 6491.1 + 413.8 + 494.1, "保健": 46014.6 + 1100.2 + 302.7 + 261.1 + 391.8,
      "教育": 15319.1 + 5.4 + 1368.1 + 3003.4 + 317.7, "防衛": 7794.2 + 48.7 + 2128.6 - 100.6 + 40.5}

if __name__ == "__main__":
    assert abs(sum(NET.values()) - NET_TOTAL) < 0.01
    pct = lambda v: round(v / GDP_TW * 100, 2)
    print("公表", pct(NET_TOTAL))
    add = sum(INS.values()) - IN_BUDGET_INSURANCE
    a2 = CIVIL_PENSION - NET["退休撫卹（公務員の年金など）"]
    print("社会保険", pct(sum(INS.values())), "予算との重複", pct(IN_BUDGET_INSURANCE), "足す額", pct(add))
    print("社会保険まで", pct(NET_TOTAL + add), "公務員の年金の基金まで", pct(NET_TOTAL + add + a2), "福祉の特別基金まで", pct(NET_TOTAL + add + a2 + WELFARE_SPECIAL_FUNDS))
    for k, v in NET.items():
        print(k, pct(v))
    soc = sum(INS.values()) + CIVIL_PENSION + WELFARE
    print("台湾 社会保障と医療", pct(soc), "年金", pct(PENSION), "健保", pct(INS["全民健康保険"]))
    for k, v in JP.items():
        print("日本", k, round(v / 10 / GDP_JP24, 2))
    jp_soc = (JP["社会保護"] + JP["保健"]) / 10 / GDP_JP24
    full = pct(NET_TOTAL + add + a2 + WELFARE_SPECIAL_FUNDS)
    print("差", 37.15 - full, "うち社会保障と医療", round(jp_soc - pct(soc), 1))
    p_tw, p_jp = pct(PENSION), 57.2 / GDP_JP25 * 100
    print("年金 日", round(p_jp, 1), "台", p_tw, "高齢化をそろえた台湾", round(p_tw * 29.3 / 19.18, 1))
    print("労工保険の未積立", round(14221.8 / GDP_TW * 100))
