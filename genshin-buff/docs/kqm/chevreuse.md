# シュヴルーズ

[キャラ一覧・凡例](README.md)

## 付着と例外

スキルに伴う迸発の刃は0U。スキル本体と分ける。

[TCL 個別資料](https://library.keqingmains.com/characters/pyro/chevreuse)

[TCL 付着量一覧](https://library.keqingmains.com/resources/compendiums/elemental-gauges)

| 通常 | 重撃 | スキル短押し | 長押し | 爆発 | その他 |
| --- | --- | --- | --- | --- | --- |
| - | - | 1U | 1U | Initial Hit: 2U / Secondary Explosions: 1U | C2: 1U |

| 攻撃 | GU | ICD | 元素 | ダメージ区分 | Snapshot |
| --- | --- | --- | --- | --- | --- |
| Skill / Press | 1U | None | — | — | — |
| Skill / Hold | 1U | None | — | — | — |
| Skill / Overcharged Ball | 1U | None | — | — | — |
| Skill / Surging Blade | 0U | None | — | — | — |
| Burst / Primary | 2U | None | Pyro | Burst | 43f |
| Burst / Secondary | 1U | 1, 4 apply | Pyro | Burst | 43f |
| C2 | 1U | Standard | — | — | — |

## サイトのバフ・デバフ登録内容

[buffs.json](../../buffs.json) の分類。味方対象には本人を含む場合もある。条件と対象は天賦本文で確認する。

| ID | 由来 | 名称 | 対象 | 種類 | 計算キー | 効果・条件 |
| --- | --- | --- | --- | --- | --- | --- |
| 345 | 固有天賦（突破1） | 尖兵協同戦術 | 敵 | res | rd炎, rd雷 | 付与されたキャラクターが過負荷反応を起こした後、その過負荷反応による影響を受けた敵の炎元素耐性および雷元素耐性-40%、継続時間6秒 |
| 346 | 固有天賦（突破4） | 縦陣戦力統括 | 味方 | atk | atkP | シュヴルーズのHP上限を基準とし、HP上限1000毎に周囲のチームにいる炎元素と雷元素キャラクターの攻撃力+1%、継続時間30秒 |
| 347 | 命ノ星座 第6重 | 罪過終止の追捕 | 味方 | dmg | d炎 | チームにいるキャラクターが「近迫阻止射撃・速」の治療効果を受けた後、炎元素ダメージ+20%、雷元素ダメージ+20%、継続時間8秒 |
| 348 | 命ノ星座 第6重 | 罪過終止の追捕 | 味方 | dmg | d雷 | チームにいるキャラクターが「近迫阻止射撃・速」の治療効果を受けた後、炎元素ダメージ+20%、雷元素ダメージ+20%、継続時間8秒 |

## KQM 攻略記事

記事内検索用の語。味方や装備への言及も含むため、本人の効果とは限らない。

- [Chevreuse Quick Guide - KQM](https://keqingmains.com/q/chevreuse-quickguide/)　snapshot、application、RES Shred、DMG Bonus、ATK buff、interruption resistance
- [Chevreuse Guide - KQM](https://keqingmains.com/chevreuse/)　

## [TCL 検証記録](https://library.keqingmains.com/evidence/characters/pyro/chevreuse)

- [Chevreuse And DotDS Interaction Inconsistency](https://library.keqingmains.com/evidence/characters/pyro/chevreuse#chevreuse-and-dotds-interaction-inconsistency)
