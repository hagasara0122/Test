# ベネット

[キャラ一覧・凡例](README.md)

## 付着と例外

[TCL 個別資料](https://library.keqingmains.com/characters/pyro/bennett)

[TCL 付着量一覧](https://library.keqingmains.com/resources/compendiums/elemental-gauges)

| 通常 | 重撃 | スキル短押し | 長押し | 爆発 | その他 |
| --- | --- | --- | --- | --- | --- |
| - | - | 2U | Stage 1: 1U / Stage 2: 1U | 2U | C4: 1U |

| 攻撃 | GU | ICD | 元素 | ダメージ区分 | Snapshot |
| --- | --- | --- | --- | --- | --- |
| Skill / Skill Press | 2U | None | Pyro | Skill | Dynamic |
| Skill / Skill Hold (Level 1) | 2x 1U | None | Pyro | Skill | Dynamic |
| Skill / Skill Hold (Level 2) | 3x 1U | None | Pyro | Skill | Dynamic |
| Burst | 2U | None | Pyro | Burst | Snapshot |
| C4 / Skill Hold (Level 1) + Normal Attack | 3x 1U | 3 hits/2.5s | Pyro | Skill | Dynamic |

## サイトのバフ・デバフ登録内容

[buffs.json](../../buffs.json) の分類。味方対象には本人を含む場合もある。条件と対象は天賦本文で確認する。

| ID | 由来 | 名称 | 対象 | 種類 | 計算キー | 効果・条件 |
| --- | --- | --- | --- | --- | --- | --- |
| 359 | 元素爆発 | 素晴らしい旅 | 味方 | atk | atkF | ・エリア内のキャラクターのHPが70%を超えている場合、ベネットの基礎攻撃力を基準に、一定割合の攻撃力がアップする |
| 360 | 命ノ星座 第6重 | 烈火と勇気 | 味方 | dmg | d炎 | 素晴らしい旅エリア内にいる片手剣、両手剣、長柄武器キャラクターの炎元素ダメージ+15%、さらに炎元素付与状態を獲得する |
| 1090 | 命ノ星座 第1重 | 冒険の憧れ | 味方 | atk | atkF | 素晴らしい旅の攻撃力アップ効果のHPによる制限がなくなり、更にベネットの基礎攻撃力の20%に当たる数値を追加する |
| 1091 | 命ノ星座 第2重 | 絶境踏破 | 自身 | er | er | ベネットのHPが70%以下になると、元素チャージ効率+30% |

## KQM 攻略記事

記事内検索用の語。味方や装備への言及も含むため、本人の効果とは限らない。

- [Bennett Quick Guide - KQM](https://keqingmains.com/q/bennett-quickguide/)　ICD、snapshot、application、infusion、RES Shred、DMG Bonus、Additive Base DMG、ATK buff、EM buff、interruption resistance
- [Bennett Guide: Trial by Fire - KQM](https://keqingmains.com/bennett/)　snapshot、application、infusion、RES Shred、DMG Bonus、ATK buff、EM buff

## [TCL 検証記録](https://library.keqingmains.com/evidence/characters/pyro/bennett)

- [Inspiration Field Buff Duration](https://library.keqingmains.com/evidence/characters/pyro/bennett#inspiration-field-buff-duration)
- [Bennett Q and C6 Buff Self Application](https://library.keqingmains.com/evidence/characters/pyro/bennett#bennett-q-and-c6-buff-self-application)
- [Bennett C4 Gauge](https://library.keqingmains.com/evidence/characters/pyro/bennett#bennett-c4-gauge)
- [Gauge Units of C6 Infusion](https://library.keqingmains.com/evidence/characters/pyro/bennett#gauge-units-of-c6-infusion)
- [Duration of C6 Infusion](https://library.keqingmains.com/evidence/characters/pyro/bennett#duration-of-c6-infusion)
- [C6 Bennett Pyro DMG bonus in coop](https://library.keqingmains.com/evidence/characters/pyro/bennett#c6-bennett-pyro-dmg-bonus-in-coop)
- [C6 Bennett Pyro Damage Bonus affects Catalyst and Bow-wielders](https://library.keqingmains.com/evidence/characters/pyro/bennett#c6-bennett-pyro-damage-bonus-affects-catalyst-and-bow-wielders)
- [Knockback Protection Interaction](https://library.keqingmains.com/evidence/characters/pyro/bennett#knockback-protection-interaction)
- [Noblesse Oblige (2) Interaction](https://library.keqingmains.com/evidence/characters/pyro/bennett#noblesse-oblige-2-interaction)
