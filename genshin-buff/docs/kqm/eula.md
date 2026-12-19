# エウルア

[キャラ一覧・凡例](README.md)

## 付着と例外

光臨の剣の爆発は物理。発動時の氷攻撃と分ける。

[TCL 個別資料](https://library.keqingmains.com/characters/cryo/eula)

[TCL 付着量一覧](https://library.keqingmains.com/resources/compendiums/elemental-gauges)

| 通常 | 重撃 | スキル短押し | 長押し | 爆発 | その他 |
| --- | --- | --- | --- | --- | --- |
| - | - | 1U | 1U | 2U | - |

| 攻撃 | GU | ICD | 元素 | ダメージ区分 | Snapshot |
| --- | --- | --- | --- | --- | --- |
| Skill / Press | 1U | None | Cryo | Skill | - |
| Skill / Hold | 1U | None | Cryo | Skill | - |
| Skill / Icewhirl Brand | 1U | Standard | Cryo | Skill | - |
| Burst / Skill | 2U | None | Cryo | Burst | Dynamic |
| Burst / Lightfall Sword | None | None | Physical | Burst | Dynamic |

## サイトのバフ・デバフ登録内容

[buffs.json](../../buffs.json) の分類。味方対象には本人を含む場合もある。条件と対象は天賦本文で確認する。

| ID | 由来 | 名称 | 対象 | 種類 | 計算キー | 効果・条件 |
| --- | --- | --- | --- | --- | --- | --- |
| 534 | 元素スキル | 氷潮の渦 | 自身 | def | defP | エウルアの防御力と中断耐性をアップさせる |
| 535 | 元素スキル | 氷潮の渦 | 敵 | res | rd氷, rd物理 | 冷酷な心を消費すると、周囲の敵の物理耐性および氷元素耐性をダウンさせる |
| 536 | 命ノ星座 第1重 | 潮の幻像 | 自身 | dmg | d物理 | 氷潮の渦の冷酷な心を消費するとエウルアの物理ダメージ+30%、継続時間6秒 |
| 537 | 命ノ星座 第4重 | 劣等感との戦い | 自身 | dmg | tbu | HP50%未満の敵に対する光臨の剣のダメージ+25% |

## KQM 攻略記事

記事内検索用の語。味方や装備への言及も含むため、本人の効果とは限らない。

- [Eula Quick Guide - KQM](https://keqingmains.com/q/eula-quickguide/)　ICD、application、RES Shred、ATK buff、Attack SPD
- [Eula Guide: Noblesse Oblige - KQM](https://keqingmains.com/eula/)　ICD、snapshot、application、ATK buff、interruption resistance

## [TCL 検証記録](https://library.keqingmains.com/evidence/characters/cryo/eula)

- [Eula Swap Buff](https://library.keqingmains.com/evidence/characters/cryo/eula#eula-swap-buff)
- [Eula Burst Buffs Catalog](https://library.keqingmains.com/evidence/characters/cryo/eula#eula-burst-buffs-catalog)
