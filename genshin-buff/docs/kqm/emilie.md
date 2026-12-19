# エミリエ

[キャラ一覧・凡例](README.md)

## 付着と例外

スキルの攻撃は能力値を動的に参照し、草付着は2ヒットに1回。

[TCL 個別資料](https://library.keqingmains.com/characters/dendro/emilie)

付着量・ICDの表データ未確認。付着なしとは判定しない。

## サイトのバフ・デバフ登録内容

[buffs.json](../../buffs.json) の分類。味方対象には本人を含む場合もある。条件と対象は天賦本文で確認する。

| ID | 由来 | 名称 | 対象 | 種類 | 計算キー | 効果・条件 |
| --- | --- | --- | --- | --- | --- | --- |
| 121 | 元素スキル | フレグランス・アコード | 自身 | tmul | ratesk | 芳香を2つ集めると瓶のランクが上がり、純露の息を噴射する時、追加で純露の息を1回噴射し、上記の攻撃によるダメージと攻撃範囲をアップさせる |
| 122 | 固有天賦（突破4） | 精留 | 自身 | dmg | dAll | エミリエが燃焼状態の敵に与えるダメージをエミリエの攻撃力を基にアップする |
| 123 | 固有天賦（突破4） | 精留 | 自身 | dmg | dAll | 攻撃力1000につき、ダメージ+15% |
| 124 | 命ノ星座 第1重 | 淡く香るフレグランス | 自身 | dmg | tsk | フレグランス・アコードと固有天賦「余香」の清露コロンによるダメージ+20% |
| 125 | 命ノ星座 第2重 | 湖光のトップノート | 敵 | res | rd草 | その敵の草元素耐性-30%、継続時間10秒 |
| 126 | 命ノ星座 第6重 | マルコットの残香 | 自身 | flat | fna, fca | さらに、エミリエの通常攻撃と重撃は元素付与によって他の元素に変化しない草元素ダメージへと変わり、与えるダメージがエミリエの攻撃力の300%分アップする |

## KQM 攻略記事

記事内検索用の語。味方や装備への言及も含むため、本人の効果とは限らない。

- [Emilie Quick Guide - KQM](https://keqingmains.com/q/emilie-quickguide/)　snapshot、application、infusion、RES Shred、DMG Bonus、ATK buff、interruption resistance
- [Emilie Guide - KQM](https://keqingmains.com/emilie/)　

## [TCL 検証記録](https://library.keqingmains.com/evidence/characters/dendro/emilie)
