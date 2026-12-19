# アーロイ

[キャラ一覧・凡例](README.md)

## 付着と例外

[TCL 個別資料](https://library.keqingmains.com/characters/cryo/aloy)

[TCL 付着量一覧](https://library.keqingmains.com/resources/compendiums/elemental-gauges)

| 通常 | 重撃 | スキル短押し | 長押し | 爆発 | その他 |
| --- | --- | --- | --- | --- | --- |
| Cryo Infusion: 1U | 1U | Initial Cast: 1U / Bomblets Exploding: 1U | - | 2U | - |

| 攻撃 | GU | ICD | 元素 | ダメージ区分 | Snapshot |
| --- | --- | --- | --- | --- | --- |
| Normal Attacks / Fully Charged | 1U | — | — | — | — |
| Skill / Freeze Bomb | 1U | - | Cryo | Skill | Snapshot |
| Skill / Chillwater Bomblets | 1U | Standard | Cryo | Skill | Snapshot |
| Burst | 2U | - | Cryo | Burst | Snapshot |

## サイトのバフ・デバフ登録内容

[buffs.json](../../buffs.json) の分類。味方対象には本人を含む場合もある。条件と対象は天賦本文で確認する。

| ID | 由来 | 名称 | 対象 | 種類 | 計算キー | 効果・条件 |
| --- | --- | --- | --- | --- | --- | --- |
| 525 | 元素スキル | 凍てついた大地 | 自身 | dmg | tna | ・層数を基準に、アーロイの通常攻撃ダメージをアップさせる |
| 526 | 元素スキル | 凍てついた大地 | 自身 | dmg | tna | 通常攻撃ダメージをさらにアップさせ、通常攻撃が氷元素ダメージに変化する |
| 527 | 固有天賦（突破1） | 戦闘オーバーライド | 自身 | atk | atkP | アーロイが凍てついた大地のコイル効果を獲得した時、アーロイの攻撃力+16%、周囲にいるチーム内他のキャラクターの攻撃力+8%、持続時間10秒 |
| 528 | 固有天賦（突破1） | 戦闘オーバーライド | 味方 | atk | atkP | アーロイが凍てついた大地のコイル効果を獲得した時、アーロイの攻撃力+16%、周囲にいるチーム内他のキャラクターの攻撃力+8%、持続時間10秒 |
| 529 | 固有天賦（突破4） | 強打 | 自身 | dmg | d氷 | アーロイは凍てついた大地のアイスラッシュ状態にある時、1秒毎に氷元素ダメージ+3.5%、この方法での氷元素ダメージアップ効果は35%まで |

## KQM 攻略記事

記事内検索用の語。味方や装備への言及も含むため、本人の効果とは限らない。

- [Aloy Quick Guide - KQM](https://keqingmains.com/q/aloy-quickguide/)　application、infusion、RES Shred、DMG Bonus、ATK buff
- [Aloy Guide: Wandering Heroine - KQM](https://keqingmains.com/aloy/)　ICD、application、infusion、DMG Bonus、ATK buff

## [TCL 検証記録](https://library.keqingmains.com/evidence/characters/cryo/aloy)

- [Aloy and Sac bow interaction](https://library.keqingmains.com/evidence/characters/cryo/aloy#aloy-and-sac-bow-interaction)
- [Aloy E Is Regular DMGBonus](https://library.keqingmains.com/evidence/characters/cryo/aloy#aloy-e-is-regular-dmgbonus)
