# 雷電将軍

[キャラ一覧・凡例](README.md)

## 付着と例外

[TCL 個別資料](https://library.keqingmains.com/characters/electro/raiden-shogun)

[TCL 付着量一覧](https://library.keqingmains.com/resources/compendiums/elemental-gauges)

| 通常 | 重撃 | スキル短押し | 長押し | 爆発 | その他 |
| --- | --- | --- | --- | --- | --- |
| - | - | Initial Cast: 1U / Proc: 1U | - | Initial Hit: 2U / Infused Attacks: 1U | - |

| 攻撃 | GU | ICD | 元素 | ダメージ区分 | Snapshot |
| --- | --- | --- | --- | --- | --- |
| Skill | 1U | Standard | Electro | Skill | — |
| Skill / Coordinated Attack | 1U | Standard | Electro | Skill | — |
| Burst / Initial Slash | 2U | None | Electro | Burst | Dynamic |
| Burst / Basic Attacks | 1U | Standard | Electro | Burst | Dynamic |

## サイトのバフ・デバフ登録内容

[buffs.json](../../buffs.json) の分類。味方対象には本人を含む場合もある。条件と対象は天賦本文で確認する。

| ID | 由来 | 名称 | 対象 | 種類 | 計算キー | 効果・条件 |
| --- | --- | --- | --- | --- | --- | --- |
| 219 | 元素スキル | 神変・悪曜開眼 | 味方 | dmg | tbu | ・雷罰悪曜の眼を持つキャラクターは継続時間内に、元素爆発の元素エネルギーを基準に、元素爆発ダメージがアップする |
| 220 | 元素爆発 | 奥義・夢想真説 | 自身 | tmul | ratebu | 発動時に消費した諸願百目の輪の願力層数を基準に、夢想の一太刀と夢想の一心の攻撃によるダメージをアップさせる |
| 221 | 固有天賦（突破4） | 殊勝な御体 | 自身 | dmg | d雷 | ・雷元素ダメージ+0.4% |
| 222 | 命ノ星座 第2重 | 斬鉄断金 | 自身 | ign | ignbu | 奥義・夢想真説の夢想の一太刀と夢想の一心状態下の雷電将軍による攻撃は敵の防御力60%を無視する |
| 223 | 命ノ星座 第4重 | 常道への誓い | 味方 | atk | atkP | 奥義・夢想真説による夢想の一心状態終了後、周囲のチーム全員(雷電将軍自身を除く)の攻撃力+30%、持続時間10秒 |

## KQM 攻略記事

記事内検索用の語。味方や装備への言及も含むため、本人の効果とは限らない。

- [Raiden Shogun Quick Guide - KQM](https://keqingmains.com/q/raiden-quickguide/)　ICD、snapshot、application、RES Shred、DMG Bonus、Additive Base DMG、ATK buff、EM buff、Attack SPD、interruption resistance
- [Raiden Guide: Eternal Transience - KQM](https://keqingmains.com/raiden/)　ICD、snapshot、application、RES Shred、DMG Bonus、ATK buff、EM buff、interruption resistance

## [TCL 検証記録](https://library.keqingmains.com/evidence/characters/electro/raiden-shogun)

- [Raiden E Transformative Interactions](https://library.keqingmains.com/evidence/characters/electro/raiden-shogun#raiden-e-transformative-interactions)
- [Raiden Normals and Burst do not share ICD](https://library.keqingmains.com/evidence/characters/electro/raiden-shogun#raiden-normals-and-burst-do-not-share-icd)
