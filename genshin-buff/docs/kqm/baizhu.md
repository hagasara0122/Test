# 白朮

[キャラ一覧・凡例](README.md)

## 付着と例外

[TCL 個別資料](https://library.keqingmains.com/characters/dendro/baizhu)

[TCL 付着量一覧](https://library.keqingmains.com/resources/compendiums/elemental-gauges)

| 通常 | 重撃 | スキル短押し | 長押し | 爆発 | その他 |
| --- | --- | --- | --- | --- | --- |
| 1U | 1U | 1U | 1U | 1U | C2: 1U |

| 攻撃 | GU | ICD | 元素 | ダメージ区分 | Snapshot |
| --- | --- | --- | --- | --- | --- |
| Skill / Tap | 1U | 2s | Dendro | Skill | Snapshot |
| Burst | 1U | None | Dendro | Burst | Snapshot |

## サイトのバフ・デバフ登録内容

[buffs.json](../../buffs.json) の分類。味方対象には本人を含む場合もある。条件と対象は天賦本文で確認する。

| ID | 由来 | 名称 | 対象 | 種類 | 計算キー | 効果・条件 |
| --- | --- | --- | --- | --- | --- | --- |
| 127 | 固有天賦（突破1） | 五運終天 | 自身 | dmg | d草 | ・HPが50%以上の時、白朮の草元素ダメージ+25% |
| 128 | 固有天賦（突破4） | 地に在りて形を成す | 味方 | react | 燃焼ダメージバフ, 開花, 超開花, 烈開花 | 白朮のHP上限のうち50000以下の部分をもとに、1000毎に該当キャラクターが起こした燃焼、開花、超開花、烈開花反応によるダメージ+2%、 |
| 129 | 固有天賦（突破4） | 地に在りて形を成す | 味方 | react | rxAgg, rxSpr | 超激化、草激化反応によるダメージ+0.8%、月開花反応によるダメージ+0.7% |
| 130 | 固有天賦（突破4） | 地に在りて形を成す | 味方 | react | 月開花 | 超激化、草激化反応によるダメージ+0.8%、月開花反応によるダメージ+0.7% |
| 131 | 命ノ星座 第4重 | 古法故視 | 味方 | em | em | 癒気全形論を発動した後の15秒間、周囲チーム全員の元素熟知+80 |
| 132 | 命ノ星座 第6重 | 真邪離合 | 自身 | flat | fbu | 癒気全形論の霊気脈のダメージ量が、白朮のHP上限の8%分アップする |
| 1079 | 固有天賦（突破1） | 五運終天 | 自身 | heal | heal | ・HPが50%未満の時、白朮の与える治療効果+20% |

## KQM 攻略記事

記事内検索用の語。味方や装備への言及も含むため、本人の効果とは限らない。

- [Baizhu Quick Guide - KQM](https://keqingmains.com/q/baizhu-quickguide/)　snapshot、application、RES Shred、DMG Bonus、ATK buff、EM buff、interruption resistance
- [Baizhu Guide: Beyond Mortality - KQM](https://keqingmains.com/baizhu/)　ICD、snapshot、application、infusion、RES Shred、DMG Bonus、ATK buff、EM buff、interruption resistance

## [TCL 検証記録](https://library.keqingmains.com/evidence/characters/dendro/baizhu)
