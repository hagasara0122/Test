# 申鶴

[キャラ一覧・凡例](README.md)

## 付着と例外

[TCL 個別資料](https://library.keqingmains.com/characters/cryo/shenhe)

[TCL 付着量一覧](https://library.keqingmains.com/resources/compendiums/elemental-gauges)

| 通常 | 重撃 | スキル短押し | 長押し | 爆発 | その他 |
| --- | --- | --- | --- | --- | --- |
| - | - | 1U | 2U | Initial Hit: 1U / DoT: 1U | - |

| 攻撃 | GU | ICD | 元素 | ダメージ区分 | Snapshot |
| --- | --- | --- | --- | --- | --- |
| Skill / Press | 1U | None | Cryo | Skill | - |
| Skill / Hold | 2U | None | Cryo | Skill | - |
| Burst / Initial Hit | 1U | - | Cryo | Burst | Dynamic |
| Burst / DoT | 1U | Standard | Cryo | Burst | Snapshot |

## サイトのバフ・デバフ登録内容

[buffs.json](../../buffs.json) の分類。味方対象には本人を含む場合もある。条件と対象は天賦本文で確認する。

| ID | 由来 | 名称 | 対象 | 種類 | 計算キー | 効果・条件 |
| --- | --- | --- | --- | --- | --- | --- |
| 518 | 元素スキル | 仰霊威召将役呪 | 味方 | flat | flat氷 | 通常攻撃、重撃、落下攻撃、元素スキル、元素爆発が敵に氷元素ダメージを与える時、申鶴自身の攻撃力を基準にダメージがアップする |
| 519 | 元素爆発 | 神女遣霊真訣 | 敵 | res | rd氷, rd物理 | 「籙霊」は領域を形成し、中にいるすべての敵の氷元素耐性と物理耐性をダウンさせ、持続的に氷元素ダメージを与える |
| 520 | 固有天賦（突破1） | 大洞弥羅尊法 | 味方 | dmg | d氷 | 神女遣霊真訣の領域にいるフィールド上キャラクターの氷元素ダメージ+15% |
| 521 | 固有天賦（突破4） | 縛霊通真法印 | 味方 | dmg | tsk, tbu | ・一回押しの場合、元素スキルおよび元素爆発ダメージ+15%、継続時間10秒 |
| 522 | 固有天賦（突破4） | 縛霊通真法印 | 味方 | dmg | tna, tca, tpl | ・長押しの場合、通常攻撃、重撃、落下攻撃ダメージ+15%、継続時間15秒 |
| 523 | 命ノ星座 第2重 | 定蒙 | 味方 | crit | cd氷 | 領域内フィールド上キャラクターが与える氷元素ダメージの会心ダメージ+15% |
| 524 | 命ノ星座 第4重 | 洞観 | 自身 | dmg | tsk | 消費した層数1につき、その時発動した仰霊威召将役呪のダメージ+5% |

## KQM 攻略記事

記事内検索用の語。味方や装備への言及も含むため、本人の効果とは限らない。

- [Shenhe Quick Guide - KQM](https://keqingmains.com/q/shenhe-quickguide/)　snapshot、application、infusion、RES Shred、DMG Bonus、Additive Base DMG、ATK buff、interruption resistance
- [Shenhe Guide: Divine Damsel of Devastation - KQM](https://keqingmains.com/shenhe/)　snapshot、application、infusion、RES Shred、DMG Bonus、Additive Base DMG、ATK buff、EM buff

## [TCL 検証記録](https://library.keqingmains.com/evidence/characters/cryo/shenhe)

- [Shenhe E has no ICD](https://library.keqingmains.com/evidence/characters/cryo/shenhe#shenhe-e-has-no-icd)
