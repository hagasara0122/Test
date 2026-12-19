# 閑雲

[キャラ一覧・凡例](README.md)

## 付着と例外

スキルの跳躍は風ダメージでも0U。特殊落下の衝撃波は1U。

[TCL 個別資料](https://library.keqingmains.com/characters/anemo/xianyun)

[TCL 付着量一覧](https://library.keqingmains.com/resources/compendiums/elemental-gauges)

| 通常 | 重撃 | スキル短押し | 長押し | 爆発 | その他 |
| --- | --- | --- | --- | --- | --- |
| 1U | 1U | Skyladder: 0U / Driftcloud Wave: 1U | - | Initial Hit: 1U / Starwicker: 1U | - |

| 攻撃 | GU | ICD | 元素 | ダメージ区分 | Snapshot |
| --- | --- | --- | --- | --- | --- |
| Skill / Skyladder | 0U | None | Anemo | Skill | — |
| Skill / Driftcloud Wave | 1U | None | Anemo | Plunge | — |
| Burst | 1U | Standard (Starwicker) | Anemo | Burst | No (DMG and heal) |

## サイトのバフ・デバフ登録内容

[buffs.json](../../buffs.json) の分類。味方対象には本人を含む場合もある。条件と対象は天賦本文で確認する。

| ID | 由来 | 名称 | 対象 | 種類 | 計算キー | 効果・条件 |
| --- | --- | --- | --- | --- | --- | --- |
| 30 | 元素スキル | 朝翔の鶴雲 | 自身 | tmul | ratepl | この状態で天梯昇りを発動するたび、次の閑雲衝撃波のダメージと範囲がアップする |
| 31 | 固有天賦（突破1） | 白羽高くして祥風を追う | 味方 | crit | crpl | 「風翎」効果を与えられたキャラクターは、落下攻撃の会心率が4%/6%/8%/10%アップする |
| 32 | 固有天賦（突破4） | かの姿、洞府の仙人を彷彿す | 味方 | flat | fpl | 夕集の竹星の「竹星」の補助仙力が残っている時、周囲のフィールド上キャラクターの着地時の落下攻撃によるダメージが、閑雲の攻撃力の200%分アップする |
| 33 | 命ノ星座 第2重 | 俗世を離れた鶴鳴 | 自身 | atk | atkP | 朝翔の鶴雲の天梯昇りを発動後、閑雲の攻撃力+20%、継続時間15秒 |
| 34 | 命ノ星座 第2重 | 俗世を離れた鶴鳴 | 味方 | flat | fpl | 夕集の竹星の「竹星」の補助仙力が残っている時、周囲のフィールド上キャラクターの着地時の落下攻撃によるダメージが、閑雲の攻撃力の400%分アップする |
| 35 | 命ノ星座 第6重 | 留雲を仙と覚る | 自身 | crit | cdpl | 1回の朝翔の鶴雲での鶴雲幻化中、天梯昇りを1/2/3回発動すると、その幻化状態の間、閑雲衝撃波の会心ダメージが15%/35%/70%アップする |

## KQM 攻略記事

記事内検索用の語。味方や装備への言及も含むため、本人の効果とは限らない。

- [Xianyun Quick Guide - KQM](https://keqingmains.com/q/xianyun-quickguide/)　application、infusion、RES Shred、DMG Bonus、Additive Base DMG、ATK buff、EM buff
- [Xianyun Guide - KQM](https://keqingmains.com/xianyun/)　

## [TCL 検証記録](https://library.keqingmains.com/evidence/characters/anemo/xianyun)

- [Xianyun A4 Buff Not Snapshotting](https://library.keqingmains.com/evidence/characters/anemo/xianyun#xianyun-a4-buff-not-snapshotting)
