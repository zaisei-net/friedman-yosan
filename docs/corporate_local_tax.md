# 法人にかかる地方の税：基準の当てはめ（案）

作成：2026-12-20。法人住民税・法人事業税・事業所税・固定資産税の償却資産など、法人が主に負担する地方の税と、それにつながる国税に、書き直した基準（docs/tax_transfer_classification.md の1節）を当てはめた。扱いを決めるための資料であり、扱いはまだ決まっていない。

## 1. 基準

- **基準1**：課税の対象を、課税の時点で観察できる事実（所在地・住所・取引の場所など）だけで、1つの団体に割り当てられる。経済的な帰着や受益の場所は問わない。
- **基準2a**：ある団体が集めた税を、ほかの団体に配る仕組み（譲与・清算・交付）がない。
- **基準2b**：1つの納税者の課税標準を、算式で複数の団体に割り振る仕組みがない。
- **基準3（採るかどうかは未決）**：税率を団体が決められる。

どれも二択で判定する。○は満たす、×は反する。

## 2. 当てはめ

金額は総務省「令和8年度 地方税及び地方譲与税収入見込額」の改正法による収入見込額（億円）。国税は令和8年度予算。一般政府の試算（r8/gg/）は、地方税の合計を財務省の国民負担率の見通しの地方税に合わせて一律に約2.5%引き上げているので、そちらの額とは少し違う。

| 税 | 金額 | 基準1 | 基準2a | 基準2b | 基準3 | 根拠（地方税法） |
|---|---|---|---|---|---|---|
| 法人住民税の均等割（道府県 1,540、市町村 4,604） | 6,144 | ○（事務所の所在地ごとの定額） | ○ | ○ | ○（標準税率） | |
| 法人住民税の法人税割（道府県 2,414、市町村 14,384） | 16,798 | ×（複数の団体に事務所がある法人の所得は、事実だけでは割り当てられない） | ○ | ×（従業者数で分割） | ○（標準税率、制限税率あり） | 課税標準は国の法人税額 |
| 法人事業税（所得割・付加価値割・資本割・収入割） | 57,447 | ×（同上） | ×（道府県が市町村へ、経済構造統計の従業者数で按分して交付する。法人事業税交付金） | ×（分割基準で分割） | ○（標準税率、制限税率あり） | 72条の48（分割法人）、72条の76（交付） |
| 事業所税（資産割・従業者割） | 4,318 | ○（事業所の所在地の指定都市等が、その事業所の床面積と従業者の給与で課税） | ○ | ○ | ×（一定税率。課税できる市も法律と政令で決まる） | 701条の31、701条の32 |
| 固定資産税の償却資産（市町村） | 20,880 | ○（資産の所在地。ただし次の行の資産を除く） | ○ | ○（ただし次の行の資産を除く） | ○（標準税率） | |
| 　うち2以上の市町村にわたる資産（船舶・車両などの移動性償却資産、鉄道・発電・送電・配電・電気通信の設備など、総務大臣が指定するもの） | 未取得 | × | ○ | ×（知事・総務大臣が評価し、価格を関係市町村に配分する） | ○ | 389条 |
| 固定資産税の大規模償却資産（道府県分） | 72（特例分等） | ○ | ○ | ×（市町村が課税できる上限を人口などの算式で決め、超えた分を道府県が課税する） | ― | 349条の4 |
| 不動産取得税（法人の取得分を含む） | 4,910 | ○ | ○ | ○ | ○ | |
| 都市計画税（法人の所有分を含む） | 15,079 | ○ | ○ | ○ | ○（制限税率の範囲で任意） | |
| 特別法人事業税（国税） | 26,016（譲与額） | × | ×（人口で譲与） | ×（課税標準は法人事業税額） | ― | |
| 地方法人税（国税） | 24,499 | × | ×（地方交付税の財源） | ― | ― | 借入金の返済まで時限的に残す（決定） |

法人事業税の内訳（所得割・付加価値割・資本割・収入割）の額と、389条の配分資産の額は、これから取得する。

## 3. 当てはめから分かること

- 法人の所得や事業の規模にかかる税（法人税割、法人事業税、特別法人事業税、地方法人税）は、どれも基準1と基準2b に反する。法人事業税は、交付金のため基準2a にも反する。地方の税として基準を満たすには、国に移すか廃止するほかない。
- 基準を満たすのは、事務所・事業所・資産の所在地に結びついた課税（均等割、事業所税、償却資産、不動産取得税、都市計画税）である。ただし、2以上の市町村にわたる償却資産と、大規模償却資産の道府県分は、基準2b に反する。
- 事業所税は基準1・2を満たすが、基準3に反する。基準3を採るかどうかで扱いが変わる。従業者割は給与への課税なので、雇うことへの課税になる。
- 法人税割と地方法人税は国の法人税額を課税標準にしているので、国の法人税をフラットタックスで減らせば、これらも機械的に減る。今の一般政府の試算は、この連動を反映していない。

## 4. 決めること

1. 法人税割と法人事業税（所得割・付加価値割・資本割・収入割）を、国の法人課税に統合するか、廃止するか。
2. 特別法人事業税を、1にあわせて統合するか、廃止するか。
3. 基準3を採るか。採るなら事業所税は、税率を団体が決められる形に改めるか、廃止する。
4. 事業所税の従業者割（給与への課税）を残すか。
5. 2以上の市町村にわたる償却資産と大規模償却資産の扱い。
6. 法人税割と地方法人税の額を、国の法人税額の変化に連動させるか。

7. 法人と個人の税率の関係（4.1）と、国と地方の配分の論点（4.2）をどう扱うか。

2026-12-21 に gamishi が次のとおり決めた。

- 1 のうち法人住民税の法人税割は、国の法人税に統合する。法人事業税は、所得割・付加価値割・資本割・収入割のすべてを廃止する。
- 2：特別法人事業税は、課税標準である法人事業税がなくなるので、廃止する。道府県から市町村への法人事業税交付金もなくなる。
- 3・4：事業所税は、税率を団体が決められる形に改める。課税できる団体（今は指定都市など政令で定める市だけ）も検討する。
- 5：固定資産税そのものの扱いを検討した後に決める。
- 6：連動させる場合と、額で固定する場合の両方を、シナリオとして示す。

### 4.1 法人税率と住民税率の上限を結びつける案

2026-12-20 に gamishi が示した案である。

- 法人税率 ＝ 地方の住民税（所得割）の税率の上限 ＋ 国のフラットな所得税率
- 地方は、上限の範囲で住民税の税率を決める。所得税率、住民税の所得割の上限の税率、法人税率は、どれも法律で決める。
- 配当は個人の段階で課税しない。法人の段階で上限いっぱいの税率をかけたうえ配当にも課税すると、法人の所得の負担が個人より重くなるためである。
- 地方が上限いっぱいの税率をかける地域では、個人と法人の合計の税率が一致し、法人にするかどうかで税の差は生じない。税率が上限より低い地域では法人の方が重くなり、その差は上限と実際の税率の差までである。
- 今の試算の値（国の所得税率 7.8%、住民税の所得割の標準の税率 10%）を当てはめると、法人税率は 17.8% になる。今の試算は法人税を 7.8% で計算しているので、採るなら法人税と住民税の所得割の試算をやり直す。
- 世界最低税率（OECD の第2の柱、15%）を下回らないよう、法人税は会計上の利益にもとづく所得への課税として保つ。ホールとラブシュカの案の事業税の課税のベース（docs/hall_rabushka_flat_tax.md）をそのまま採ると、この点でぶつかるおそれがある。

### 4.2 法人と個人で国と地方の配分が違うことの論点

以下は Claude Code の整理である。文献の書誌と要旨は、2026-12-20 に検索で確かめた（出典は小節の末尾）。

配分の違いそのものは歪みにならない。歪みになるのは、その結果として法人と個人の合計の税率がずれる場合で、次の誘因が生じる。

- 法人にして所得を会社に残す誘因（合計の税率が個人の方が高い場合）。
- 経営者が、地方の税がかかる給与を減らし、国の税だけがかかる会社の利益として受け取る誘因。
- 地方が個人の税率を決めると、上の誘因の強さが地域ごとに変わる。

北欧の二元的所得税（勤労所得には累進の税率、資本所得には一律の税率で課税する）が近い例である。付け替えの誘因を生むのは勤労と資本の税率の差で、その差をどの段階の政府が作ったかによらない。小さな会社の所得を勤労分と資本分に分ける規則が要ることが知られ、ソレンセンはこれを二元的所得税の「アキレス腱」と呼んだ。ノルウェーでは、会社で年300時間を超えて働く株主を「能動的な所有者」とし、その所得を分割する規則を置いた。

北欧4か国の地方の所得税の課税のベースは、次のとおりである（2026-12-20 に確かめた。出典は小節の末尾）。法人の所得への課税は、4か国とも国が行う。

| 国 | 地方の所得税の課税のベース | 資本所得への課税 | 本資料の論点との関係 |
|---|---|---|---|
| スウェーデン | 勤労所得だけ（市と県の税率の合計の平均は 32.41%、2025年） | 国が一律 30% | 地方が勤労所得、国が資本所得と法人の所得に課税する形で、本資料の論点に当たる |
| フィンランド | 勤労所得だけ（市の税率は 4.7〜10.9%、平均 7.54%、2025年） | 国が一律 30%（3万ユーロを超える部分は 34%） | スウェーデンと同じ |
| デンマーク | 勤労所得と資本所得を合わせた課税所得（市の税率の平均は 25.049%、2026年） | 地方の税もかかる | 地方は勤労と資本の両方に課税する |
| ノルウェー | 勤労所得と資本所得を合わせた「一般所得」に一律 22%。県・市・国で分け合う | 一般所得として地方の税もかかる | 地方は勤労と資本の両方に課税する。国は勤労所得にだけ累進の上乗せ（段階税）をかける |

- 本資料の論点（地方が給与にだけ課税し、国が法人の所得に課税する形）に当たるのは、スウェーデンとフィンランドである。デンマークとノルウェーは当たらない。
- ノルウェーの法人の税率は 22% で、個人の一般所得の税率（22%、地方の取り分を含む）と等しい。法人の税率は、OECD「法人税統計」の法定税率のデータ（2025年、国の税率・合計とも 22%）で確かめた。地方の取り分を含めた一律の税率を法人の税率と等しくする形で、4.1 の式と同じ形である。

国と地方を、税率や支出を自分で選ぶ主体として見ると、次の効果がある。

| 効果 | 内容 | 含意 |
|---|---|---|
| 地方どうしの租税競争 | 動きやすい資本に地方が課税すると、地方の公共サービスが過小になる（ズドロウとミエシュコフスキ、1986）。一方、政府を税収を最大にする主体と見れば、地方の間の競争は政府の膨張を抑える。ブレナンとブキャナン（1980）は連邦制をその歯止めとし、地方の間で税収を分け合う仕組みに反対した | 法人の所得は国に置き、地方は土地・住所など動きにくいベースに課税する |
| 国と地方の同じベースの取り合い | 国と地方が同じベースに課税すると、一方の税率が他方の課税ベースに影響する（キーン、1998、垂直的租税外部性）。合計の税率が高くなりがちとされる | 地方が個人の所得に課税するなら、税率の上限を法律で決める |
| 地方の説明責任 | 国からの財政移転は、同額の住民の所得の増加より支出を大きく増やす（フライペーパー効果。ハインズとセイラー、1995 が実証研究をまとめている）。国の救済への期待は、地方の予算制約を緩める（コルナイが企業について示したソフトな予算制約を、ロデンらが地方政府に当てはめた） | 再分配を小さくする設計は、地方の支出と負担を結びつける |
| 地方が企業を受け入れる誘因 | 法人からの税収が地方に入らないと、地方は企業の立地に消極的になりうる | 事業用の土地・建物・償却資産への固定資産税を地方に残す |
| 割り振りの算式をめぐる政治 | 分割基準や譲与の算式は、地方どうしの綱引きと企業の対応を招く | 法人の課税を国に一本化すれば、その余地がなくなる |
| 国の行動 | 法人の税収を国が持つと、地方への移転に回す誘因が残る | 移転の基準（人口と課税力の2指標以内など）を法律で縛る |
| 土地の値段を通じた監視 | 学校などのサービスの良し悪しや固定資産税の重さは地価に表れ、持ち家の住民が地方の政策を監視する（フィッシェル、2001） | 地方の財源を所在地への課税に寄せるほど強く働く |

4.2 の出典（書誌と要旨を確かめたもの）：

- G. R. Zodrow and P. Mieszkowski, "Pigou, Tiebout, property taxation, and the underprovision of local public goods," *Journal of Urban Economics* 19(3), 1986, pp. 356-370. https://ideas.repec.org/a/eee/juecon/v19y1986i3p356-370.html
- G. Brennan and J. M. Buchanan, *The Power to Tax: Analytical Foundations of a Fiscal Constitution*, Cambridge University Press, 1980. https://www.econlib.org/library/Buchanan/buchCv9.html
- M. Keen, "Vertical tax externalities in the theory of fiscal federalism," *IMF Staff Papers* 45(3), 1998, pp. 454-485. https://www.imf.org/external/Pubs/FT/staffp/1998/09-98/pdf/keen.pdf
- J. R. Hines and R. H. Thaler, "Anomalies: The Flypaper Effect," *Journal of Economic Perspectives* 9(4), 1995, pp. 217-226. https://ideas.repec.org/a/aea/jecper/v9y1995i4p217-26.html
- J. Kornai, "The soft budget constraint," *Kyklos* 39(1), 1986, pp. 3-30. https://ideas.repec.org/a/bla/kyklos/v39y1986i1p3-30.html
- J. Rodden, G. Eskeland and J. Litvack (eds.), *Fiscal Decentralization and the Challenge of Hard Budget Constraints*, MIT Press, 2003.（書誌は引用している文献による）
- W. A. Fischel, *The Homevoter Hypothesis*, Harvard University Press, 2001. https://papers.ssrn.com/abstract=294711
- P. B. Sørensen, "Dual Income Taxation: Why and How?," CESifo Working Paper No. 1551, 2005. https://www.cesifo.org/DocDL/cesifo1_wp1551.pdf
- Statistics Norway, "The Achilles heel of the dual income tax." https://www.ssb.no/29043/the-achilles-heel-of-the-dual-income-tax
- スウェーデン：Deloitte, "Sweden Highlights 2023"（地方の所得税は勤労所得にだけかかる）https://www.deloitte.com/content/dam/assets-shared/docs/services/consulting/2024/dttl-tax-swedenhighlights-2023.pdf 、PwC, "Sweden: Taxes on personal income"（資本所得は一律 30%）https://taxsummaries.pwc.com/sweden/individual/taxes-on-personal-income 、Statistics Sweden, "Local taxes 2025" https://scb.se/en/finding-statistics/statistics-by-subject-area/public-finances/local-government-finances/local-taxes/pong/statistical-news/local-taxes-2025
- フィンランド：Finnish Tax Administration, "Tax bases" https://vero.fi/en/individuals/tax-cards-and-tax-returns/tax_card/tax-rate-and-income-ceiling/tax-bases/ 、PwC, "Finland: Taxes on personal income" https://taxsummaries.pwc.com/finland/individual/taxes-on-personal-income
- デンマーク：Statistics Denmark, "Local Government Personal Income Taxation and Church Tax: Statistical presentation" https://www.dst.dk/en/Statistik/dokumentation/documentationofstatistics/local-government-personal-income-taxation-and-church-tax/statistical-presentation 、PwC, "Denmark: Taxes on personal income" https://taxsummaries.pwc.com/denmark/individual/taxes-on-personal-income
- ノルウェーの法人の税率：OECD, Corporate Tax Statistics, Statutory corporate income tax rates（DSD_TAX_CIT@DF_CIT, 2025）、PwC, "Norway: Taxes on corporate income" https://taxsummaries.pwc.com/norway/corporate/taxes-on-corporate-income
- ノルウェー：Skatteetaten, "What are you liable to pay tax on in Norway?" https://www.skatteetaten.no/en/person/foreign/are-you-intending-to-work-in-norway/the-tax-return/what-are-you-liable-to-pay-tax-on-in-norway/ 、PwC, "Norway: Taxes on personal income" https://taxsummaries.pwc.com/norway/individual/taxes-on-personal-income

## 5. 小さな政府の国・地域の実例

一般政府の歳出の名目GDP比（IMF「世界経済見通し」、2024年）が小さい高所得の国・地域と、参考の国について、法人の所得や事業の規模に地方が課税しているかを、各国の法令や政府のページで確かめた（2026-12-20）。

| 国・地域 | 歳出/GDP | 法人の所得・事業の規模への地方の課税 | 確かめたこと |
|---|---|---|---|
| シンガポール | 14.2% | なし | 法人所得税は国（IRAS）が一律17%で課す。タウンカウンシルは、タウンカウンシル法にもとづき公営住宅団地の共用部分を管理する法人で、課税する地方政府ではない（国家開発省のページ） |
| 台湾 | 15.8% | なし | 所得税・営業税（付加価値税）などは国税、直轄市・県（市）の税は土地税・房屋税・使用牌照税・契税・印花税・娯楽税・特別税課（財政収支劃分法8条・12条）。ただし所得税の11%、営業税の全額（徴税費などを除く）、貨物税の10%を国が算式で地方に配る（同8条2項、16条の1）。基準2a に反する仕組みは台湾にもある |
| アラブ首長国連邦 | 20.3% | 首長国の課税が一部に残る | 連邦の法人税法（2022年連邦政令法第47号）は、首長国から権利を得て首長国の課税を受ける採掘事業を対象外とするという。会計事務所の解説による |
| アイルランド | 22.4% | なし（建物への課税のみ） | 地方自治体が、Tailte Éireann（国の評価機関）の評価額に掛ける率（annual rate on valuation）を毎年決める。ダブリン市の 2026年の率は 0.289（ダブリン市の公告）。州・地方の法人所得課税の税収は 0 である（docs/international_subcentral_tax.md）。GDP は多国籍企業の利益で大きく出るので、歳出/GDP は実態より小さい |
| 香港 | 23.2% | なし（課税する地方政府がない） | 香港は独自の税制を持ち、低税率の方針を参考に自ら税を定める（基本法108条）。区の組織は「政権の機関ではない」（同97条） |
| チリ | 26.8% | あり（市の営業許可税） | 市の営業許可税（patente municipal）は、自己資本の 0.25〜0.5% を課す（地方収入法の整理版 Decreto 2385 の24条）。支店などが複数ある納税者は、各事業所の従業者数に比例して各市に納める（同25条）。基準2b に反する |
| スイス（参考） | 31.3% | あり（州・市町村の利益課税） | 法人所得課税の法定税率 19.61% のうち 12.77% が州・市町村の税率（OECD「法人税統計」、2025年。docs/international_subcentral_tax.md） |
| 韓国（参考） | 34.6% | あり（法人地方所得税） | 2以上の地方自治体に事業所がある法人は、大統領令の基準で按分して各自治体に申告納付する（地方税法89条2項）。基準2b に反する |
| 日本 | 37.2% | あり（法人税割、法人事業税） | 2節 |

### 分かること

- 上の表のうち歳出/GDP が 25% 前後までの国・地域（シンガポール、台湾、アイルランド、香港）では、法人の所得や事業の規模への課税は国（香港は特別行政区の政府）に一本化されている。地方の税は、土地・建物などの所在地にかかる税である。
- 台湾の 15.8% には、社会保険の給付が入っていない。社会保険などを足し戻すと約20〜21% になる（docs/taiwan_comparison.md）。
- 法人の所得や事業の規模に地方が課税し、従業者数などの算式で割り振る国には、韓国（34.6%）のほか、境界例（25〜30%）のチリと、実例（25% 以下）のフィリピンがある。算式で割り振る仕組みは、歳出の小さい国にもある。
- ただし台湾は、国税の一部を算式で地方に配っている。法人課税を国に一本化した国でも、地方への財政移転の扱いは別に決まっている。


### 歳出/GDP が 25% 以下の高所得・高中所得の国・地域

上の表に加え、一般政府の歳出の名目GDP比（IMF「世界経済見通し」、2024年）が 25% 以下で、世界銀行の所得区分が高所得または高中所得の国・地域を、各国の法令で確かめた（2026-12-21）。法人の所得、付加価値、給与、資産（不動産を除く）、売上高のいずれかを課税標準とし、地方が課す税を対象とした。規模によらない定額の手数料と、国の税の収入を地方に配る仕組みは、別に記した。台湾は世界銀行の一覧に載っていないので、高所得として扱った。フィリピンは、「世界経済見通し」の値は 25.6% だが、社会保障基金を含む値では 25% 以下になるので加えた（2026-12-23）。

| 国・地域（区分、歳出/GDP） | 事業の規模に応じた地方の税 | 確かめたこと |
|---|---|---|
| コスタリカ（高、18.6%） | あり | 市（カントン）の営業許可税（市町村法典 Ley 7794 88条）。税率は国会が市ごとの法律で定め、例えばアラフエラ中央は前年の売上高の 0.15%（Ley 8236 5条・7条）。本拠が市の外でも、その市の支店の売上高で計算する（同2条） |
| パナマ（高、23.1%） | あり | 地区で行う商工業の活動に課す（Ley 106 de 1973 74条・75条）。資本、売上高、従業員数などで区分し、区分ごとの額を課す（同94条）。市議会が定める（同17条8号）。各地区で行う活動に課す |
| プエルトリコ（高、22.0%） | あり | 市の営業許可税。売上高に、金融業は 1.5% 以下、その他は 0.5% 以下の率を、市議会が定める（Código Municipal Ley 107-2020 7.200条・7.201条・7.202条）。各市に帰属する売上高に課し、帰属が分からない場合は床面積または顧客数で按分する（7.200条(h)） |
| パラグアイ（高中、20.8%） | あり | 市の営業許可税。課税標準は資産で、その市にある資産の額で計算し、他の市にある資産は差し引く（Ley 620/1976 5条、アスンシオンは Ley 881/1981 5条）。税率の表は国の法律が定め、市は法律の範囲で決める（Ley 3966/2010 36条h） |
| フィリピン（高中、25.6%） | あり | 市町の事業税。前年の売上高の段階ごとに、法律の定める上限の範囲で市町が課す（地方政府法 Republic Act 7160 143条）。売上は、それを行った支店のある市町に帰属する。工場などを持つ製造業者などが本社で計上した売上は、本社の市町に 30%、工場などの市町に 70% を割り振り、工場が複数あれば生産量で分ける（同150条）。基準2b に反する |
| ドミニカ共和国（高中、19.4%） | 一般の事業にはなし | 市の税は国の税と重ねてはならない（Ley 176-07 274条）。道路を使う公益事業には、その市での請求額の 3% を課す（同284条） |
| ペルー（高中、22.2%） | なし | 地方税は固定資産税、不動産取得税、自動車税、遊技などの税である（D.Leg. 776 6条）。売上税の 2% を基金に入れ、市町村に指数で配る（同76条） |
| グアテマラ（高中、13.3%） | なし | 地方の税は国会が定めたものに限る（Decreto 12-2002 100条b） |
| ガイアナ（高、22.6%） | なし | 市の主な財源は不動産の評価額にかける税である（Cap. 28:01 206条） |
| インドネシア（高中、16.8%） | なし | 県・市の税は、土地建物税、飲食・ホテルなどの消費の税、広告税などである（法律2022年第1号） |
| ベトナム（高中、18.6%） | なし | 税は国会が定める。付加価値税は国 70%、地方 30% に分ける（国家予算法2025年第89号19条・36条） |
| タイ（高中、22.6%） | なし | 付加価値税の地方分（税率の 1/9）は、国が全国一律で徴収する（歳入局） |
| マレーシア（高中、24.0%） | なし | 地方の営業許可は手数料である（地方政府法1976年 107条）。サバ州とサラワク州は、石油製品の売上に州の税を課す |
| スリランカ（高中、18.9%） | 廃止 | 州の事業売上税は 2010 年以後に廃止した（中部州歳入局） |
| カザフスタン（高中、22.6%） | なし | 地方議会が変えられるのは、個人の住宅の財産税の係数である（税務当局アルマトイ支部） |
| イラン（高中、15.9%） | なし（禁止） | 地方の賦課金は土地・建物・広告などに限り、課税所得への賦課を禁じる（地方収入法1401年 2条）。付加価値税の一部を市・村に人口で配る |
| トルクメニスタン（高中、14.5%） | 国の税として | 都市と集落の整備の負担金は、法人の課税利益の 1.5% で、国の税法典が定め、全額が地方の予算に入る（税法典 7条・208条） |
| 赤道ギニア（高中、17.7%） | なし | 市は国の税と同じ課税標準を使えない（Ley 1/2003 241条） |
| ガボン（高中、24.7%） | 国の税として | 営業許可税は、国の税法典が業種と等級ごとの額を定める（一般税法典 252〜271条） |
| バハマ（高、20.7%） | 国の税として | 売上高に応じた事業許可税は国の税で、地区に還付する（Local Government Bill 2024 81条） |
| アンティグア・バーブーダ（高、20.2%） | なし | バーブーダ評議会は飲食店などの業種に課税できるが、規模に応じた課税標準はない（Cap. 44 19条） |
| セントルシア（高中、24.7%） | なし | 営業許可料は国の手数料で、在庫の額の段階ごとの定額である（Trade Licences Act 8条） |
| アルバ（高、21.9%） | なし | 税は国の条例で課す（憲法 V.11条） |
| サンマリノ（高、20.9%） | なし | 地区の財源は国の予算からの交付金である（Legge 158/2020 33条） |
| マカオ（高、24.8%） | なし | 市の組織は政治権力を持たない機関である（基本法95条） |

分かることは次のとおりである。

- 地方が事業の規模に応じて課税する例は、中南米の4つ（コスタリカ、パナマ、プエルトリコ、パラグアイ）とフィリピンである。課税標準は売上高か資産で、法人の所得や付加価値に地方が課税する例は見つからなかった。
- 中南米の4つは、どれも各市への割当てを事実（その市の事業所の売上高、その市にある資産）で決める。算式を使うのは、プエルトリコの、事実で分けられない場合だけである。フィリピンは、支店の売上は事実で決めるが、製造業者などが本社で計上した売上は算式で割り振る。
- フィリピンを除くアジア、中東、アフリカの国では、地方の税は不動産と消費にかかる税が中心である。国の税の収入を地方に配る国（ベトナム、タイ、イラン、ペルー）はある。
- 歳出が小さい理由は国によって違う。資源の収入が大きい国（アラブ首長国連邦、トルクメニスタン、イラン、赤道ギニア、ガボン、ガイアナ、カザフスタン）、人口の小さい国・地域、アメリカの連邦政府が年金や高齢者の医療保険を払うプエルトリコは、日本と比べる材料として弱い。

表の歳出/GDP は「世界経済見通し」の値で、社会保障基金を含まない国がある。含む値（IMF の政府財政統計）では、コスタリカは 29.4%（2024年）で境界例（25〜30%）、サンマリノは 40.8%（2024年）で 30% を超える側に移り、フィリピンは 24.7%（2023年）で 25% 以下に入る。国・地域の区分は docs/imf_gg_coverage.md の4節による。

この表の出典のうち、ペルー、グアテマラ、トルクメニスタン、ガボンなどは政府のサイトではない法令集の写しによる。URL は次の出典の節に記した。

### 出典

- IMF World Economic Outlook（SDMX API、GGX_NGDP、2024年）：https://api.imf.org/external/sdmx/2.1/data/IMF.RES,WEO/.GGX_NGDP.A?startPeriod=2024&endPeriod=2024
- シンガポール IRAS：https://www.iras.gov.sg/taxes/corporate-income-tax/basics-of-corporate-income-tax/basic-guide-to-corporate-income-tax-for-companies
- シンガポール 国家開発省：https://mnd.gov.sg/our-work/regulating-town-councils/about-town-councils
- 台湾 財政収支劃分法：https://law.moj.gov.tw/LawClass/LawAll.aspx?pcode=G0320015
- アラブ首長国連邦 法人税法（本文は取得できなかった）：https://uaelegislation.gov.ae/en/legislations/1582 、解説 https://www.pwc.com/m1/en/tax/documents/uae-corporate-tax-law-summary.pdf
- ダブリン市 Commercial Property Rates：https://www.dublincity.ie/business-and-events/commercial-property-rates
- 香港 基本法 第4章・第5章：https://www.basiclaw.gov.hk/en/basiclaw/chapter4.html 、https://www.basiclaw.gov.hk/en/basiclaw/chapter5.html
- チリ Decreto 2385（地方収入法の整理版）：https://www.bcn.cl/leychile/navegar?idNorma=18967
- 韓国 地方税法：https://www.law.go.kr/법령/지방세법
- 世界銀行 所得区分（API）：https://api.worldbank.org/v2/country?format=json&per_page=400
- フィリピン Republic Act No. 7160（Local Government Code of 1991。法令集の写し）：https://lawphil.net/statutes/repacts/ra1991/ra_7160_1991.html
- コスタリカ 市町村法典：https://www.tse.go.cr/pdf/normativa/codigomunicipal.pdf 、Ley 8236：https://costa-rica.justia.com/nacionales/leyes/ley-8236/gdoc
- パナマ Ley 106（改正を含む写し）：https://amupa.org.pa/wp-content/uploads/2024/06/LEY-106-con-modificaciones.-A.V.pdf
- プエルトリコ Ley 107-2020 第7編：https://www.lexjuris.com/lexlex/Leyes2020/lexl2020107-VII.htm
- ドミニカ共和国 Ley 176-07：https://republica-dominicana.justia.com/nacionales/leyes/ley-176-07/gdoc
- パラグアイ Ley 620：https://www.bacn.gov.py/leyes-paraguayas/3506/ley-n-620-establece-el-regimen-tributario-para-las-municipalidades-del-interior-del-pais 、Ley 881：https://www.bacn.gov.py/leyes-paraguayas/3505/ley-n-881-establece-el-regimen-tributario-y-de-otros-recursos-para-la-municipalidad-de-asuncion 、Ley 3966：https://www.bacn.gov.py/leyes-paraguayas/969/ley-n-3966-organica-municipal
- ペルー D.Leg. 776（1993年の原文の写し）：https://cancilleria.gov.co/sites/default/files/Normograma/docs/decreto_peru_0776_1993.htm
- グアテマラ Decreto 12-2002（写し）：https://pdba.georgetown.edu/Decen/Guatemala/gu_codigomunicipal.html
- ガイアナ Cap. 28:01：https://faolex.fao.org/docs/pdf/guy204580.pdf
- インドネシア 財務省財政均衡総局の手引き：https://djpk.kemenkeu.go.id/wp-content/uploads/2023/07/Konsep-Buku-Pedum-PDRD-Kabupaten-atau-Kota-Revisi.pdf
- ベトナム 国家予算法2025年第89号（英訳）：https://english.luatvietnam.vn/law-no-89-2025-qh15-on-the-state-budget-dated-june-25-2025-of-the-national-assembly-405621-doc1.html
- タイ 歳入局：https://www.rd.go.th/59935.html
- マレーシア 地方政府法：https://lom.agc.gov.my/ilims/upload/portal/akta/LOM/EN/Act%20171.pdf
- スリランカ 中部州歳入局：https://revenue.cp.gov.lk/turnover-tax/
- カザフスタン 税務当局アルマトイ支部：https://www.gov.kz/memleket/entities/kgd-almaty/documents/details/840513?lang=ru
- イラン 地方収入法：https://rc.majlis.ir/fa/law/print_version/1748781
- トルクメニスタン 税法典（写し）：https://prg.kz/m/amp/document/30415652
- 赤道ギニア Ley 1/2003：https://faolex.fao.org/docs/pdf/eqg199365.pdf
- ガボン 一般税法典2025年版（写し）：https://xqkaraihiqqfcasmduuh.supabase.co/storage/v1/object/public/legal-documents/CGI-Gabon-2025.pdf
- バハマ Local Government Bill 2024：https://cdn.bahamas.gov.bs/tenant/tenantministryofattorneygenera/documents/LOCAL-GOVERNMENT-BILL-2024-20250428081815.pdf
- アンティグア・バーブーダ Cap. 44：https://laws.gov.ag/wp-content/uploads/2018/08/cap-44.pdf
- セントルシア Trade Licences Act：https://www.attorneygeneralchambers.com/laws-of-saint-lucia/trade-licences-act/section-8
- アルバ 憲法（写し）：https://media.unesco.org/sites/default/files/webform/r2e002/59f2293f7c9cc0d8ee760a5d70fcf82419ba585f.pdf
- サンマリノ Legge 158/2020：https://www.consigliograndeegenerale.sm/on-line/home/in-evidenza-in-home-page/documento17119644.html
- マカオ 基本法（英訳）：https://www.wipo.int/wipolex/en/text/185958
