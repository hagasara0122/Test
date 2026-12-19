# 夜蘭

[キャラ一覧・凡例](README.md)

## 付着と例外

[TCL 個別資料](https://library.keqingmains.com/characters/hydro/yelan)

[TCL 付着量一覧](https://library.keqingmains.com/resources/compendiums/elemental-gauges)

| 通常 | 重撃 | スキル短押し | 長押し | 爆発 | その他 |
| --- | --- | --- | --- | --- | --- |
| - | 1U / Breakthrough Barb: 1U | 1U | 1U | Initial Hit: 2U / Exquisite Throw: 1U | C2: 1U / C6: 1U |

| 攻撃 | GU | ICD | 元素 | ダメージ区分 | Snapshot |
| --- | --- | --- | --- | --- | --- |
| Skill | 1U | Standard | Hydro | Skill | - |
| Burst / Skill | 2U | 3-hit / 2.5s | Hydro | Burst | - |
| Burst / Exquisite Throw | 1U | 3-hit / 2s | Hydro | Burst | Dynamic |

## サイトのバフ・デバフ登録内容

[buffs.json](../../buffs.json) の分類。味方対象には本人を含む場合もある。条件と対象は天賦本文で確認する。

| ID | 由来 | 名称 | 対象 | 種類 | 計算キー | 効果・条件 |
| --- | --- | --- | --- | --- | --- | --- |
| 669 | 固有天賦（突破1） | 先後の決め手 | 自身 | hp | hpP | チーム内キャラクターの元素タイプが1/2/3/4種類の時、夜蘭自身のHP上限+6%/12%/18%/30% |
| 670 | 固有天賦（突破4） | 気随気儘 | 味方 | dmg | dAll | 「玲瓏一擲」継続時間中、フィールド上にいるチーム内の自身キャラクターの与えるダメージ+1%、1秒毎に3.5%アップする |
| 671 | 命ノ星座 第4重 | 騙し取る者、移花接木 | 味方 | hp | hpP | 「命の糸」が爆発した時、マークした敵1体につき、チーム全員のHP上限+10%、継続時間25秒 |

## KQM 攻略記事

記事内検索用の語。味方や装備への言及も含むため、本人の効果とは限らない。

- [Yelan Quick Guide - KQM](https://keqingmains.com/q/yelan-quickguide/)　application、RES Shred、DMG Bonus、Additive Base DMG
- [Yelan Guide: Things Are About to Get Dicey - KQM](https://keqingmains.com/yelan/)　ICD、application、DMG Bonus、ATK buff、EM buff、interruption resistance

## [TCL 検証記録](https://library.keqingmains.com/evidence/characters/hydro/yelan)

- [Yelan Burst Wave Microsnapshot](https://library.keqingmains.com/evidence/characters/hydro/yelan#yelan-burst-wave-microsnapshot)
