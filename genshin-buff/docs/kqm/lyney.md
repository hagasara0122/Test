# リネ

[キャラ一覧・凡例](README.md)

## 付着と例外

プロップアローとクラッカーバレットは各1U。霊息の棘は0U。

[TCL 個別資料](https://library.keqingmains.com/characters/pyro/lyney)

[TCL 付着量一覧](https://library.keqingmains.com/resources/compendiums/elemental-gauges)

| 通常 | 重撃 | スキル短押し | 長押し | 爆発 | その他 |
| --- | --- | --- | --- | --- | --- |
| - | Charged Attack: 1U, Grin-Malkin Hat: 1U | Skill Press: 1U / Hat Explosion: 1U | - | Activation: 1U, Explosion: 1U | — |

| 攻撃 | GU | ICD | 元素 | ダメージ区分 | Snapshot |
| --- | --- | --- | --- | --- | --- |
| Normal Attacks / Fully Charged | 1U | — | — | — | — |
| Normal Attacks / Prop Arrow + Pyrotechnic Strike + Spiritbreath Thorn | 1U, 1U, 0U | — | — | — | — |
| Skill | 1U | Skill: None, / Grin-Malkin Hat Explosion: 1s | Pyro | Skill | Dynamic |
| Burst | 1U | None | Pyro | Burst | Dynamic |

## サイトのバフ・デバフ登録内容

[buffs.json](../../buffs.json) の分類。味方対象には本人を含む場合もある。条件と対象は天賦本文で確認する。

| ID | 由来 | 名称 | 対象 | 種類 | 計算キー | 効果・条件 |
| --- | --- | --- | --- | --- | --- | --- |
| 306 | 元素スキル | ビウィルダー・ライト | 自身 | flat | fsk | クリアした層数によって、与えるダメージがアップする |
| 307 | 固有天賦（突破4） | フィナーレの喝采 | 自身 | dmg | dAll | ・ダメージ+60% |
| 308 | 命ノ星座 第2重 | 巧言令色の誘引 | 自身 | crit | cd | リネがフィールドに存在する時、2秒毎に「一意専心」効果を1層獲得し、リネの会心ダメージ+20% |
| 309 | 命ノ星座 第4重 | 熟知熟練の方策 | 敵 | res | rd炎 | リネが放った炎元素の重撃が敵に命中した後、その敵の炎元素耐性-20%、継続時間6秒 |

## KQM 攻略記事

記事内検索用の語。味方や装備への言及も含むため、本人の効果とは限らない。

- [Lyney Quick Guide - KQM](https://keqingmains.com/q/lyney-quickguide/)　application、RES Shred、DMG Bonus、ATK buff、interruption resistance
- [Lyney Guide - KQM](https://keqingmains.com/lyney/)　

## [TCL 検証記録](https://library.keqingmains.com/evidence/characters/pyro/lyney)

- [Lyney Hat Interaction With MH](https://library.keqingmains.com/evidence/characters/pyro/lyney#lyney-hat-interaction-with-mh)
