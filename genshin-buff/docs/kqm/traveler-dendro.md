# 旅人・草

[キャラ一覧・凡例](README.md)

## 付着と例外

[TCL 個別資料](https://library.keqingmains.com/characters/dendro/traveler-dendro)

[TCL 付着量一覧](https://library.keqingmains.com/resources/compendiums/elemental-gauges)

| 通常 | 重撃 | スキル短押し | 長押し | 爆発 | その他 |
| --- | --- | --- | --- | --- | --- |
| - | - | 1U | - | Lamp AoE: 1U / Explosion: 2U | - |

| 攻撃 | GU | ICD | 元素 | ダメージ区分 | Snapshot |
| --- | --- | --- | --- | --- | --- |
| Skill | 1U | None | Dendro | Skill | — |
| Burst / Default | 1U | Standard | Dendro | Burst | Snapshot |
| Burst / Hydro | 1U | Standard | Dendro | Burst | Snapshot |
| Burst / Electro | 1U | Standard | Dendro | Burst | Snapshot |
| Burst / Pyro | 2U | None | Dendro | Burst | Snapshot |

## サイトのバフ・デバフ登録内容

[buffs.json](../../buffs.json) の分類。味方対象には本人を含む場合もある。条件と対象は天賦本文で確認する。

| ID | 由来 | 名称 | 対象 | 種類 | 計算キー | 効果・条件 |
| --- | --- | --- | --- | --- | --- | --- |
| 606 | 固有天賦（突破1） | 蔓生の埜草 | 味方 | em | em | 草蓮灯が存在する間、1秒毎に領域内フィールド上キャラクターの元素熟知を6アップさせる「蓮光遍照」効果を1層獲得する |
| 607 | 固有天賦（突破4） | 生い茂る草叢 | 自身 | dmg | tsk | 旅人自身の元素熟知の数値が1につき、草縁剣によるダメージ+0.15%、臥草若化によるダメージ+0.1% |
| 608 | 固有天賦（突破4） | 生い茂る草叢 | 自身 | dmg | tbu | 旅人自身の元素熟知の数値が1につき、草縁剣によるダメージ+0.15%、臥草若化によるダメージ+0.1% |
| 609 | 固有天賦 | 異邦の恵草 | 自身 | flat | fca | ・重撃がより大きな草元素ダメージを与えるようになる。ダメージアップ量は旅人の攻撃力の80%に相当 |
| 610 | 命ノ星座 第6重 | 蘊思の霜草 | 味方 | dmg | d草 | 草蓮灯の「蓮光遍照」影響を受けているキャラクターによる草元素ダメージ+12% |
| 611 | 命ノ星座 第6重 | 蘊思の霜草 | 味方 | dmg | d炎, d水, d雷 | 草蓮灯が蓮光幻変を発動していた場合、さらに対応する元素ダメージ+12% |

## KQM 攻略記事

記事内検索用の語。味方や装備への言及も含むため、本人の効果とは限らない。

- [Dendro Traveler Quick Guide - KQM](https://keqingmains.com/q/dendro-traveler-quickguide/)　ICD、snapshot、application、infusion、DMG Bonus、ATK buff、EM buff
- [Dendro Traveler Guide - KQM](https://keqingmains.com/dendro-traveler/)　

## [TCL 検証記録](https://library.keqingmains.com/evidence/characters/dendro/traveler-dendro)

- [MC Base ATK Buff](https://library.keqingmains.com/evidence/characters/dendro/traveler-dendro#mc-base-atk-buff)
