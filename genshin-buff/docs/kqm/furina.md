# フリーナ

[キャラ一覧・凡例](README.md)

## 付着と例外

[TCL 個別資料](https://library.keqingmains.com/characters/hydro/furina)

[TCL 付着量一覧](https://library.keqingmains.com/resources/compendiums/elemental-gauges)

| 通常 | 重撃 | スキル短押し | 長押し | 爆発 | その他 |
| --- | --- | --- | --- | --- | --- |
| C6 Infusion: 1U | C6 Infusion: 1U | 1U | - | 1U | - |

| 攻撃 | GU | ICD | 元素 | ダメージ区分 | Snapshot |
| --- | --- | --- | --- | --- | --- |
| Skill / Ousia Bubble | 1U | No ICD | Hydro | Skill | - |
| Skill / Gentilhomme Usher | 1U | 30s/2 Hits | Hydro | Skill | Dynamic |
| Skill / Surintendante Chevalmarin | 1U | 30s/2 Hits | Hydro | Skill | Dynamic |
| Skill / Mademoiselle Crabaletta | 1U | No ICD | Hydro | Skill | Dynamic |
| Burst | 1U | No ICD | Hydro | Burst | Dynamic |

## サイトのバフ・デバフ登録内容

[buffs.json](../../buffs.json) の分類。味方対象には本人を含む場合もある。条件と対象は天賦本文で確認する。

| ID | 由来 | 名称 | 対象 | 種類 | 計算キー | 効果・条件 |
| --- | --- | --- | --- | --- | --- | --- |
| 652 | 元素スキル | サロン・ソリティア | 自身 | mult | mulsk | 条件を満たすキャラクターが1/2/3/4名またはそれ以上のとき、与えるダメージは本来のダメージの110%/120%/130%/140%となる |
| 653 | 元素爆発 | 万民のカルナバル | 味方 | dmg | dAll, inheal | そして、フリーナの所持する「テンション」を基に、周囲のチーム全員の与えるダメージおよび受ける治療効果をアップする |
| 654 | 固有天賦（突破4） | 聴き手なき独白 | 自身 | dmg | tsk | 「サロンメンバー」の与えるダメージ+0.7% |
| 655 | 命ノ星座 第2重 | 女は気まぐれ水面に揺らぐ浮草のよう | 自身 | hp | hpP | さらに「テンション」が上限を超えた部分について、1ポイントごとに、フリーナのHP上限が0.35%増える |
| 656 | 命ノ星座 第6重 | 僕の歌を聴きたまえ——さあ愛の杯を掲げよう！ | 自身 | flat | fna, fca, fpl | そして、フリーナ自身のHP上限の18%分、与えるダメージがアップする |
| 657 | 命ノ星座 第6重 | 僕の歌を聴きたまえ——さあ愛の杯を掲げよう！ | 自身 | flat | fna, fca, fpl | 今回の通常攻撃(「アルケー:聖俗の座客」の攻撃を含まない)、重撃、着地時の落下攻撃によるダメージを、さらにフリーナのHP上限の25%分アップさせる |

## KQM 攻略記事

記事内検索用の語。味方や装備への言及も含むため、本人の効果とは限らない。

- [Furina Quick Guide - KQM](https://keqingmains.com/q/furina-quickguide/)　snapshot、application、infusion、RES Shred、DMG Bonus、ATK buff、EM buff、Attack SPD、interruption resistance
- [Furina Guide: Solitary Soliloquy - KQM](https://keqingmains.com/furina/)　ICD、snapshot、application、infusion、RES Shred、DMG Bonus、ATK buff、EM buff、interruption resistance

## [TCL 検証記録](https://library.keqingmains.com/evidence/characters/hydro/furina)
