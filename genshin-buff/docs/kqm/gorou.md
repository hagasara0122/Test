# ゴロー

[キャラ一覧・凡例](README.md)

## 付着と例外

[TCL 個別資料](https://library.keqingmains.com/characters/geo/gorou)

[TCL 付着量一覧](https://library.keqingmains.com/resources/compendiums/elemental-gauges)

| 通常 | 重撃 | スキル短押し | 長押し | 爆発 | その他 |
| --- | --- | --- | --- | --- | --- |
| - | 1U | 1U | - | Initial Hit: 1U / Crystal Collapse: 1U | - |

| 攻撃 | GU | ICD | 元素 | ダメージ区分 | Snapshot |
| --- | --- | --- | --- | --- | --- |
| Normal Attacks / Fully Charged | 1U | — | — | — | — |
| Skill / War Banner | 1U | 1s | Geo | Skill | - |
| Burst | 1U | - | Geo | Burst | - |
| Burst / Crystal Collapse | 1U | Standard | Geo | Burst | Dynamic |

## サイトのバフ・デバフ登録内容

[buffs.json](../../buffs.json) の分類。味方対象には本人を含む場合もある。条件と対象は天賦本文で確認する。

| ID | 由来 | 名称 | 対象 | 種類 | 計算キー | 効果・条件 |
| --- | --- | --- | --- | --- | --- | --- |
| 454 | 元素スキル | 犬坂の遠吠え方円陣 | 味方 | def | defF | ・1人の時・「堅牢」:防御力がアップ |
| 455 | 元素スキル | 犬坂の遠吠え方円陣 | 味方 | dmg | d岩 | ・3人の時・「粉砕」:上記効果に加え、岩元素ダメージがアップ |
| 456 | 固有天賦（突破1） | 風雨を恐れず | 味方 | def | defP | 獣牙突撃陣形戦法を発動した後の12秒間、周囲のチーム全員の防御力+25% |
| 457 | 固有天賦（突破4） | 報恩の守護 | 自身 | flat | fsk, fbu | 防御力を基にゴローの以下攻撃のダメージが増加する |
| 458 | 固有天賦（突破4） | 報恩の守護 | 自身 | flat | fsk | ・犬坂の遠吠え方円陣のスキルダメージが防御力156%分アップする |
| 459 | 固有天賦（突破4） | 報恩の守護 | 自身 | flat | fbu | ・獣牙突撃陣形戦法のスキルダメージと岩晶崩滅のダメージが防御力15.6%分アップする |
| 460 | 命ノ星座 第6重 | 犬勇・忠に厚きこと山の如く | 味方 | crit | cd岩 | 犬坂の遠吠え方円陣または獣牙突撃陣形戦法発動後の12秒間、発動時の領域状態に基づき、周囲チーム全員の岩元素ダメージの会心ダメージをアップする |

## KQM 攻略記事

記事内検索用の語。味方や装備への言及も含むため、本人の効果とは限らない。

- [Gorou Quick Guide - KQM](https://keqingmains.com/q/gorou-quickguide/)　snapshot、application、RES Shred、DMG Bonus、ATK buff、EM buff、interruption resistance
- [Gorou Guide: Canine Warrior - KQM](https://keqingmains.com/gorou/)　ICD、snapshot、RES Shred、DMG Bonus、interruption resistance

## [TCL 検証記録](https://library.keqingmains.com/evidence/characters/geo/gorou)

- [Gorou Buff Activation And Tickrate](https://library.keqingmains.com/evidence/characters/geo/gorou#gorou-buff-activation-and-tickrate)
