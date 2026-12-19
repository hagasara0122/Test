# 旅人・水

[キャラ一覧・凡例](README.md)

## 付着と例外

爆発の水泡は0.5秒間隔でヒットし、水付着は4ヒットごと。

[TCL 個別資料](https://library.keqingmains.com/characters/hydro/traveler-hydro)

| 攻撃 | GU | ICD | 元素 | ダメージ区分 | Snapshot |
| --- | --- | --- | --- | --- | --- |
| Skill / Torrent Surge, Dewdrop, Spiritbreath Thorn | 1U, 1U, 0U | None, 1.5s, None | Hydro | Skill | Dynamic |
| Burst | 1U | 8s/4 hit | Hydro | Burst | Snapshot |

## サイトのバフ・デバフ登録内容

[buffs.json](../../buffs.json) の分類。味方対象には本人を含む場合もある。条件と対象は天賦本文で確認する。

| ID | 由来 | 名称 | 対象 | 種類 | 計算キー | 効果・条件 |
| --- | --- | --- | --- | --- | --- | --- |
| 585 | 固有天賦（突破4） | 澄明の浄水 | 自身 | dmg | fsk | 長押しで水紋の剣を発動する時、充満によってHPを消費した場合、発動終了時に飛散する激流のダメージがアップする |
| 586 | 固有天賦（突破4） | 澄明の浄水 | 自身 | flat | fsk | ダメージアップ量は旅人がこの発動期間中に充満で消費したHPの合計の45%に相当する |
| 587 | 固有天賦 | 異邦の清水 | 自身 | flat | fca | ダメージアップ量は旅人の攻撃力の150%に相当 |
| 588 | 固有天賦 | 異邦の清水 | 自身 | flat | fca | ・旅人のHPが50%以上の時、HP上限の10%分を消費し、旅人の攻撃力の100%分重撃の各段のダメージをアップする |
| 1095 | 元素スキル | 水紋の剣 | 自身 | flat | fsk | 充満:長押しによって発動した時、旅人のHPが50%を超えている場合、露雫によるダメージは旅人のHP上限を基にアップする |

## KQM 攻略記事

記事内検索用の語。味方や装備への言及も含むため、本人の効果とは限らない。

- [Hydro Traveler Quick Guide - KQM](https://keqingmains.com/q/hydro-traveler-quickguide/)　ICD、snapshot、application、DMG Bonus、EM buff、interruption resistance
- [Hydro Traveler Guide - KQM](https://keqingmains.com/hydro-traveler/)　

## [TCL 検証記録](https://library.keqingmains.com/evidence/characters/hydro/traveler-hydro)
