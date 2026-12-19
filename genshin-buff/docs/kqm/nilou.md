# ニィロウ

[キャラ一覧・凡例](README.md)

## 付着と例外

[TCL 個別資料](https://library.keqingmains.com/characters/hydro/nilou)

[TCL 付着量一覧](https://library.keqingmains.com/resources/compendiums/elemental-gauges)

| 通常 | 重撃 | スキル短押し | 長押し | 爆発 | その他 |
| --- | --- | --- | --- | --- | --- |
| - | - | On Cast: 1U / Sword Dance: 1U / Whirling Steps: 1U | - | On Cast: 1U / Lingering Aeon: 1U | - |

| 攻撃 | GU | ICD | 元素 | ダメージ区分 | Snapshot |
| --- | --- | --- | --- | --- | --- |
| Skill / Pirouette | 1U | 3-hit / 2.5s | Hydro | Skill | Dynamic |
| Skill / Sword Dance (Lunar Prayer) | 1U | 3-hit / 2.5s | Hydro | Skill | Dynamic |
| Skill / Whirling Steps (Tranquility Aura) | 1U | Whirling Steps: 3-hit / 2.5s / Tranquility Aura: 4-hit / 1.9s | Hydro | Skill | Dynamic |
| Burst | 1U | None | Hydro | Burst | Dynamic |
| Burst / Lingering Aeon | 1U | None | Hydro | Burst | Dynamic |

## サイトのバフ・デバフ登録内容

[buffs.json](../../buffs.json) の分類。味方対象には本人を含む場合もある。条件と対象は天賦本文で確認する。

| ID | 由来 | 名称 | 対象 | 種類 | 計算キー | 効果・条件 |
| --- | --- | --- | --- | --- | --- | --- |
| 661 | 固有天賦（突破1） | 落花廻旋の庭 | 味方 | em | em | 金盃の豊穣状態のキャラクターが草元素の攻撃を受けた後、周囲のチーム全員の元素熟知+100、継続時間10秒 |
| 662 | 固有天賦（突破4） | 軽やかに舞う永世の夢 | 味方 | react | 開花 | ニィロウのHP上限が30000を超えている時、その上限が1000超えるごとに「金盃の豊穣」状態のキャラクターが起こした豊穣の核によるダメージ+9% |
| 663 | 命ノ星座 第1重 | 却月の舞踊 | 自身 | dmg | tsk | ・水月によるダメージ+65% |
| 664 | 命ノ星座 第2重 | 星天の花雨 | 敵 | res | rd水 | 「金盃の豊穣」状態のキャラクターが敵に水元素ダメージを与えた後、その敵の水元素耐性-35%、継続時間10秒 |
| 665 | 命ノ星座 第2重 | 星天の花雨 | 敵 | res | rd草 | 敵に開花反応、または月開花反応によるダメージを与えた後、その敵の草元素耐性-35%、継続時間10秒 |
| 666 | 命ノ星座 第4重 | 清漣の音節 | 自身 | dmg | tbu | 同時に浮蓮のダンス・遠夢聆泉によるダメージ+50%、継続時間8秒 |
| 667 | 命ノ星座 第6重 | 霜絶の弦歌 | 自身 | crit | cr | HP上限1000ごとにニィロウの会心率+0.6%、会心ダメージ+1.2% |
| 668 | 命ノ星座 第6重 | 霜絶の弦歌 | 自身 | crit | cd | HP上限1000ごとにニィロウの会心率+0.6%、会心ダメージ+1.2% |

## KQM 攻略記事

記事内検索用の語。味方や装備への言及も含むため、本人の効果とは限らない。

- [Nilou Quick Guide - KQM](https://keqingmains.com/q/nilou-quickguide/)　ICD、application、infusion、RES Shred、DMG Bonus、Additive Base DMG、EM buff、interruption resistance
- [Nilou Guide: Dance of Lotuslight - KQM](https://keqingmains.com/nilou/)　ICD、application、infusion、RES Shred、DMG Bonus、EM buff、interruption resistance

## [TCL 検証記録](https://library.keqingmains.com/evidence/characters/hydro/nilou)

- [Nilou Skill CD and Infusion CD](https://library.keqingmains.com/evidence/characters/hydro/nilou#nilou-skill-cd-and-infusion-cd)
- [Nilou Tranquility Aura Counts as 0 DMG Hit](https://library.keqingmains.com/evidence/characters/hydro/nilou#nilou-tranquility-aura-counts-as-0-dmg-hit)
- [Tranquility Aura 0 DMG Hit Is Not Skill DMG](https://library.keqingmains.com/evidence/characters/hydro/nilou#tranquility-aura-0-dmg-hit-is-not-skill-dmg)
- [Nilou A1 Triggers Even When Shielded](https://library.keqingmains.com/evidence/characters/hydro/nilou#nilou-a1-triggers-even-when-shielded)
- [Nilou A4 Bloom Bonus DMG% Type](https://library.keqingmains.com/evidence/characters/hydro/nilou#nilou-a4-bloom-bonus-dmg-type)
- [Nilou C4 Trick to Buff Q DMG](https://library.keqingmains.com/evidence/characters/hydro/nilou#nilou-c4-trick-to-buff-q-dmg)
- [Nilou Skill NAs Triggering Beidou, Xingqiu](https://library.keqingmains.com/evidence/characters/hydro/nilou#nilou-skill-nas-triggering-beidou-xingqiu)
