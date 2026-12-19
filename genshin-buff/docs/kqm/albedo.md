# アルベド

[キャラ一覧・凡例](README.md)

## 付着と例外

[TCL 個別資料](https://library.keqingmains.com/characters/geo/albedo)

[TCL 付着量一覧](https://library.keqingmains.com/resources/compendiums/elemental-gauges)

| 通常 | 重撃 | スキル短押し | 長押し | 爆発 | その他 |
| --- | --- | --- | --- | --- | --- |
| - | - | On Cast: 1U / Transient Blossom: 1U | - | On Cast: 1U / Fatal Blossom: 1U | - |

| 攻撃 | GU | ICD | 元素 | ダメージ区分 | Snapshot |
| --- | --- | --- | --- | --- | --- |
| Skill / Solar Isotoma | 1U | None | Geo | Skill | Snapshot |
| Skill / Transient Blossom | 1U | Standard | Geo | Skill | Snapshot |
| Burst / Burst Cast | 1U | None | Geo | Burst | Snapshot |
| Burst / Fatal Blossom | 1U | Standard | Geo | Burst | Snapshot |

## サイトのバフ・デバフ登録内容

[buffs.json](../../buffs.json) の分類。味方対象には本人を含む場合もある。条件と対象は天賦本文で確認する。

| ID | 由来 | 名称 | 対象 | 種類 | 計算キー | 効果・条件 |
| --- | --- | --- | --- | --- | --- | --- |
| 416 | 固有天賦 | 白亜色の気迫 | 自身 | dmg | tsk | 元素スキル創生術・擬似陽華において、陽華が生成する刹那の花がHP50%未満の敵に対して与えるダメージ+25% |
| 417 | 固有天賦 | 白亜色の気迫 | 自身 | flat | fsk | また、フィールド上にアルベド自身が創造した銀華が存在する場合、今回の与えるダメージがアルベドの防御力の240%分アップする |
| 418 | 固有天賦 | ホムンクルスの天智 | 味方 | em | em | 誕生式・大地の潮を発動した時、周囲のチーム全員の元素熟知を+125、継続時間10秒 |
| 419 | 固有天賦 | 魔女からの贈り物・白芒の書 | 味方 | dmg | tna, tca, tpl, tsk, tbu | ・陽華を創造した後の20秒間、周囲のチーム全員の通常攻撃、重撃、落下攻撃、元素スキル、元素爆発ダメージが、アルベドの防御力を基準にアップする |
| 420 | 固有天賦 | 魔女からの贈り物・白芒の書 | 味方 | dmg | tna, tca, tpl, tsk, tbu | 防御力1000毎にダメージ+4% |
| 421 | 固有天賦 | 魔女からの贈り物・白芒の書 | 味方 | dmg | tna, tca, tpl, tsk, tbu | ・銀華を創造した後の20秒間、周囲のチーム内魔導キャラクターの通常攻撃、重撃、落下攻撃、元素スキル、元素爆発ダメージが、アルベドの防御力を基準にアップする |
| 422 | 固有天賦 | 魔女からの贈り物・白芒の書 | 味方 | dmg | tna, tca, tpl, tsk, tbu | 防御力1000毎にダメージ+10% |
| 423 | 命ノ星座 第1重 | エデンの花 | 自身 | def | defP | また、アルベドが元素スキル創生術・擬似陽華を発動した後の20秒間、自身の防御力+50% |
| 424 | 命ノ星座 第2重 | 顕生の宇宙 | 自身 | flat | fbu | この時、消費された数によって、誕生式・大地の潮の爆発ダメージと生滅の花のダメージがアップする |
| 425 | 命ノ星座 第2重 | 顕生の宇宙 | 自身 | flat | fbu | ・生滅カウントは1スタックごとに、アルベドの防御力の30%分ダメージをアップする |
| 426 | 命ノ星座 第2重 | 顕生の宇宙 | 味方 | em | em | 固有天賦「ホムンクルスの天智」解放後、さらに周囲のチーム全員の元素熟知+125、継続時間10秒 |
| 427 | 命ノ星座 第4重 | 聖なる堕落 | 味方 | dmg | tpl | 陽華のエリア内にいるチーム内フィールド上キャラクターの落下攻撃ダメージ+30% |
| 428 | 命ノ星座 第4重 | 聖なる堕落 | 味方 | dmg | tpl | さらに、その後3秒間、該当キャラクターの落下攻撃による着地衝撃ダメージ+30% |
| 429 | 命ノ星座 第6重 | 無垢なる土 | 味方 | dmg | dAll | 陽華のエリア内にいるチーム内フィールド上キャラクターが、結晶反応で生成されたシールド状態にある時、または陽華のエリア内に月籠が存在する時、与えるダメージ+17% |
| 430 | 命ノ星座 第6重 | 無垢なる土 | 自身 | flat | fsk | その後の20秒間、生滅の花の与えるダメージがアルベドの防御力の250%分アップする |

## KQM 攻略記事

記事内検索用の語。味方や装備への言及も含むため、本人の効果とは限らない。

- [Albedo Quick Guide - KQM](https://keqingmains.com/q/albedo-quickguide/)　snapshot、application、RES Shred、DMG Bonus、Additive Base DMG、EM buff
- [Albedo Guide: In-the-Field Research - KQM](https://keqingmains.com/albedo/)　snapshot、application、RES Shred、ATK buff、EM buff、interruption resistance

## [TCL 検証記録](https://library.keqingmains.com/evidence/characters/geo/albedo)

- [Dimensions of Albedo’s Elemental Skill AoE](https://library.keqingmains.com/evidence/characters/geo/albedo#dimensions-of-albedos-elemental-skill-aoe)
- [Albedo's Elemental Skill Snapshots](https://library.keqingmains.com/evidence/characters/geo/albedo#albedos-elemental-skill-snapshots)
- [Albedo's Elemental Skill Triggering is Pepega](https://library.keqingmains.com/evidence/characters/geo/albedo#albedos-elemental-skill-triggering-is-pepega)
- [Albedo's Fatal Blossoms Snapshots when his E is cast, not his Q](https://library.keqingmains.com/evidence/characters/geo/albedo#albedos-fatal-blossoms-snapshots-when-his-e-is-cast-not-his-q)
- [Albedo A4 Triggers During Q Animation](https://library.keqingmains.com/evidence/characters/geo/albedo#albedo-a4-triggers-during-q-animation)
- [Albedo Cinnabar Spindle Buffs Both Hits of E N1 Combo](https://library.keqingmains.com/evidence/characters/geo/albedo#albedo-cinnabar-spindle-buffs-both-hits-of-e-n1-combo)
