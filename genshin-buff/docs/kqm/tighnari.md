# ティナリ

[キャラ一覧・凡例](README.md)

## 付着と例外

[TCL 個別資料](https://library.keqingmains.com/characters/dendro/tighnari)

[TCL 付着量一覧](https://library.keqingmains.com/resources/compendiums/elemental-gauges)

| 通常 | 重撃 | スキル短押し | 長押し | 爆発 | その他 |
| --- | --- | --- | --- | --- | --- |
| - | 1U | 1U | - | Tanglevine Shaft: 1U / Secondary Tanglevine Shaft: 1U | - |

| 攻撃 | GU | ICD | 元素 | ダメージ区分 | Snapshot |
| --- | --- | --- | --- | --- | --- |
| Normal Attacks / Charge Level 1 | 1U | — | — | — | — |
| Normal Attacks / Wreath Arrow + Clusterbloom Arrow | 1U | — | — | — | — |
| Normal Attacks / Wreath Arrow + Clusterbloom Arrow (in E) | 1U | — | — | — | — |
| Skill | 1U | None | Dendro | Skill | Snapshot |
| Burst / Primary | 1U | Standard | Dendro | Burst | Snapshot |
| Burst / Secondary | 1U | Standard | Dendro | Burst | Dynamic |

## サイトのバフ・デバフ登録内容

[buffs.json](../../buffs.json) の分類。味方対象には本人を含む場合もある。条件と対象は天賦本文で確認する。

| ID | 由来 | 名称 | 対象 | 種類 | 計算キー | 効果・条件 |
| --- | --- | --- | --- | --- | --- | --- |
| 148 | 固有天賦（突破1） | 深き眼識 | 自身 | em | em | ティナリが花筐の矢を発射する後、元素熟知+50、継続時間4秒 |
| 149 | 固有天賦（突破4） | 草樹精通 | 自身 | dmg | tca, tbu | ティナリの元素熟知の数値が1につき、自身の重撃と造生・蔓纏いの矢によるダメージ+0.06% |
| 150 | 命ノ星座 第1重 | 根から判断する原初 | 自身 | crit | crca | ティナリの重撃の会心率+15% |
| 151 | 命ノ星座 第2重 | 茎から分析する由来 | 自身 | dmg | d草 | 識果榴弾の識蘊の領域に敵がいる時、ティナリの草元素ダメージ+20% |
| 152 | 命ノ星座 第4重 | 葉から垣間見る盛衰 | 味方 | em | em | 造生・蔓纏いの矢を放つと、周囲のチーム全員の元素熟知+60、継続時間8秒 |
| 153 | 命ノ星座 第4重 | 葉から垣間見る盛衰 | 味方 | em | em | 造生・蔓纏いの矢が燃焼、開花、月開花、原激化、または草激化反応を起こすと、元素熟知がさらに60アップし、継続時間がリセットされる |

## KQM 攻略記事

記事内検索用の語。味方や装備への言及も含むため、本人の効果とは限らない。

- [Tighnari Quick Guide - KQM](https://keqingmains.com/q/tighnari-quickguide/)　ICD、application、DMG Bonus、EM buff
- [Tighnari: Verdant Strider - KQM](https://keqingmains.com/tighnari/)　ICD、snapshot、application、infusion、DMG Bonus、EM buff

## [TCL 検証記録](https://library.keqingmains.com/evidence/characters/dendro/tighnari)

- [Hunter's passive and Tighnari A4 Benefit From Percentage Based Em Buffs](https://library.keqingmains.com/evidence/characters/dendro/tighnari#hunters-passive-and-tighnari-a4-benefit-from-percentage-based-em-buffs)
- [Tighnari Clusterbloom Travel Time And Slingshot Buff](https://library.keqingmains.com/evidence/characters/dendro/tighnari#tighnari-clusterbloom-travel-time-and-slingshot-buff)
