# 胡桃

[キャラ一覧・凡例](README.md)

## 付着と例外

高速の通常2段→重撃→ダッシュを繰り返すと、3ループごとに通常部分がICDで炎を付着しない場合がある。重撃と別に数える。

[TCL 個別資料](https://library.keqingmains.com/characters/pyro/hu-tao)

[TCL 付着量一覧](https://library.keqingmains.com/resources/compendiums/elemental-gauges)

| 通常 | 重撃 | スキル短押し | 長押し | 爆発 | その他 |
| --- | --- | --- | --- | --- | --- |
| - | - | Infused Attacks: 1U / Blood Blossom: 1U | - | 2U | - |

| 攻撃 | GU | ICD | 元素 | ダメージ区分 | Snapshot |
| --- | --- | --- | --- | --- | --- |
| Skill / Blood Blossom | 1U | Standard | Pyro | Skill | Dynamic |
| Burst | 2U | None | Pyro | Burst | On Cast |

## サイトのバフ・デバフ登録内容

[buffs.json](../../buffs.json) の分類。味方対象には本人を含む場合もある。条件と対象は天賦本文で確認する。

| ID | 由来 | 名称 | 対象 | 種類 | 計算キー | 効果・条件 |
| --- | --- | --- | --- | --- | --- | --- |
| 323 | 元素スキル | 蝶導来世 | 自身 | atk | atkF | ・胡桃のHP上限を基準に攻撃力がアップする |
| 324 | 固有天賦（突破1） | 蝶隠の時 | 味方 | crit | cr | 蝶導来世による冥蝶の舞状態終了後、チーム全員(胡桃自身を除く)の会心率+12%、継続時間8秒 |
| 325 | 固有天賦（突破4） | 血のかまど | 自身 | dmg | d炎 | 胡桃のHPが50%以下の時、炎元素ダメージ+33% |
| 326 | 命ノ星座 第2重 | 晴れのち雨 | 自身 | flat | fsk | 血梅香のダメージ量が胡桃のHP上限の10%分アップする |
| 327 | 命ノ星座 第4重 | 花室の添い寝 | 味方 | crit | cr | 胡桃自ら与えた血梅香状態の敵が倒されると、周囲のチーム全員(胡桃自身を除く)の会心率+12%、継続時間15秒 |
| 328 | 命ノ星座 第6重 | 冥蝶の抱擁 | 自身 | crit | cr | また、次の10秒間、胡桃の全元素耐性及び物理耐性+200%、会心率+100%、中断耐性大幅アップ |

## KQM 攻略記事

記事内検索用の語。味方や装備への言及も含むため、本人の効果とは限らない。

- [Hu Tao Quick Guide - KQM](https://keqingmains.com/q/hu-tao-quickguide/)　ICD、application、infusion、RES Shred、DMG Bonus、EM buff、interruption resistance
- [Hu Tao Guide: Butterfly's Embrace - KQM](https://keqingmains.com/hu-tao/)　ICD、snapshot、application、infusion、RES Shred、DMG Bonus、Flat DMG、ATK buff、EM buff、interruption resistance

## [TCL 検証記録](https://library.keqingmains.com/evidence/characters/pyro/hu-tao)

- [Blood Blossom (BB) Duration on Charged Attack Reapplication](https://library.keqingmains.com/evidence/characters/pyro/hu-tao#blood-blossom-bb-duration-on-charged-attack-reapplication)
