# 九条裟羅

[キャラ一覧・凡例](README.md)

## 付着と例外

[TCL 個別資料](https://library.keqingmains.com/characters/electro/kujou-sara)

[TCL 付着量一覧](https://library.keqingmains.com/resources/compendiums/elemental-gauges)

| 通常 | 重撃 | スキル短押し | 長押し | 爆発 | その他 |
| --- | --- | --- | --- | --- | --- |
| - | 1U | Skill Damage: 1U / C2: 1U | - | 1U | - |

| 攻撃 | GU | ICD | 元素 | ダメージ区分 | Snapshot |
| --- | --- | --- | --- | --- | --- |
| Normal Attacks / Fully Charged | 1U | — | — | — | — |
| Normal Attacks / A1 Fully Charged | 1U | — | — | — | — |
| Skill | 1U | — | Electro | Skill | Snapshot |
| Burst | 1U | — | Electro | Burst | Snapshot |
| C2 | 1U | — | — | Elemental Skill | — |

## サイトのバフ・デバフ登録内容

[buffs.json](../../buffs.json) の分類。味方対象には本人を含む場合もある。条件と対象は天賦本文で確認する。

| ID | 由来 | 名称 | 対象 | 種類 | 計算キー | 効果・条件 |
| --- | --- | --- | --- | --- | --- | --- |
| 255 | 元素スキル | 烏天狗雷霆召呪 | 味方 | atk | atkF | 「烏羽」は短時間後に天狗呪雷・伏を引き起こし、範囲内の敵に雷元素ダメージを与え、範囲内のフィールド上キャラクターの攻撃力を、九条裟羅の基礎攻撃力を基準にアップさせる |
| 256 | 元素爆発 | 煌煌千道鎮式 | 味方 | atk | atkF | 天狗呪雷・金剛破と天狗呪雷・雷礫は、範囲内のフィールド上キャラクターに、元素スキル「烏天狗雷霆召呪」に相当する攻撃力アップ効果を与える |
| 257 | 命ノ星座 第6重 | 我界 | 味方 | crit | cd雷 | 天狗呪雷による攻撃力アップ状態のキャラクターは、雷元素ダメージの会心ダメージ+60% |

## KQM 攻略記事

記事内検索用の語。味方や装備への言及も含むため、本人の効果とは限らない。

- [Sara Quick Guide - KQM](https://keqingmains.com/q/sara-quickguide/)　snapshot、application、RES Shred、ATK buff
- [Sara Guide: Kujou’s Training Manual - KQM](https://keqingmains.com/sara/)　snapshot、application、DMG Bonus、ATK buff、EM buff

## [TCL 検証記録](https://library.keqingmains.com/evidence/characters/electro/kujou-sara)

- [Crow feather interactions](https://library.keqingmains.com/evidence/characters/electro/kujou-sara#crow-feather-interactions)
- [Double Buff with Sara C2](https://library.keqingmains.com/evidence/characters/electro/kujou-sara#double-buff-with-sara-c2)
- [Double Snapshot with Sara's Burst](https://library.keqingmains.com/evidence/characters/electro/kujou-sara#double-snapshot-with-saras-burst)
- [Exact Crowfeather Buff Timing](https://library.keqingmains.com/evidence/characters/electro/kujou-sara#exact-crowfeather-buff-timing)
- [Pre-A4 EMC Skill ER Buff with Sara A4](https://library.keqingmains.com/evidence/characters/electro/kujou-sara#pre-a4-emc-skill-er-buff-with-sara-a4)
