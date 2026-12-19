# セノ

[キャラ一覧・凡例](README.md)

## 付着と例外

[TCL 個別資料](https://library.keqingmains.com/characters/electro/cyno)

[TCL 付着量一覧](https://library.keqingmains.com/resources/compendiums/elemental-gauges)

| 通常 | 重撃 | スキル短押し | 長押し | 爆発 | その他 |
| --- | --- | --- | --- | --- | --- |
| - | - | 1U | 1U | On Cast: 1U / Converted Attacks: 1U | A1: 1U / C6: 1U |

| 攻撃 | GU | ICD | 元素 | ダメージ区分 | Snapshot |
| --- | --- | --- | --- | --- | --- |
| Skill | 1U | 0.2s | Electro | Skill | Dynamic |
| Skill / Mortuary Rite | 1U | None | Electro | Skill | Dynamic |
| Burst | 1U | Standard | Electro | — | Dynamic |

## サイトのバフ・デバフ登録内容

[buffs.json](../../buffs.json) の分類。味方対象には本人を含む場合もある。条件と対象は天賦本文で確認する。

| ID | 由来 | 名称 | 対象 | 種類 | 計算キー | 効果・条件 |
| --- | --- | --- | --- | --- | --- | --- |
| 202 | 固有天賦 | 落羽の裁決 | 自身 | dmg | tsk | この状態で秘儀・律淵渡魂を発動すると「裁定」効果が起こり、その時の秘儀・律淵渡魂の与えるダメージ+35% |
| 203 | 固有天賦 | 九弓の権能 | 自身 | flat | fna | セノの元素熟知を基準に、自身の下記攻撃のダメージが増加する |
| 204 | 固有天賦 | 九弓の権能 | 自身 | flat | fna | ・啓途誓使状態での通常攻撃のダメージが元素熟知の150%分アップする |
| 205 | 固有天賦 | 九弓の権能 | 自身 | flat | fsk | ・固有天賦「落羽の裁決」の「渡荒の雷」のダメージが元素熟知の250%分アップする |
| 206 | 固有天賦 | 九弓の権能 | 自身 | flat | fsk | ・固有天賦「落羽の裁決」の「渡荒の雷・伴星」のダメージが元素熟知の600%分アップする |
| 207 | 命ノ星座 第1重 | 立儀・俯瞰晦冥 | 味方 | em | em | 輝映・星電導:啓途誓使状態に入った時、追加で日出昇天効果を獲得し、元素熟知+200 |
| 208 | 命ノ星座 第2重 | 令儀・拝謁返霊 | 自身 | dmg | d雷 | セノの通常攻撃が敵に命中すると、雷元素ダメージ+10%、継続時間4秒 |
| 209 | 命ノ星座 第2重 | 令儀・拝謁返霊 | 味方 | react | 星電導 | また、日出昇天効果の影響を受けているキャラクターの通常攻撃と重撃が敵に命中すると、そのキャラクターによる星電導反応ダメージ+16% |

## KQM 攻略記事

記事内検索用の語。味方や装備への言及も含むため、本人の効果とは限らない。

- [Cyno Quick Guide - KQM](https://keqingmains.com/q/cyno-quickguide/)　application、infusion、RES Shred、DMG Bonus、EM buff、Attack SPD、interruption resistance
- [Cyno Guide - KQM](https://keqingmains.com/cyno/)　

## [TCL 検証記録](https://library.keqingmains.com/evidence/characters/electro/cyno)

- [Cyno A1 DMG Buff Interaction With Duskstaler Bolts](https://library.keqingmains.com/evidence/characters/electro/cyno#cyno-a1-dmg-buff-interaction-with-duskstaler-bolts)
- [Interaction Between Cyno and Beidou While In Burst](https://library.keqingmains.com/evidence/characters/electro/cyno#interaction-between-cyno-and-beidou-while-in-burst)
