# ディオナ

[キャラ一覧・凡例](README.md)

## 付着と例外

[TCL 個別資料](https://library.keqingmains.com/characters/cryo/diona)

[TCL 付着量一覧](https://library.keqingmains.com/resources/compendiums/elemental-gauges)

| 通常 | 重撃 | スキル短押し | 長押し | 爆発 | その他 |
| --- | --- | --- | --- | --- | --- |
| - | 1U | 1U | 1U | 1U | - |

| 攻撃 | GU | ICD | 元素 | ダメージ区分 | Snapshot |
| --- | --- | --- | --- | --- | --- |
| Normal Attacks / Fully Charged | 1U | — | — | — | — |
| Normal Attacks / C4 Fully Charged | 1U | — | — | — | — |
| Skill / Tap | 1U | Standard | Cryo | Skill | Snapshot |
| Skill / Hold | 1U x 2 | Standard | Cryo | Skill | Snapshot |
| Burst | 1U | — | — | — | — |
| Burst / Field | 1U | Standard | — | — | — |

## サイトのバフ・デバフ登録内容

[buffs.json](../../buffs.json) の分類。味方対象には本人を含む場合もある。条件と対象は天賦本文で確認する。

| ID | 由来 | 名称 | 対象 | 種類 | 計算キー | 効果・条件 |
| --- | --- | --- | --- | --- | --- | --- |
| 566 | 命ノ星座 第2重 | クールキャッツクロー | 自身 | dmg | tsk | フリーズキャッツクローによるダメージ+15%、シールドのダメージ吸収量+15% |
| 567 | 命ノ星座 第6重 | キャッツテールが閉店の時 | 味方 | em | em | ・HPが50%を超えている時、元素熟知+200 |
| 568 | 命ノ星座 第6重 | キャッツテールが閉店の時 | 自身 | hp | hpP | さらに、ディオナのHP上限+25% |
| 569 | 命ノ星座 第6重 | キャッツテールが閉店の時 | 味方 | react | 超電導ダメージバフ, 拡散ダメージバフ, 星電導, 星拡散 | 輝映・星閃: 特製スピリッツエリアにいるキャラクターが与える対応する反応のダメージがアップする |
| 570 | 命ノ星座 第6重 | キャッツテールが閉店の時 | 味方 | react | 超電導ダメージバフ, 星電導 | 輝映・星電導: 超電導、星電導反応によるダメージ+40% |
| 571 | 命ノ星座 第6重 | キャッツテールが閉店の時 | 味方 | react | 拡散ダメージバフ, 星拡散 | 輝映・星拡散: 氷元素拡散、星拡散反応のダメージ+40% |
| 1094 | 命ノ星座 第6重 | キャッツテールが閉店の時 | 味方 | inheal | inheal | ・HPが50%以下の時、受ける治療効果+30% |

## KQM 攻略記事

記事内検索用の語。味方や装備への言及も含むため、本人の効果とは限らない。

- [Diona Quick Guide - KQM](https://keqingmains.com/q/diona-quickguide/)　ICD、application、RES Shred、DMG Bonus、Additive Base DMG、ATK buff、EM buff
- [Diona Guide: A Beginning in Bartending - KQM](https://keqingmains.com/diona/)　ICD、snapshot、application、EM buff

## [TCL 検証記録](https://library.keqingmains.com/evidence/characters/cryo/diona)

- [Non-charged Aimed Shots share Elemental application ICD with Charged Aimed Shots, despite not having an Element themselves](https://library.keqingmains.com/evidence/characters/cryo/diona#non-charged-aimed-shots-share-elemental-application-icd-with-charged-aimed-shots-despite-not-having-an-element-themselves)
- [Diona Elemental Skill ICD analysis](https://library.keqingmains.com/evidence/characters/cryo/diona#diona-elemental-skill-icd-analysis)
- [Diona's Burst Position Snapshot](https://library.keqingmains.com/evidence/characters/cryo/diona#dionas-burst-position-snapshot)
