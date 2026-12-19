# モナ

[キャラ一覧・凡例](README.md)

## 付着と例外

スキル短押しの発動時には水付着なし。虚影は発動時の能力を固定し、継続攻撃の付着は標準ICDに従う。

[TCL 個別資料](https://library.keqingmains.com/characters/hydro/mona)

[TCL 付着量一覧](https://library.keqingmains.com/resources/compendiums/elemental-gauges)

| 通常 | 重撃 | スキル短押し | 長押し | 爆発 | その他 |
| --- | --- | --- | --- | --- | --- |
| 1U | 1U | DoT: 1U / Explosion: 1U | - | On Cast: 1U / On Pop: 2U | Dash: 1U |

| 攻撃 | GU | ICD | 元素 | ダメージ区分 | Snapshot |
| --- | --- | --- | --- | --- | --- |
| Normal Attacks / 1-Hit | 1U | — | — | — | — |
| Normal Attacks / 2-Hit | 1U | — | — | — | — |
| Normal Attacks / 3-Hit | 1U | — | — | — | — |
| Normal Attacks / 4-Hit | 1U | — | — | — | — |
| Normal Attacks / Charged Attack | 1U | — | — | — | — |
| Normal Attacks / Plunge DMG | 1U | — | — | — | — |
| Normal Attacks / Low Plunge DMG | 1U | — | — | — | — |
| Normal Attacks / High Plunge DMG | 1U | — | — | — | — |
| Skill / DoT | 1U | Standard | Hydro | Skill | Snapshot |
| Skill / Explosion | 1U | None | Hydro | Skill | Snapshot |
| Alternative Sprint | — | Standard | — | — | — |
| Burst / Bubble | — | Standard* | Hydro | Burst | Dynamic |
| Burst / Omen | — | Standard* | Hydro | Burst | Dynamic |

## サイトのバフ・デバフ登録内容

[buffs.json](../../buffs.json) の分類。味方対象には本人を含む場合もある。条件と対象は天賦本文で確認する。

| ID | 由来 | 名称 | 対象 | 種類 | 計算キー | 効果・条件 |
| --- | --- | --- | --- | --- | --- | --- |
| 680 | 固有天賦（突破4） | 「運命の流れに任せましょう！」 | 自身 | dmg | d水 | モナの与える水元素ダメージが増加する |
| 681 | 固有天賦 | 魔女からの贈り物・星座の始まり | 味方 | react | rxVap | 消費した「水星天の輝き」が1層につき、今回の蒸発反応によるダメージ+5% |
| 682 | 命ノ星座 第1重 | 沈没の預言 | 味方 | react | 感電 | ・感電反応ダメージ+15%、月感電反応ダメージ+15%、蒸発反応ダメージ+15%、水元素の拡散反応によるダメージ+15%、月結晶反応によるダメージ+15% |
| 683 | 命ノ星座 第1重 | 沈没の預言 | 味方 | react | 月感電 | ・感電反応ダメージ+15%、月感電反応ダメージ+15%、蒸発反応ダメージ+15%、水元素の拡散反応によるダメージ+15%、月結晶反応によるダメージ+15% |
| 684 | 命ノ星座 第1重 | 沈没の預言 | 味方 | react | rxVap | ・感電反応ダメージ+15%、月感電反応ダメージ+15%、蒸発反応ダメージ+15%、水元素の拡散反応によるダメージ+15%、月結晶反応によるダメージ+15% |
| 685 | 命ノ星座 第1重 | 沈没の預言 | 味方 | react | 拡散ダメージバフ | ・感電反応ダメージ+15%、月感電反応ダメージ+15%、蒸発反応ダメージ+15%、水元素の拡散反応によるダメージ+15%、月結晶反応によるダメージ+15% |
| 686 | 命ノ星座 第1重 | 沈没の預言 | 味方 | react | 月結晶 | ・感電反応ダメージ+15%、月感電反応ダメージ+15%、蒸発反応ダメージ+15%、水元素の拡散反応によるダメージ+15%、月結晶反応によるダメージ+15% |
| 687 | 命ノ星座 第2重 | 星月の連珠 | 味方 | em | em | モナの重撃が敵に命中すると、周囲のチーム全員の元素熟知+80、継続時間12秒 |
| 688 | 命ノ星座 第4重 | 絶滅の預言 | 味方 | crit | cr | チーム内キャラクターが星異状態の敵を攻撃する時、会心率+15% |
| 689 | 命ノ星座 第4重 | 絶滅の預言 | 味方 | crit | cd | チーム内魔導キャラクターが星異状態の敵を攻撃する時、会心ダメージ+15% |
| 690 | 命ノ星座 第6重 | 災厄の修辞 | 自身 | dmg | tca | モナがフィールド上にいて虚実流動状態にあるとき、または近くに星異状態の敵がいるとき、1秒毎にモナの次の重撃ダメージ+60% |
| 691 | 命ノ星座 第6重 | 災厄の修辞 | 自身 | mult | mulca | さらに、星異状態の敵に対して、モナが与える重撃ダメージが通常の200%となる |
| 1100 | 元素爆発 | 星命定軌 | 味方 | dmg | dAll | ・星異状態を与えられ、次に受けるダメージがアップする |
| 1101 | 元素爆発 | 星命定軌 | 味方 | dmg | dAll | 星異状態継続中、受けるダメージがアップする |

## KQM 攻略記事

記事内検索用の語。味方や装備への言及も含むため、本人の効果とは限らない。

- [Mona Quick Guide - KQM](https://keqingmains.com/q/mona-quickguide/)　ICD、snapshot、application、RES Shred、DMG Bonus、ATK buff、EM buff
- [Mona Guide: The Astrological Handbook to the Enigmatic Astrologer - KQM](https://keqingmains.com/mona/)　ICD、snapshot、application、DMG Bonus、ATK buff

## [TCL 検証記録](https://library.keqingmains.com/evidence/characters/hydro/mona)

- [How many Elemental Particles does Mona’s Elemental Skill Generate?](https://library.keqingmains.com/evidence/characters/hydro/mona#how-many-elemental-particles-does-monas-elemental-skill-generate)
- [Is Mona’s Elemental Burst DMG determined at the time of Initial cast or at the time of ‘Bubble Burst’?](https://library.keqingmains.com/evidence/characters/hydro/mona#is-monas-elemental-burst-dmg-determined-at-the-time-of-initial-cast-or-at-the-time-of-bubble-burst)
- [Is the Omen Damage Buff included in Mona’s Elemental Q Burst DMG?](https://library.keqingmains.com/evidence/characters/hydro/mona#is-the-omen-damage-buff-included-in-monas-elemental-q-burst-dmg)
- [Mona C1 Snapshot](https://library.keqingmains.com/evidence/characters/hydro/mona#mona-c1-snapshot)
- [Mona Omen and C1 Buff Mechanics](https://library.keqingmains.com/evidence/characters/hydro/mona#mona-omen-and-c1-buff-mechanics)
- [Can Mona’s 2nd Constellation Allow You to Trigger Vaporize on a Pyro Inflicted Target Twice?](https://library.keqingmains.com/evidence/characters/hydro/mona#can-monas-2nd-constellation-allow-you-to-trigger-vaporize-on-a-pyro-inflicted-target-twice)
- [C2 Mona Aura for Xiangling](https://library.keqingmains.com/evidence/characters/hydro/mona#c2-mona-aura-for-xiangling)
