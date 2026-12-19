# リネット

[キャラ一覧・凡例](README.md)

## 付着と例外

スキルに伴う迸発の刃は0U。風ダメージの表示だけで拡散を判定しない。

[TCL 個別資料](https://library.keqingmains.com/characters/anemo/lynette)

[TCL 付着量一覧](https://library.keqingmains.com/resources/compendiums/elemental-gauges)

| 通常 | 重撃 | スキル短押し | 長押し | 爆発 | その他 |
| --- | --- | --- | --- | --- | --- |
| C6 Infusion: 1U | C6 Infusion: 1U | 1U | 1U | 1U | - |

| 攻撃 | GU | ICD | 元素 | ダメージ区分 | Snapshot |
| --- | --- | --- | --- | --- | --- |
| Skill / Enigmatic Thrust | 1U | None | Anemo | Skill | Dynamic |
| Skill / Surging Blade | 0U | None | Anemo | Skill | Dynamic |
| Burst / Skill | 1U | 3-hits/2.5s | Anemo | Burst | Dynamic |
| Burst / Bogglecat Box | 1U | 3-hits/2.5s | Anemo | Burst | Dynamic |
| Burst / Vivid Shot | 1U | 3-hits/2.5s | Absorbed Element | Burst | Dynamic |

## サイトのバフ・デバフ登録内容

[buffs.json](../../buffs.json) の分類。味方対象には本人を含む場合もある。条件と対象は天賦本文で確認する。

| ID | 由来 | 名称 | 対象 | 種類 | 計算キー | 効果・条件 |
| --- | --- | --- | --- | --- | --- | --- |
| 76 | 固有天賦（突破1） | 巧妙なコンビネーション | 味方 | atk | atkP | 魔術・アストニシングシフトを発動した後の10秒間、チーム内キャラクターの元素タイプが1/2/3/4種類の時、チーム全員の攻撃力がそれぞれ+8%/12%/16%/20% |
| 77 | 固有天賦（突破4） | プロップは完備 | 自身 | dmg | tbu | 魔術・アストニシングシフトが召喚したビックラキャット・ボックスが元素変化を起こした後、リネットの元素爆発ダメージ+15% |
| 78 | 命ノ星座 第6重 | 真意看破の双眸 | 自身 | dmg | d風 | リネットがエニグマティック・フェイントのエニグマ・スラストを繰り出す時、風元素付与を獲得し、風元素ダメージ+20%、継続時間6秒 |

## KQM 攻略記事

記事内検索用の語。味方や装備への言及も含むため、本人の効果とは限らない。

- [Lynette Quick Guide - KQM](https://keqingmains.com/q/lynette-quickguide/)　snapshot、application、infusion、RES Shred、DMG Bonus、ATK buff、EM buff、interruption resistance
- [Lynette Guide - KQM](https://keqingmains.com/lynette/)　

## [TCL 検証記録](https://library.keqingmains.com/evidence/characters/anemo/lynette)
