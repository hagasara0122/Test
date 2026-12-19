# ディシア

[キャラ一覧・凡例](README.md)

## 付着と例外

[TCL 個別資料](https://library.keqingmains.com/characters/pyro/dehya)

[TCL 付着量一覧](https://library.keqingmains.com/resources/compendiums/elemental-gauges)

| 通常 | 重撃 | スキル短押し | 長押し | 爆発 | その他 |
| --- | --- | --- | --- | --- | --- |
| - | - | 1U | - | 1U | - |

| 攻撃 | GU | ICD | 元素 | ダメージ区分 | Snapshot |
| --- | --- | --- | --- | --- | --- |
| Skill / Indomitable Flame | 1U | None | Pyro | Skill | Snapshot |
| Skill / Ranging Flame | 1U | None | Pyro | Skill | Snapshot |
| Skill / Fiery Sanctum Field | 1U | None | Pyro | Skill | Snapshot |
| Burst / Flame-Mane's Fist | 1U | 3 hits/2.5s | Pyro | Burst | Dynamic |
| Burst / Incineration Drive | 1U | None | Pyro | Burst | Dynamic |

## サイトのバフ・デバフ登録内容

[buffs.json](../../buffs.json) の分類。味方対象には本人を含む場合もある。条件と対象は天賦本文で確認する。

| ID | 由来 | 名称 | 対象 | 種類 | 計算キー | 効果・条件 |
| --- | --- | --- | --- | --- | --- | --- |
| 310 | 命ノ星座 第1重 | 煌めく皎潔の炎 | 自身 | hp | hpP | ディシアのHP上限+20% |
| 311 | 命ノ星座 第1重 | 煌めく皎潔の炎 | 自身 | flat | fsk, fbu | またHP上限を基準に、ディシアの下記攻撃のダメージが増加する |
| 312 | 命ノ星座 第1重 | 煌めく皎潔の炎 | 自身 | flat | fsk | ・熔鉄流獄のダメージ増加量:HP上限の3.6% |
| 313 | 命ノ星座 第1重 | 煌めく皎潔の炎 | 自身 | flat | fbu | ・炎哮獅子咬のダメージ増加量:HP上限の6% |
| 314 | 命ノ星座 第2重 | 燿く清砂の利刃 | 自身 | dmg | tsk | また、フィールド上に「浄焔剣獄」領域が存在する場合、領域内フィールド上キャラクターが攻撃を受けると、「浄焔剣獄」による次の連携攻撃のダメージ+50% |
| 315 | 命ノ星座 第6重 | 黄金を裂く焔爪 | 自身 | crit | crbu | 炎哮獅子咬の会心率+10% |
| 316 | 命ノ星座 第6重 | 黄金を裂く焔爪 | 自身 | crit | cdbu | また、1回の熾炎獅子の継続時間中、熾鬣拳が敵に命中し会心を起こすと、継続時間内の炎哮獅子咬の会心ダメージ+15%、熾炎獅子の継続時間+0.5秒 |

## KQM 攻略記事

記事内検索用の語。味方や装備への言及も含むため、本人の効果とは限らない。

- [Dehya Quick Guide - KQM](https://keqingmains.com/q/dehya-quickguide/)　application、infusion、RES Shred、DMG Bonus、ATK buff、EM buff、interruption resistance
- [Dehya Guide: The Roaring Flame-Mane - KQM](https://keqingmains.com/dehya/)　ICD、snapshot、application、RES Shred、DMG Bonus、ATK buff、EM buff、interruption resistance

## [TCL 検証記録](https://library.keqingmains.com/evidence/characters/pyro/dehya)
