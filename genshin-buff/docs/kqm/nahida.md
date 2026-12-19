# ナヒーダ

[キャラ一覧・凡例](README.md)

## 付着と例外

[TCL 個別資料](https://library.keqingmains.com/characters/dendro/nahida)

[TCL 付着量一覧](https://library.keqingmains.com/resources/compendiums/elemental-gauges)

| 通常 | 重撃 | スキル短押し | 長押し | 爆発 | その他 |
| --- | --- | --- | --- | --- | --- |
| 1U | 1U | On Cast: 1U / TKP: 1.5U | - | - | C6: 1U |

| 攻撃 | GU | ICD | 元素 | ダメージ区分 | Snapshot |
| --- | --- | --- | --- | --- | --- |
| Skill / Tap | 1U | None | Dendro | Skill | Dynamic |
| Skill / Hold | 1U | None | Dendro | Skill | Dynamic |
| Skill / Tri-Karma Purification | 1.5U | 1s | Dendro | Skill | Dynamic |
| C6 / Karmic Oblivion | 1U | Standard | Dendro | Skill | — |

## サイトのバフ・デバフ登録内容

[buffs.json](../../buffs.json) の分類。味方対象には本人を含む場合もある。条件と対象は天賦本文で確認する。

| ID | 由来 | 名称 | 対象 | 種類 | 計算キー | 効果・条件 |
| --- | --- | --- | --- | --- | --- | --- |
| 139 | 元素爆発 | 心景幻成 | 自身 | dmg | tsk | ・炎元素:ナヒーダが摩耶の宮殿にいる時、元素スキル「所聞遍計」の滅浄三業によるダメージがアップする |
| 140 | 固有天賦（突破1） | 浄善摂受明論 | 味方 | em | em | チーム内にいる元素熟知の最も高いキャラクターを参照し、その元素熟知の25%を基にフィールド上の領域内キャラクターの元素熟知をアップする |
| 141 | 固有天賦（突破4） | 慧明縁覚智論 | 自身 | dmg | tsk | ナヒーダの元素熟知が200を超えている時、その200を超えた分の元素熟知の数値1につき、所聞遍計の滅浄三業によるダメージ+0.1%、会心率+0.03% |
| 142 | 固有天賦（突破4） | 慧明縁覚智論 | 自身 | crit | crsk | ナヒーダの元素熟知が200を超えている時、その200を超えた分の元素熟知の数値1につき、所聞遍計の滅浄三業によるダメージ+0.1%、会心率+0.03% |
| 143 | 命ノ星座 第2重 | 正覚善見の根 | 味方 | crit | 燃焼会心率, 燃焼会心ダメージ, 開花会心率, 開花会心ダメージ, 超開花会心率, 超開花会心ダメージ, 烈開花会心率, 烈開花会心ダメージ | ・燃焼、開花、超開花、烈開花反応によるダメージを受けると、一定の確率で会心が発生する。なお会心率は20%、会心ダメージは100%に固定される |
| 144 | 命ノ星座 第2重 | 正覚善見の根 | 敵 | defdn | defdn | ・原激化、超激化、または草激化反応を受けた後の8秒間、防御力-30% |
| 145 | 命ノ星座 第2重 | 正覚善見の根 | 味方 | crit | 月開花会心率 | ・受ける月開花反応によるダメージの会心率+10%、会心ダメージ+20% |
| 146 | 命ノ星座 第2重 | 正覚善見の根 | 味方 | crit | 月開花会心ダメージ | ・受ける月開花反応によるダメージの会心率+10%、会心ダメージ+20% |
| 147 | 命ノ星座 第4重 | 比量現行の茎 | 自身 | em | em | 近くに所聞遍計の蘊種印状態にある敵が1/2/3/4体またはそれ以上いる時、ナヒーダの元素熟知が100/120/140/160アップする |

## KQM 攻略記事

記事内検索用の語。味方や装備への言及も含むため、本人の効果とは限らない。

- [Nahida Quick Guide - KQM](https://keqingmains.com/q/nahida-quickguide/)　ICD、snapshot、application、RES Shred、DMG Bonus、ATK buff、EM buff
- [Nahida Guide: For All Knowledge, A Dream - KQM](https://keqingmains.com/nahida/)　ICD、snapshot、application、infusion、RES Shred、DMG Bonus、ATK buff、EM buff、interruption resistance

## [TCL 検証記録](https://library.keqingmains.com/evidence/characters/dendro/nahida)

- [Shatter Is A Reaction Only To Nahida](https://library.keqingmains.com/evidence/characters/dendro/nahida#shatter-is-a-reaction-only-to-nahida)
