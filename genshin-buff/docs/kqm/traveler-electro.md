# 旅人・雷

[キャラ一覧・凡例](README.md)

## 付着と例外

[TCL 個別資料](https://library.keqingmains.com/characters/electro/traveler-electro)

[TCL 付着量一覧](https://library.keqingmains.com/resources/compendiums/elemental-gauges)

| 通常 | 重撃 | スキル短押し | 長押し | 爆発 | その他 |
| --- | --- | --- | --- | --- | --- |
| - | - | 1U | - | On Cast: 1U / On-Hit Thunder: 1U | - |

| 攻撃 | GU | ICD | 元素 | ダメージ区分 | Snapshot |
| --- | --- | --- | --- | --- | --- |
| Skill | 1U | Standard | Electro | Skill | Snapshot |
| Burst | 1U | Standard | Electro | Burst | Snapshot |

## サイトのバフ・デバフ登録内容

[buffs.json](../../buffs.json) の分類。味方対象には本人を含む場合もある。条件と対象は天賦本文で確認する。

| ID | 由来 | 名称 | 対象 | 種類 | 計算キー | 効果・条件 |
| --- | --- | --- | --- | --- | --- | --- |
| 598 | 固有天賦 | 異邦の遠雷 | 自身 | flat | fca | ・重撃がより大きな雷元素ダメージを与えるようになる。ダメージアップ量は旅人の攻撃力の100%に相当 |
| 599 | 命ノ星座 第2重 | 激怒の蒼雷 | 敵 | res | rd雷 | 電光雷轟の威光の落雷が敵に命中すると、敵の雷元素耐性-15%、継続時間8秒 |
| 600 | 命ノ星座 第6重 | 世を揺るがす神雷 | 自身 | mult | mulbu | 電光雷轟が威光の落雷を2回引き起こすたび、次の威光の落雷を大幅に強化し、本来の200%分のダメージを与え、さらに現在のキャラクターの元素エネルギーを1ポイント回復する |
| 1096 | 元素スキル | 雷影剣 | 味方 | er | er | ・継続時間内、元素チャージ効率がアップする |
| 1097 | 固有天賦（突破4） | 轟く雷鳴 | 味方 | er | er | 旅人自身の元素チャージ効率の10%を基準に、雷影剣が生成した豊穰の勾玉による元素チャージ効率をアップする |

## KQM 攻略記事

記事内検索用の語。味方や装備への言及も含むため、本人の効果とは限らない。

- [Electro Traveler Guide: Violet Vehemence - KQM](https://keqingmains.com/electro-traveler/)　snapshot、application、DMG Bonus

## [TCL 検証記録](https://library.keqingmains.com/evidence/characters/electro/traveler-electro)

- [MC Base ATK Buff](https://library.keqingmains.com/evidence/characters/electro/traveler-electro#mc-base-atk-buff)
