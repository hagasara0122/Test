# スクロース

[キャラ一覧・凡例](README.md)

## 付着と例外

[TCL 個別資料](https://library.keqingmains.com/characters/anemo/sucrose)

[TCL 付着量一覧](https://library.keqingmains.com/resources/compendiums/elemental-gauges)

| 通常 | 重撃 | スキル短押し | 長押し | 爆発 | その他 |
| --- | --- | --- | --- | --- | --- |
| 1U | 1U | 1U | - | DoT: 1U / Elemental Absorption: 1U | - |

| 攻撃 | GU | ICD | 元素 | ダメージ区分 | Snapshot |
| --- | --- | --- | --- | --- | --- |
| Normal Attacks | 1GU | — | — | — | — |
| Normal Attacks / Charged Attack | 1GU | — | — | — | — |
| Normal Attacks / Plunge DMG | 1GU | — | — | — | — |
| Normal Attacks / Low Plunge DMG | 1GU | — | — | — | — |
| Normal Attacks / High Plunge DMG | 1GU | — | — | — | — |
| Skill | 1U | None | — | — | — |
| Burst / DoT | 1U | None | — | — | Snapshot |
| Burst / Additional Elemental DMG | 1U | None | — | — | Snapshot |

## サイトのバフ・デバフ登録内容

[buffs.json](../../buffs.json) の分類。味方対象には本人を含む場合もある。条件と対象は天賦本文で確認する。

| ID | 由来 | 名称 | 対象 | 種類 | 計算キー | 効果・条件 |
| --- | --- | --- | --- | --- | --- | --- |
| 90 | 固有天賦（突破1） | 触媒置換術 | 味方 | em | em | スクロースが拡散または星拡散反応を起こした時、該当元素のチームメンバー全員(スクロース自身を除く)の元素熟知+50、継続時間8秒 |
| 91 | 固有天賦（突破4） | 小さな恵風 | 味方 | em | em | 風霊作成・六三〇八又は禁・風霊作成・七五同構弐型が敵に命中した時、スクロースの元素熟知の20%を基準に、チーム全員(スクロース自身を除く)の元素熟知を強化する、継続時間8秒 |
| 92 | 固有天賦 | 魔女からの贈り物・七循環の理 | 味方 | dmg | tna, tca, tpl, tsk, tbu | ・小型風霊を召喚した後の15秒間、付近にいるチーム内キャラクターの通常攻撃、重撃、落下攻撃、元素スキル、元素爆発ダメージ+5.71428% |
| 93 | 固有天賦 | 魔女からの贈り物・七循環の理 | 味方 | dmg | tna, tca, tpl, tsk, tbu | ・大型風霊を召喚した後の20秒間、付近にいるチーム内魔導キャラクターの通常攻撃、重撃、落下攻撃、元素スキル、元素爆発ダメージ+7.14285% |
| 94 | 命ノ星座 第6重 | 混合熵増論 | 味方 | dmg | d炎, d水, d雷, d氷 | 禁・風霊作成・七五同構弐型に元素変化が起きた時、スキル継続中のチーム全員の該当元素ダメージ+20% |
| 95 | 命ノ星座 第6重 | 混合熵増論 | 味方 | dmg | d炎, d水, d雷, d氷 | さらに、付近にいるチーム内魔導キャラクターの該当元素ダメージが追加で8.57142%アップする |

## KQM 攻略記事

記事内検索用の語。味方や装備への言及も含むため、本人の効果とは限らない。

- [Sucrose Quick Guide - KQM](https://keqingmains.com/q/sucrose-quickguide/)　ICD、application、infusion、RES Shred、DMG Bonus、ATK buff、EM buff
- [Sucrose Guide: Harmless Sweetie - KQM](https://keqingmains.com/sucrose/)　ICD、snapshot、application、infusion、RES Shred、DMG Bonus、ATK buff、EM buff、interruption resistance

## [TCL 検証記録](https://library.keqingmains.com/evidence/characters/anemo/sucrose)

- [Can Sucrose's Normal Attacks (and by extension, Swirl reactions) trigger Fischl's Undone Be Thy Sinful Hex?](https://library.keqingmains.com/evidence/characters/anemo/sucrose#can-sucroses-normal-attacks-and-by-extension-swirl-reactions-trigger-fischls-undone-be-thy-sinful-hex)
- [Sucrose Skill And Freeze-Petrify-Omen Interaction](https://library.keqingmains.com/evidence/characters/anemo/sucrose#sucrose-skill-and-freeze-petrify-omen-interaction)
- [Sucrose passives off-field triggering](https://library.keqingmains.com/evidence/characters/anemo/sucrose#sucrose-passives-off-field-triggering)
- [A1 Triggers on Chain Reaction Swirls](https://library.keqingmains.com/evidence/characters/anemo/sucrose#a1-triggers-on-chain-reaction-swirls)
- [Swirls Caused By Absorbed Element in Burst Can Trigger A1](https://library.keqingmains.com/evidence/characters/anemo/sucrose#swirls-caused-by-absorbed-element-in-burst-can-trigger-a1)
- [Sucrose A4 snapshots EM value](https://library.keqingmains.com/evidence/characters/anemo/sucrose#sucrose-a4-snapshots-em-value)
- [Sucrose C6 Buff Timer](https://library.keqingmains.com/evidence/characters/anemo/sucrose#sucrose-c6-buff-timer)
- [Sucrose A4 EM sharing does not benefit from Albedo's A4 EM sharing if Sucrose triggers hers before Albedo triggers his.](https://library.keqingmains.com/evidence/characters/anemo/sucrose#sucrose-a4-em-sharing-does-not-benefit-from-albedos-a4-em-sharing-if-sucrose-triggers-hers-before-albedo-triggers-his)
- [Sucrose Freeze and Petrify Burst Interaction](https://library.keqingmains.com/evidence/characters/anemo/sucrose#sucrose-freeze-and-petrify-burst-interaction)
- [Kazuha And Sucrose Interaction](https://library.keqingmains.com/evidence/characters/anemo/sucrose#kazuha-and-sucrose-interaction)
