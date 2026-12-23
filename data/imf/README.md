# IMF 世界経済見通しの一般政府の歳出・歳入（名目GDP比、全ての国・地域）

- ファイル：weo_gg_revenue_expenditure_pct_gdp.csv（国・地域×年。209 の国・地域と集計区分、1980〜2031年。将来の年は IMF の見通し）
- 指標：一般政府の総支出（GGX_NGDP）と歳入（GGR_NGDP）の名目GDP比（%）
- 出典：IMF World Economic Outlook（データセット IMF.RES:WEO 9.0.0、公表日 2026-10-13）。2026-12-20 に IMF の SDMX API（https://api.imf.org/external/sdmx/2.1/data/IMF.RES,WEO/.GGX_NGDP.A ほか）から取得
- 国・地域名は WEO の国コード表（CL_WEO_COUNTRY）の英語名。G で始まるコードは国の集計区分
- raw_*.csv は取得したままのデータ、dsd.xml はデータ構造の定義
- gfs_expenditure_by_sector.csv：IMF 政府財政統計（IMF.STA:GFS_SOO 12.0.0）の総支出（G2M_T）の名目GDP比を、23 の国・地域（30 を照会し、値があったもの）の政府の部門別にまとめたもの（2017年以降、2026-12-23 取得）。S13 は一般政府、S1311 は中央政府、S1313MIXED は地方政府、S1314 は社会保障基金
