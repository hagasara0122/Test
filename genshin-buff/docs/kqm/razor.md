# レザー

[キャラ一覧・凡例](README.md)

## 付着と例外

[TCL 個別資料](https://library.keqingmains.com/characters/electro/razor)

[TCL 付着量一覧](https://library.keqingmains.com/resources/compendiums/elemental-gauges)

| 通常 | 重撃 | スキル短押し | 長押し | 爆発 | その他 |
| --- | --- | --- | --- | --- | --- |
| - | - | 2U | 2U | On Cast: 2U / Additional On-Hit: 1U | C6: 1U |

| 攻撃 | GU | ICD | 元素 | ダメージ区分 | Snapshot |
| --- | --- | --- | --- | --- | --- |
| Skill / Skill (Tap) | 2U | None | Electro | Skill | Dynamic |
| Skill / Skill (Hold) | 2U | None | Electro | Skill | Dynamic |
| Burst | 2U | - | Electro | Burst | Dynamic |
| Burst / Echo | 1U | 3 hits/2.5s | Electro | Burst | Dynamic |

## サイトのバフ・デバフ登録内容

[buffs.json](../../buffs.json) の分類。味方対象には本人を含む場合もある。条件と対象は天賦本文で確認する。

| ID | 由来 | 名称 | 対象 | 種類 | 計算キー | 効果・条件 |
| --- | --- | --- | --- | --- | --- | --- |
| 267 | 固有天賦 | 魔女からの贈り物・迸る蒼雷 | 自身 | flat | fbu | また、レザーの元素爆発雷牙が強化され、雷狼によるダメージがレザーの攻撃力の70%分アップする |
| 268 | 命ノ星座 第1重 | 狼の性 | 自身 | dmg | dAll | レザーが元素オーブまたは元素粒子を獲得した8秒間、与えるダメージ+10% |
| 269 | 命ノ星座 第2重 | 制圧 | 自身 | crit | cr | HPが30%以下の敵を攻撃する時、会心率+10% |
| 270 | 命ノ星座 第4重 | 噛みつく | 敵 | defdn | defdn | 鋭い爪と蒼雷の一回押しで攻撃した時、命中した敵の防御力-15%、継続時間7秒 |
| 271 | 命ノ星座 第6重 | 天狼 | 自身 | crit | cr | 雷の印を消費した後の15秒間、レザーの会心率+10%、会心ダメージ+50% |
| 272 | 命ノ星座 第6重 | 天狼 | 自身 | crit | cd | 雷の印を消費した後の15秒間、レザーの会心率+10%、会心ダメージ+50% |
| 1086 | 元素スキル | 鋭い爪と蒼雷 | 自身 | er | er | 敵に命中すると、雷の印を1つ蓄積し、レザーの元素チャージ効率がアップする |
| 1087 | 固有天賦（突破4） | 飢餓 | 自身 | er | er | レザーの元素エネルギーが50%以下になると、元素チャージ効率+30% |

## KQM 攻略記事

記事内検索用の語。味方や装備への言及も含むため、本人の効果とは限らない。

- [Razor Quick Guide - KQM](https://keqingmains.com/q/razor-quickguide/)　snapshot、application、infusion、RES Shred、DMG Bonus、ATK buff、EM buff、Attack SPD、interruption resistance
- [Razor Guide: The Legend of Wolvendom - KQM](https://keqingmains.com/razor/)　ICD、snapshot、application、infusion、RES Shred、DMG Bonus、ATK buff

## [TCL 検証記録](https://library.keqingmains.com/evidence/characters/electro/razor)

- [Does Razor retain his Electro aura from his Q after swapping off and back on?](https://library.keqingmains.com/evidence/characters/electro/razor#does-razor-retain-his-electro-aura-from-his-q-after-swapping-off-and-back-on)
- [Cryo attacks trigger AoE Superconduct during Q](https://library.keqingmains.com/evidence/characters/electro/razor#cryo-attacks-trigger-aoe-superconduct-during-q)
- [Pyro abilities (e.g. Bennett Q) trigger AoE Overload during Q](https://library.keqingmains.com/evidence/characters/electro/razor#pyro-abilities-eg-bennett-q-trigger-aoe-overload-during-q)
