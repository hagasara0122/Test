# 珊瑚宮心海

[キャラ一覧・凡例](README.md)

## 付着と例外

[TCL 個別資料](https://library.keqingmains.com/characters/hydro/sangonomiya-kokomi)

[TCL 付着量一覧](https://library.keqingmains.com/resources/compendiums/elemental-gauges)

| 通常 | 重撃 | スキル短押し | 長押し | 爆発 | その他 |
| --- | --- | --- | --- | --- | --- |
| 1U | 1U | 1U | - | Initial Cast: 2U | C1: 1U |

| 攻撃 | GU | ICD | 元素 | ダメージ区分 | Snapshot |
| --- | --- | --- | --- | --- | --- |
| Normal Attacks / 1-Hit | 1U | — | — | — | — |
| Normal Attacks / 2-Hit | 1U | — | — | — | — |
| Normal Attacks / 3-Hit | 1U | — | — | — | — |
| Normal Attacks / Charged Attack DMG | 1U | — | — | — | — |
| Normal Attacks / Low Plunge DMG | 1U | — | — | — | — |
| Normal Attacks / High Plunge DMG | 1U | — | — | — | — |
| Skill | 1U | None | Hydro | Skill | Snapshot |
| Burst | 2U | None | Hydro | Burst | Dynamic |

## サイトのバフ・デバフ登録内容

[buffs.json](../../buffs.json) の分類。味方対象には本人を含む場合もある。条件と対象は天賦本文で確認する。

| ID | 由来 | 名称 | 対象 | 種類 | 計算キー | 効果・条件 |
| --- | --- | --- | --- | --- | --- | --- |
| 676 | 元素爆発 | 海人の羽衣 | 自身 | flat | fna, fca, fsk | ・珊瑚宮心海の通常攻撃、重撃、及び元素スキルの「化海月」によるダメージをアップさせる |
| 677 | 固有天賦（突破4） | 真珠の御唄 | 自身 | flat | fna, fca | 海人の羽衣の儀来羽衣状態にある時、珊瑚宮心海のHP上限を基準にアップする通常攻撃と重撃のダメージがさらに増えるようになる |
| 678 | 固有天賦 | 余すことなき策略 | 自身 | crit | cr | 珊瑚宮心海の与える治療効果+25%、会心率-100% |
| 679 | 命ノ星座 第6重 | 珊瑚一心 | 自身 | dmg | d水 | 海人の羽衣による儀来羽衣状態の時、珊瑚宮心海の通常攻撃または重撃でHP80%以上のキャラクターに治療を行うと、水元素ダメージ+40%、継続時間4秒 |
| 1099 | 固有天賦 | 余すことなき策略 | 自身 | heal | heal | 珊瑚宮心海の与える治療効果+25%、会心率-100% |

## KQM 攻略記事

記事内検索用の語。味方や装備への言及も含むため、本人の効果とは限らない。

- [Kokomi Quick Guide - KQM](https://keqingmains.com/q/kokomi-quickguide/)　ICD、snapshot、application、RES Shred、DMG Bonus、ATK buff、EM buff、Attack SPD、interruption resistance
- [Kokomi Guide: Pearl of Wisdom - KQM](https://keqingmains.com/kokomi/)　ICD、application、infusion、DMG Bonus、ATK buff、Attack SPD

## [TCL 検証記録](https://library.keqingmains.com/evidence/characters/hydro/sangonomiya-kokomi)

- [Kokomi Skill triggers artifact effects even when interrupted](https://library.keqingmains.com/evidence/characters/hydro/sangonomiya-kokomi#kokomi-skill-triggers-artifact-effects-even-when-interrupted)
- [Snapshot Burst DMG Bonus onto Bake-Kurage by switching](https://library.keqingmains.com/evidence/characters/hydro/sangonomiya-kokomi#snapshot-burst-dmg-bonus-onto-bake-kurage-by-switching)
- [Kokomi Q Does Not Resnapshot](https://library.keqingmains.com/evidence/characters/hydro/sangonomiya-kokomi#kokomi-q-does-not-resnapshot)
