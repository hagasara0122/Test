# 鍾離

[キャラ一覧・凡例](README.md)

## 付着と例外

[TCL 個別資料](https://library.keqingmains.com/characters/geo/zhongli)

[TCL 付着量一覧](https://library.keqingmains.com/resources/compendiums/elemental-gauges)

| 通常 | 重撃 | スキル短押し | 長押し | 爆発 | その他 |
| --- | --- | --- | --- | --- | --- |
| - | - | 2U | On Cast: 1U / Pulse: 1U | 4U | - |

| 攻撃 | GU | ICD | 元素 | ダメージ区分 | Snapshot |
| --- | --- | --- | --- | --- | --- |
| Skill / Stone Stele | 2U | Standard | Geo | Skill | Snapshot |
| Skill / Resonance DMG | 1U | Standard | Geo | Skill | Snapshot |
| Skill / Hold DMG | 1U | Standard | Geo | Skill | Snapshot |
| Burst | 4U | Standard | Geo | Burst | Dynamic |

## サイトのバフ・デバフ登録内容

[buffs.json](../../buffs.json) の分類。味方対象には本人を含む場合もある。条件と対象は天賦本文で確認する。

| ID | 由来 | 名称 | 対象 | 種類 | 計算キー | 効果・条件 |
| --- | --- | --- | --- | --- | --- | --- |
| 431 | 元素スキル | 地心 | 敵 | res | rd炎, rd水, rd雷, rd氷, rd風, rd岩, rd草, rd物理 | 玉璋シールドに守られたキャラクターは、付近範囲内の敵の全元素耐性と物理耐性-20% |
| 432 | 固有天賦 | 贅沢な食饌 | 自身 | flat | fna, fca, fpl, fsk, fbu | HP上限を基準に、鍾離の下記攻撃のダメージが増加する |
| 433 | 固有天賦 | 贅沢な食饌 | 自身 | flat | fna, fca, fpl | ・通常攻撃、重撃と落下攻撃のダメージ増加量:HP上限の1.39% |
| 434 | 固有天賦 | 贅沢な食饌 | 自身 | flat | fsk | ・地心の岩柱、共鳴と長押しダメージ増加量:HP上限の1.9% |
| 435 | 固有天賦 | 贅沢な食饌 | 自身 | flat | fbu | ・天星ダメージ増加量:HP上限の33% |

## KQM 攻略記事

記事内検索用の語。味方や装備への言及も含むため、本人の効果とは限らない。

- [Zhongli Quick Guide - KQM](https://keqingmains.com/q/zhongli-quickguide/)　snapshot、RES Shred、ATK buff、interruption resistance
- [Zhongli Guide: 岩王帝君 - KQM](https://keqingmains.com/zhongli/)　ICD、snapshot、application、RES Shred、DMG Bonus、Flat DMG、ATK buff、interruption resistance

## [TCL 検証記録](https://library.keqingmains.com/evidence/characters/geo/zhongli)

- [Zhongli RES Shred Lingers](https://library.keqingmains.com/evidence/characters/geo/zhongli#zhongli-res-shred-lingers)
- [Zhongli RES Shred Range](https://library.keqingmains.com/evidence/characters/geo/zhongli#zhongli-res-shred-range)
- [Zhongli Pillar Snapshot](https://library.keqingmains.com/evidence/characters/geo/zhongli#zhongli-pillar-snapshot)
- [Zhongli E and Tenacity Snapshot Shenanigans](https://library.keqingmains.com/evidence/characters/geo/zhongli#zhongli-e-and-tenacity-snapshot-shenanigans)
- [Zhongli A1 Has No/Negligible ICD](https://library.keqingmains.com/evidence/characters/geo/zhongli#zhongli-a1-has-nonegligible-icd)
