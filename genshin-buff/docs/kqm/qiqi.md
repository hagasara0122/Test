# 七七

[キャラ一覧・凡例](README.md)

## 付着と例外

[TCL 個別資料](https://library.keqingmains.com/characters/cryo/qiqi)

[TCL 付着量一覧](https://library.keqingmains.com/resources/compendiums/elemental-gauges)

| 通常 | 重撃 | スキル短押し | 長押し | 爆発 | その他 |
| --- | --- | --- | --- | --- | --- |
| - | - | Initial Skill: 1U / Herald Orbital: 1U | - | 2U | - |

| 攻撃 | GU | ICD | 元素 | ダメージ区分 | Snapshot |
| --- | --- | --- | --- | --- | --- |
| Skill | 1U | Standard | Cryo | Skill | Snapshots |
| Burst / Skill | 2U | None | Cryo | Burst | Dynamic |

## サイトのバフ・デバフ登録内容

[buffs.json](../../buffs.json) の分類。味方対象には本人を含む場合もある。条件と対象は天賦本文で確認する。

| ID | 由来 | 名称 | 対象 | 種類 | 計算キー | 効果・条件 |
| --- | --- | --- | --- | --- | --- | --- |
| 542 | 固有天賦 | 七宝奉真 | 味方 | react | 超電導ダメージバフ, 拡散ダメージバフ, 星電導, 星拡散 | 輝映・星閃:寒病鬼差の継続期間中、チーム内の自身のキャラクターが与える対応する反応のダメージがアップする |
| 543 | 固有天賦 | 七宝奉真 | 味方 | react | 超電導ダメージバフ, 星電導 | 輝映・星電導:超電導、星電導反応のダメージ+50% |
| 544 | 固有天賦 | 七宝奉真 | 味方 | react | 拡散ダメージバフ, 星拡散 | 輝映・星拡散:氷元素拡散、星拡散反応のダメージ+50% |
| 545 | 命ノ星座 第2重 | 氷寒蝕骨 | 自身 | dmg | tna, tca | 氷元素の影響を受けた敵に、七七の通常攻撃と重撃の与えるダメージ+15% |
| 546 | 命ノ星座 第2重 | 氷寒蝕骨 | 自身 | atk | atkP | 輝映・星閃:七七の攻撃力+50% |
| 547 | 命ノ星座 第6重 | 起死回骸 | 味方 | flat | 星電導実数ダメージ加算, 星拡散実数ダメージ加算 | また、仙法・救苦度厄を発動した後、七七はさらに4層の洞玄を獲得し、チーム内の自身の現在のフィールド上キャラクター(七七を除く)が天賦やスキルによって直接星電導または星拡散ダメージを与えた時、洞玄を1層消費して、その与えるダメージを七七の攻撃力の600%分アップする |
| 1092 | 固有天賦（突破1） | 延命妙法 | 味方 | inheal | inheal | 仙法・寒病鬼差状態時のキャラクターが元素反応を起こした時、受ける治療効果+20%、継続時間8秒 |

## KQM 攻略記事

記事内検索用の語。味方や装備への言及も含むため、本人の効果とは限らない。

- [Qiqi Quick Guide - KQM](https://keqingmains.com/q/qiqi-quickguide/)　ICD、application、RES Shred、DMG Bonus、ATK buff、EM buff
- [Qiqi Guide: Icy Resurrection - KQM](https://keqingmains.com/qiqi/)　ICD、snapshot、application、ATK buff

## [TCL 検証記録](https://library.keqingmains.com/evidence/characters/cryo/qiqi)

- [Talisman Does Not Snapshot](https://library.keqingmains.com/evidence/characters/cryo/qiqi#talisman-does-not-snapshot)
- [Qiqi Talisman ICD](https://library.keqingmains.com/evidence/characters/cryo/qiqi#qiqi-talisman-icd)
