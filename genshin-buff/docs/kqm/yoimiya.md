# 宵宮

[キャラ一覧・凡例](README.md)

## 付着と例外

[TCL 個別資料](https://library.keqingmains.com/characters/pyro/yoimiya)

[TCL 付着量一覧](https://library.keqingmains.com/resources/compendiums/elemental-gauges)

| 通常 | 重撃 | スキル短押し | 長押し | 爆発 | その他 |
| --- | --- | --- | --- | --- | --- |
| - | Charge Shot: 1U / Kindling Arrows: 1U | Pyro Infusion: 1U | - | On Cast: 2U / Aurous Blaze: 1U | - |

| 攻撃 | GU | ICD | 元素 | ダメージ区分 | Snapshot |
| --- | --- | --- | --- | --- | --- |
| Normal Attacks / Charge Level 1 | 1U | — | — | — | — |
| Normal Attacks / Kindling Arrows (1, 2, 3) | 1U | — | — | — | — |
| Skill | 1U | Standard | Pyro | Normal Attack | — |
| Burst | 2U | None | — | — | — |
| Burst / Aurous Blaze Explosion | 1U | Standard | — | — | — |

## サイトのバフ・デバフ登録内容

[buffs.json](../../buffs.json) の分類。味方対象には本人を含む場合もある。条件と対象は天賦本文で確認する。

| ID | 由来 | 名称 | 対象 | 種類 | 計算キー | 効果・条件 |
| --- | --- | --- | --- | --- | --- | --- |
| 317 | 元素スキル | 焔硝の庭火舞い | 自身 | mult | mulna | 炎元素ダメージに変化し、通常攻撃のダメージがアップする |
| 318 | 固有天賦（突破1） | 袖火百景図 | 自身 | dmg | d炎 | 焔硝の庭火舞いの効果継続時間中、宵宮の通常攻撃が命中すると、炎元素ダメージ+2%、継続時間3秒、最大10重まで |
| 319 | 固有天賦（突破4） | 炎昼の風物詩 | 味方 | atk | atkP | 琉金の雲間草を発動した後の15秒内、周囲のチーム全員(宵宮自身を除く)の攻撃力+10% |
| 320 | 固有天賦（突破4） | 炎昼の風物詩 | 味方 | atk | atkP | また、宵宮が琉金の雲間草を発動時に固有天賦「袖火百景図」の重ねた数をもとに、1重ごとにさらに攻撃力を1%アップする |
| 321 | 命ノ星座 第1重 | 紅玉の琉金 | 自身 | atk | atkP | また、宵宮自身が発動した琉金の炎の影響を受けた敵が継続時間内に倒されると、宵宮の攻撃力+20%、継続時間20秒 |
| 322 | 命ノ星座 第2重 | 万燈の火 | 自身 | dmg | d炎 | 宵宮の炎元素ダメージで会心が発生した後の6秒間、宵宮の炎元素ダメージ+25% |

## KQM 攻略記事

記事内検索用の語。味方や装備への言及も含むため、本人の効果とは限らない。

- [Yoimiya Quick Guide - KQM](https://keqingmains.com/q/yoimiya-quickguide/)　ICD、snapshot、application、RES Shred、DMG Bonus、Additive Base DMG、ATK buff、EM buff、Attack SPD、interruption resistance
- [Yoimiya Guide: Frolicking Flames - KQM](https://keqingmains.com/yoimiya/)　ICD、snapshot、application、infusion、RES Shred、DMG Bonus、Additive Base DMG、ATK buff、EM buff、Attack SPD、interruption resistance

## [TCL 検証記録](https://library.keqingmains.com/evidence/characters/pyro/yoimiya)

- [Kindling Arrows Interaction with Amos' Bow](https://library.keqingmains.com/evidence/characters/pyro/yoimiya#kindling-arrows-interaction-with-amos-bow)
- [Yoimiya Kindling Arrows Weakspot Interaction](https://library.keqingmains.com/evidence/characters/pyro/yoimiya#yoimiya-kindling-arrows-weakspot-interaction)
- [Yoimiyas Arrows Snapshot Her Skill Bonus](https://library.keqingmains.com/evidence/characters/pyro/yoimiya#yoimiyas-arrows-snapshot-her-skill-bonus)
