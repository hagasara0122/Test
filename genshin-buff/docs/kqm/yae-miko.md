# 八重神子

[キャラ一覧・凡例](README.md)

## 付着と例外

[TCL 個別資料](https://library.keqingmains.com/characters/electro/yae-miko)

[TCL 付着量一覧](https://library.keqingmains.com/resources/compendiums/elemental-gauges)

| 通常 | 重撃 | スキル短押し | 長押し | 爆発 | その他 |
| --- | --- | --- | --- | --- | --- |
| 1U | 1U | 1U | 1U | 1U | - |

| 攻撃 | GU | ICD | 元素 | ダメージ区分 | Snapshot |
| --- | --- | --- | --- | --- | --- |
| Skill / Sesshou Sakura | 1U | Standard | Electro | Skill | Dynamic |
| Burst | 1U | None | Electro | Burst | Dynamic |

## サイトのバフ・デバフ登録内容

[buffs.json](../../buffs.json) の分類。味方対象には本人を含む場合もある。条件と対象は天賦本文で確認する。

| ID | 由来 | 名称 | 対象 | 種類 | 計算キー | 効果・条件 |
| --- | --- | --- | --- | --- | --- | --- |
| 210 | 元素スキル | 野干役呪・殺生櫻 | 自身 | tmul | ratesk | ・近くに他の殺生櫻が存在する場合、その階位をアップさせ、上記の攻撃によるダメージをアップさせる |
| 211 | 固有天賦（突破4） | 啓蟄之祝詞 | 自身 | dmg | tsk | 八重神子の元素熟知の数値が1につき、殺生櫻によるダメージ+0.15% |
| 212 | 固有天賦 | 大祓之宣託 | 自身 | flat | fsk | 付近にいるチーム内キャラクターが超電導または星電導反応を起こした後、次の殺生櫻の落雷が強化され、与えるダメージが八重神子の攻撃力の80%分アップする |
| 213 | 命ノ星座 第1重 | 野狐供真編 | 味方 | react | 星電導, d雷 | 八重神子が超電導/星電導反応を起こす、または星電導反応ダメージを与えた後、近くにいるチーム内キャラクターの雷元素および星電導のダメージ+50%、継続時間10秒、重複して発動すると継続時間が更新される |
| 214 | 命ノ星座 第2重 | 望月之吼噦 | 味方 | em | em | さらに、殺生櫻がフィールド上に存在する時、殺生櫻の階位に応じて、八重神子およびチーム内の自身の現在フィールド上にいるキャラクターの元素熟知がそれぞれ60/90/120/200アップする |
| 215 | 命ノ星座 第4重 | 緋櫻誘雷章 | 味方 | dmg | d雷 | 殺生櫻の落雷が敵に命中すると、周囲のチーム全員の雷元素ダメージ+20%、継続時間5秒 |
| 216 | 命ノ星座 第4重 | 緋櫻誘雷章 | 自身 | dmg | tbu | さらに、八重神子の元素爆発ダメージ+100% |
| 217 | 命ノ星座 第6重 | 大殺生呪禁 | 自身 | ign | ignsk | 殺生櫻が攻撃する際、敵の防御力の60%を無視し、八重神子の与える星電導反応ダメージの会心ダメージ+200% |
| 218 | 命ノ星座 第6重 | 大殺生呪禁 | 自身 | crit | 星電導会心ダメージ | 殺生櫻が攻撃する際、敵の防御力の60%を無視し、八重神子の与える星電導反応ダメージの会心ダメージ+200% |

## KQM 攻略記事

記事内検索用の語。味方や装備への言及も含むため、本人の効果とは限らない。

- [Yae Miko Quick Guide - KQM](https://keqingmains.com/q/yae-quickguide/)　ICD、snapshot、application、RES Shred、DMG Bonus、ATK buff、EM buff、interruption resistance
- [Yae Miko Guide: The Secret Spells of Lady Kitsune - KQM](https://keqingmains.com/yae/)　ICD、snapshot、application、RES Shred、DMG Bonus、ATK buff、EM buff、interruption resistance

## [TCL 検証記録](https://library.keqingmains.com/evidence/characters/electro/yae-miko)
