# クレー

[キャラ一覧・凡例](README.md)

## 付着と例外

[TCL 個別資料](https://library.keqingmains.com/characters/pyro/klee)

[TCL 付着量一覧](https://library.keqingmains.com/resources/compendiums/elemental-gauges)

| 通常 | 重撃 | スキル短押し | 長押し | 爆発 | その他 |
| --- | --- | --- | --- | --- | --- |
| 1U | 1U | Big Bomb: 1st & 2nd Hit:1U / 3rd Hit:2U / Cluster Mines: 1U | - | 1U | C4: 2U |

| 攻撃 | GU | ICD | 元素 | ダメージ区分 | Snapshot |
| --- | --- | --- | --- | --- | --- |
| Normal Attacks / 1-Hit | 1U | — | — | — | — |
| Normal Attacks / 2-Hit | 1U | — | — | — | — |
| Normal Attacks / 3-Hit | 1U | — | — | — | — |
| Normal Attacks / CA | 1U | 0.5s | — | — | — |
| Skill / Bounce DMG | 1U (1st & 2nd) / 2U (3rd) | Standard | Pyro | Skill | Snapshots |
| Skill / Mine DMG | 1U | Note | Pyro | Skill | Snapshots |
| Burst | 1U | Standard | Pyro | Burst | Snapshots |
| C1 / Chained Reactions | 1U | Standard (shared with Burst) | Pyro | Elemental Burst | — |
| C4 / Sparkly Explosion | 2U | None | — | — | — |

## サイトのバフ・デバフ登録内容

[buffs.json](../../buffs.json) の分類。味方対象には本人を含む場合もある。条件と対象は天賦本文で確認する。

| ID | 由来 | 名称 | 対象 | 種類 | 計算キー | 効果・条件 |
| --- | --- | --- | --- | --- | --- | --- |
| 329 | 固有天賦（突破1） | こんこんプレゼント | 自身 | dmg | tca | 爆裂花火を持っている状態でクレーが重撃を行うと、爆裂花火を1つ消費して、スタミナを消費しないダメージ+50%の特殊な重撃、「ポンポン轟撃」を発動する |
| 330 | 固有天賦 | 魔女からの贈り物・火花の魔法 | 自身 | mult | mulca | クレーが「ドッカン勲章」を1/2/3枚有する時、特殊重撃「ポンポン轟撃」は本来の115%/130%/150%分のダメージを与える |
| 331 | 命ノ星座 第1重 | ゴロゴロコンボ | 自身 | atk | atkP | 上記効果発動後の12秒間、クレーの攻撃力+60% |
| 332 | 命ノ星座 第2重 | 弾丸の破片 | 敵 | defdn | defdn | クレーの元素スキルが敵に命中した時、敵の防御力-23%、継続時間10秒 |
| 333 | 命ノ星座 第4重 | 一触即発 | 自身 | dmg | 一触即発・固有ダメージバフ | 上記効果発動時にクレーがフィールド上にいる場合、与えるダメージが100%アップする |
| 334 | 命ノ星座 第6重 | 火力全開 | 味方 | dmg | d炎 | ドッカン花火発動後の25秒間、チーム全員(クレー自身を除く)の炎元素ダメージ+10%、クレーの炎元素ダメージ+50% |
| 335 | 命ノ星座 第6重 | 火力全開 | 自身 | dmg | d炎 | ドッカン花火発動後の25秒間、チーム全員(クレー自身を除く)の炎元素ダメージ+10%、クレーの炎元素ダメージ+50% |

## KQM 攻略記事

記事内検索用の語。味方や装備への言及も含むため、本人の効果とは限らない。

- [Klee Quick Guide - KQM](https://keqingmains.com/q/klee-quickguide/)　ICD、snapshot、application、RES Shred、DMG Bonus、ATK buff、EM buff、interruption resistance
- [Klee Guide: Fleeing Sunlight - KQM](https://keqingmains.com/klee/)　ICD、snapshot、application、infusion、RES Shred、DMG Bonus、ATK buff、EM buff、interruption resistance

## [TCL 検証記録](https://library.keqingmains.com/evidence/characters/pyro/klee)

- [Klee Mine ICD](https://library.keqingmains.com/evidence/characters/pyro/klee#klee-mine-icd)
- [Klee Mines ICD Update](https://library.keqingmains.com/evidence/characters/pyro/klee#klee-mines-icd-update)
- [Klee Skill Gauge](https://library.keqingmains.com/evidence/characters/pyro/klee#klee-skill-gauge)
- [Klee Interaction with Skill Related Passives When Doing Skill Burst Cancel](https://library.keqingmains.com/evidence/characters/pyro/klee#klee-interaction-with-skill-related-passives-when-doing-skill-burst-cancel)
- [Klee’s Q is snapshotted on Cast](https://library.keqingmains.com/evidence/characters/pyro/klee#klees-q-is-snapshotted-on-cast)
- [How does 2 set Noblesse Oblige interact with C1 Klee?](https://library.keqingmains.com/evidence/characters/pyro/klee#how-does-2-set-noblesse-oblige-interact-with-c1-klee)
