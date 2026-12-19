# ディルック

[キャラ一覧・凡例](README.md)

## 付着と例外

[TCL 個別資料](https://library.keqingmains.com/characters/pyro/diluc)

[TCL 付着量一覧](https://library.keqingmains.com/resources/compendiums/elemental-gauges)

| 通常 | 重撃 | スキル短押し | 長押し | 爆発 | その他 |
| --- | --- | --- | --- | --- | --- |
| - | - | 1U | - | Initial Hit: 2U / DoT: 2U / Explosion: 2U / Infused Attacks: 1U | - |

| 攻撃 | GU | ICD | 元素 | ダメージ区分 | Snapshot |
| --- | --- | --- | --- | --- | --- |
| Skill / Skill (1-Hit) | 1U | None | Pyro | Skill | Dynamic |
| Skill / Skill (2-Hit) | 1U | None | Pyro | Skill | Dynamic |
| Skill / Skill (3-Hit) | 1U | None | Pyro | Skill | Dynamic |
| Burst / Slashing DMG | 2U | 5 hits/5s* | Pyro | Burst | Dynamic |
| Burst / DoT DMG | 2U | 5 hits/5s* | Pyro | Burst | Snapshot |
| Burst / Explosion DMG | 2U | 5 hits/5s* | Pyro | Burst | Snapshot |

## サイトのバフ・デバフ登録内容

[buffs.json](../../buffs.json) の分類。味方対象には本人を含む場合もある。条件と対象は天賦本文で確認する。

| ID | 由来 | 名称 | 対象 | 種類 | 計算キー | 効果・条件 |
| --- | --- | --- | --- | --- | --- | --- |
| 336 | 固有天賦（突破4） | 溶融の翼 | 自身 | dmg | d炎 | 黎明による炎元素付与状態の継続時間+4秒、さらに効果継続中にディルックの与える炎元素ダメージ+20% |
| 337 | 命ノ星座 第1重 | 罪の裁断 | 自身 | dmg | dAll | HPが50%を超えている敵に対して、ディルックの与えるダメージ+15% |
| 338 | 命ノ星座 第2重 | 灼熱余燼 | 自身 | atk | atkP | ディルックがダメージを受けると、攻撃力+10%、攻撃速度+5%、継続時間10秒 |
| 339 | 命ノ星座 第4重 | 流火焼灼 | 自身 | dmg | tsk | 逆焔の刃発動2秒後、次の逆焔の刃のダメージ+40%、継続時間2秒 |
| 340 | 命ノ星座 第6重 | 闇を清算する炎の剣 | 自身 | dmg | tna | 逆焔の刃発動後、6秒以内の2回の通常攻撃の攻撃速度+30%、攻撃ダメージ+30% |

## KQM 攻略記事

記事内検索用の語。味方や装備への言及も含むため、本人の効果とは限らない。

- [Diluc Quick Guide - KQM](https://keqingmains.com/q/diluc-quickguide/)　ICD、application、infusion、RES Shred、DMG Bonus、EM buff
- [Diluc Guide: The Dark Side of Dawn - KQM](https://keqingmains.com/diluc/)　ICD、application、infusion、DMG Bonus

## [TCL 検証記録](https://library.keqingmains.com/evidence/characters/pyro/diluc)

- [Diluc Burst ICD](https://library.keqingmains.com/evidence/characters/pyro/diluc#diluc-burst-icd)
- [Diluc C2 Triggers While Shielded](https://library.keqingmains.com/evidence/characters/pyro/diluc#diluc-c2-triggers-while-shielded)
