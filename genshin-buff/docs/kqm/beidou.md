# 北斗

[キャラ一覧・凡例](README.md)

## 付着と例外

[TCL 個別資料](https://library.keqingmains.com/characters/electro/beidou)

[TCL 付着量一覧](https://library.keqingmains.com/resources/compendiums/elemental-gauges)

| 通常 | 重撃 | スキル短押し | 長押し | 爆発 | その他 |
| --- | --- | --- | --- | --- | --- |
| - | - | 2U | 2U | On Cast: 4U / Lightning Discharge: 1U | C4: 1U |

| 攻撃 | GU | ICD | 元素 | ダメージ区分 | Snapshot |
| --- | --- | --- | --- | --- | --- |
| Skill / Tap | 2U | None | Electro | Skill | Dynamic |
| Skill / Hold | 2U | None | Electro | Skill | Dynamic |
| Burst | 4U | - | Electro | Burst | Snapshot |
| Burst / Lightning Discharge | 1U | Standard | Electro | Burst | Snapshot |
| C4 / Stunning Revenge | 1U | Standard | Electro | None | — |

## サイトのバフ・デバフ登録内容

[buffs.json](../../buffs.json) の分類。味方対象には本人を含む場合もある。条件と対象は天賦本文で確認する。

| ID | 由来 | 名称 | 対象 | 種類 | 計算キー | 効果・条件 |
| --- | --- | --- | --- | --- | --- | --- |
| 260 | 元素スキル | 浪追い | 自身 | tmul | ratesk | スキル期間中に受けた攻撃の回数により、与えるダメージを最大2回までアップさせる |
| 261 | 固有天賦（突破1） | 完全なる霊光 | 自身 | tmul | ratesk | 攻撃された瞬間に発動した浪追いの反撃は最大ダメージアップ効果を得る |
| 262 | 固有天賦（突破4） | 満天の霹靂 | 自身 | dmg | tna, tca | ・通常攻撃と重撃の攻撃速度+15%、攻撃ダメージ+15% |
| 263 | 固有天賦 | 星の導き | 自身 | tmul | ratesk | 元素スキル浪追いを長押しして発動する時、攻撃を受けなくても0.8秒ごとに自動で力を1蓄積し、発動時に与えるダメージをアップさせる |
| 264 | 命ノ星座 第6重 | 北斗の祓い | 敵 | res | rd雷 | 雷斫り継続期間中、周囲の敵の雷元素耐性-15% |
| 265 | 命ノ星座 第6重 | 北斗の祓い | 敵 | res | rd氷 | 輝映・星電導:雷斫り継続期間中、近くの敵の氷元素耐性-15%、現在のフィールド上キャラクターの元素熟知+200 |
| 266 | 命ノ星座 第6重 | 北斗の祓い | 味方 | em | em | 輝映・星電導:雷斫り継続期間中、近くの敵の氷元素耐性-15%、現在のフィールド上キャラクターの元素熟知+200 |

## KQM 攻略記事

記事内検索用の語。味方や装備への言及も含むため、本人の効果とは限らない。

- [Beidou Quick Guide - KQM](https://keqingmains.com/q/beidou-quickguide/)　ICD、snapshot、application、RES Shred、DMG Bonus、ATK buff、interruption resistance
- [Beidou Guide: Tales from the Sea - KQM](https://keqingmains.com/beidou/)　ICD、snapshot、application、infusion、RES Shred、DMG Bonus、ATK buff、EM buff、interruption resistance

## [TCL 検証記録](https://library.keqingmains.com/evidence/characters/electro/beidou)

- [Beidou’s E Electro Self Application Gauge](https://library.keqingmains.com/evidence/characters/electro/beidou#beidous-e-electro-self-application-gauge)
- [Beidou counter can trigger on Dendro reaction self-damage](https://library.keqingmains.com/evidence/characters/electro/beidou#beidou-counter-can-trigger-on-dendro-reaction-self-damage)
- [Beidou Lightning Proc ICD](https://library.keqingmains.com/evidence/characters/electro/beidou#beidou-lightning-proc-icd)
- [Beidou's Q and Mitachurl Shield Interactions](https://library.keqingmains.com/evidence/characters/electro/beidou#beidous-q-and-mitachurl-shield-interactions)
- [Beidou's Q snapshot timing](https://library.keqingmains.com/evidence/characters/electro/beidou#beidous-q-snapshot-timing)
- [Beidou Arc Buffering](https://library.keqingmains.com/evidence/characters/electro/beidou#beidou-arc-buffering)
- [Can Riptide Burst Trigger Beidous Burst](https://library.keqingmains.com/evidence/characters/electro/beidou#can-riptide-burst-trigger-beidous-burst)
- [Beidou C4 Gauge](https://library.keqingmains.com/evidence/characters/electro/beidou#beidou-c4-gauge)
- [Serpent Spine Interactions with Beidou](https://library.keqingmains.com/evidence/characters/electro/beidou#serpent-spine-interactions-with-beidou)
- [Beidou C4 interaction with Sara](https://library.keqingmains.com/evidence/characters/electro/beidou#beidou-c4-interaction-with-sara)
- [Does The Bell’s passive affect Beidou’s Elemental Skill DMG?](https://library.keqingmains.com/evidence/characters/electro/beidou#does-the-bells-passive-affect-beidous-elemental-skill-dmg)
- [Beidou's 'E' Skill shield triggers The Bell's passive for 12% increased DMG every time irrespective of cooldown](https://library.keqingmains.com/evidence/characters/electro/beidou#beidous-e-skill-shield-triggers-the-bells-passive-for-12-increased-dmg-every-time-irrespective-of-cooldown)
- [Beidou The Unforged Q snapshot interaction](https://library.keqingmains.com/evidence/characters/electro/beidou#beidou-the-unforged-q-snapshot-interaction)
