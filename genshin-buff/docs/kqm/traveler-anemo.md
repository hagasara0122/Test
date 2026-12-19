# 旅人・風

[キャラ一覧・凡例](README.md)

## 付着と例外

[TCL 個別資料](https://library.keqingmains.com/characters/anemo/traveler-anemo)

[TCL 付着量一覧](https://library.keqingmains.com/resources/compendiums/elemental-gauges)

| 通常 | 重撃 | スキル短押し | 長押し | 爆発 | その他 |
| --- | --- | --- | --- | --- | --- |
| Sitting Wind (A1): 1U | - | 1U | 1U | Cast: 1U / Elemental Absorption: 2U | - |

| 攻撃 | GU | ICD | 元素 | ダメージ区分 | Snapshot |
| --- | --- | --- | --- | --- | --- |
| Skill / Tap | 1U | Standard | Anemo | Skill | - |
| Skill / Hold | 1U | Standard | Anemo | Skill | Dynamic |
| Skill / Additional Elemental DMG | 1U | Standard | Absorbed Element | Skill | Dynamic |
| Burst / Tornado | 1U | Standard | Anemo | Burst | Snapshot |
| Burst / Additional Elemental DMG | 2U | Standard | Absorbed Element | Burst | Snapshot |

## サイトのバフ・デバフ登録内容

[buffs.json](../../buffs.json) の分類。味方対象には本人を含む場合もある。条件と対象は天賦本文で確認する。

| ID | 由来 | 名称 | 対象 | 種類 | 計算キー | 効果・条件 |
| --- | --- | --- | --- | --- | --- | --- |
| 601 | 固有天賦 | 異邦の烈風 | 自身 | flat | fca | ・重撃がより大きな風元素ダメージを与えるようになる。ダメージアップ量は旅人の攻撃力の60%に相当 |
| 602 | 命ノ星座 第6重 | もつれる信風 | 敵 | res | rd風 | 激風の息によるダメージを受けた敵の風元素耐性-20% |
| 603 | 命ノ星座 第6重 | もつれる信風 | 敵 | res | rd炎, rd水, rd雷, rd氷 | 元素変化があった場合、該当の元素耐性-20% |
| 1098 | 命ノ星座 第2重 | 革新の旋風 | 自身 | er | er | 元素チャージ効率+16% |

## KQM 攻略記事

記事内検索用の語。味方や装備への言及も含むため、本人の効果とは限らない。

- [Anemo Traveler Guide: Vortex Stellaris - KQM](https://keqingmains.com/anemo-traveler/)　ICD、snapshot、RES Shred、DMG Bonus、ATK buff、interruption resistance

## [TCL 検証記録](https://library.keqingmains.com/evidence/characters/anemo/traveler-anemo)

- [Mc Base ATK Buff](https://library.keqingmains.com/evidence/characters/anemo/traveler-anemo#mc-base-atk-buff)
- [Traveler Buff Via Skirk Quest](https://library.keqingmains.com/evidence/characters/anemo/traveler-anemo#traveler-buff-via-skirk-quest)
- [AMC E Additional Elemental Damage](https://library.keqingmains.com/evidence/characters/anemo/traveler-anemo#amc-e-additional-elemental-damage)
- [AMC Snapshot](https://library.keqingmains.com/evidence/characters/anemo/traveler-anemo#amc-snapshot)
- [Anemo Traveler triggers Mistsplitter NA Stack](https://library.keqingmains.com/evidence/characters/anemo/traveler-anemo#anemo-traveler-triggers-mistsplitter-na-stack)
- [MC Elemental Proc Difference](https://library.keqingmains.com/evidence/characters/anemo/traveler-anemo#mc-elemental-proc-difference)
