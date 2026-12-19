# ファルザン

[キャラ一覧・凡例](README.md)

## 付着と例外

[TCL 個別資料](https://library.keqingmains.com/characters/anemo/faruzan)

[TCL 付着量一覧](https://library.keqingmains.com/resources/compendiums/elemental-gauges)

| 通常 | 重撃 | スキル短押し | 長押し | 爆発 | その他 |
| --- | --- | --- | --- | --- | --- |
| - | 1U | On Cast: 1U / Pressurized Collapse Vortex: 1U | - | 1U | - |

| 攻撃 | GU | ICD | 元素 | ダメージ区分 | Snapshot |
| --- | --- | --- | --- | --- | --- |
| Normal Attacks / Fully Charged | 1U | — | — | — | — |
| Normal Attacks / Hurricane Arrow | 1U | — | — | — | — |
| Skill | 1U | None | Anemo | Skill | - |
| Skill / Pressurized Collapse Vortex / (on enemies / on characters) | 1U / 2U | None / None | Anemo / Anemo | Skill / Skill | Dynamic |
| Burst | 1U | None | Anemo | Burst | Dynamic |

## サイトのバフ・デバフ登録内容

[buffs.json](../../buffs.json) の分類。味方対象には本人を含む場合もある。条件と対象は天賦本文で確認する。

| ID | 由来 | 名称 | 対象 | 種類 | 計算キー | 効果・条件 |
| --- | --- | --- | --- | --- | --- | --- |
| 79 | 元素爆発 | 搏風秘道 | 敵 | res | rd風 | ・烈風波を放つ時、周囲の敵に「詭風の禍つ」効果を付与し、敵の風元素耐性をダウンさせる |
| 80 | 元素爆発 | 搏風秘道 | 味方 | dmg | d風 | ・烈風波を放つ時、周囲のチーム全員に「祈風の恵み」効果を付与し、風元素ダメージをアップする |
| 81 | 命ノ星座 第6重 | 妙道合一 | 味方 | crit | cd風 | 搏風秘道の「祈風の恵み」状態のキャラクターが風元素ダメージを与えるとき、会心ダメージ+40% |
| 1077 | 固有天賦（突破4） | 七窟遺智 | 味方 | flat | flat風 | 搏風秘道の「祈風の恵み」効果を持つキャラクターの通常攻撃、重撃、落下攻撃、元素スキル、または元素爆発が敵に風元素ダメージを与える時、烈風護持効果を発動し、ファルザンの基礎攻撃力の32%分を基準に与えるダメージを上げる |

## KQM 攻略記事

記事内検索用の語。味方や装備への言及も含むため、本人の効果とは限らない。

- [Faruzan Quick Guide - KQM](https://keqingmains.com/q/faruzan-quickguide/)　application、infusion、RES Shred、DMG Bonus、ATK buff、interruption resistance
- [Faruzan Guide: Enigmatic Machinist - KQM](https://keqingmains.com/faruzan/)　ICD、snapshot、application、RES Shred、DMG Bonus、Additive Base DMG、ATK buff

## [TCL 検証記録](https://library.keqingmains.com/evidence/characters/anemo/faruzan)

- [Faruzan A4 is AdditiveBaseDMGBonus](https://library.keqingmains.com/evidence/characters/anemo/faruzan#faruzan-a4-is-additivebasedmgbonus)
- [Faru C6 Icd Does Not Reset On Burst Recast](https://library.keqingmains.com/evidence/characters/anemo/faruzan#faru-c6-icd-does-not-reset-on-burst-recast)
