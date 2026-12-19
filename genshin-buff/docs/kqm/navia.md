# ナヴィア

[キャラ一覧・凡例](README.md)

## 付着と例外

スキルのウーシア追撃は岩ダメージだが岩を付着せず、結晶を起こさない。

[TCL 個別資料](https://library.keqingmains.com/characters/geo/navia)

[TCL 付着量一覧](https://library.keqingmains.com/resources/compendiums/elemental-gauges)

| 通常 | 重撃 | スキル短押し | 長押し | 爆発 | その他 |
| --- | --- | --- | --- | --- | --- |
| Infused Attack: 1U | Infused Attack: 1U | 1U | - | Initial Hit: 1U / Cannon Fire Support: 1U | - |

| 攻撃 | GU | ICD | 元素 | ダメージ区分 | Snapshot |
| --- | --- | --- | --- | --- | --- |
| Skill / Tap | 1 | None | Geo | Skill | Dynamic |
| Skill / Hold | 1 | None | Geo | Skill | Dynamic |
| Burst / Primary | 2U | No ICD | Geo | Burst | - |
| Burst / Cannon Fire Support | 1U | 12s/3 Hits | Geo | Burst | Dynamic |

## サイトのバフ・デバフ登録内容

[buffs.json](../../buffs.json) の分類。味方対象には本人を含む場合もある。条件と対象は天賦本文で確認する。

| ID | 由来 | 名称 | 対象 | 種類 | 計算キー | 効果・条件 |
| --- | --- | --- | --- | --- | --- | --- |
| 403 | 元素スキル | セレモニアル・クリスタルショット | 自身 | tmul | mulsk | 「ロースラ晶弾」が同じ敵に命中するほど、その敵に与えるダメージがアップする |
| 404 | 元素スキル | セレモニアル・クリスタルショット | 自身 | mult | mulsk | 11発の「ロースラ晶弾」がすべて命中した時、本来の200%分のダメージを与える |
| 405 | 元素スキル | セレモニアル・クリスタルショット | 自身 | dmg | tsk | また、消費した「裂晶の欠片」が3個を超えている場合、超過した「裂晶の欠片」1個につき、該当の射撃によるダメージがさらに+15%アップする |
| 406 | 固有天賦 | 未知の流通ルート | 自身 | dmg | tna, tca, tpl | この時、ナヴィアの通常攻撃、重撃、落下攻撃ダメージ+40% |
| 407 | 固有天賦 | 相互連携ネットワーク | 自身 | atk | atkP | チーム内に炎元素/雷元素/氷元素/水元素のキャラクターが1名いる毎に、ナヴィアの攻撃力+20% |
| 408 | 命ノ星座 第2重 | 司令塔の追撃 | 自身 | crit | crsk | セレモニアル・クリスタルショット発動時、「裂晶の欠片」を1個消費するごとに、今回のセレモニアル・クリスタルショットの会心率+12% |
| 409 | 命ノ星座 第4重 | 誓約者の非妥協 | 敵 | res | rd岩 | 晴天を衝く霰弾のサルートが敵に命中した時、その敵の岩元素耐性-20%、継続時間8秒 |
| 410 | 命ノ星座 第6重 | 棘薔薇会長の巧妙なる手腕 | 自身 | crit | cdsk | セレモニアル・クリスタルショット発動時、消費した「裂晶の欠片」が3個を超えている場合、超えた分1個につき、今回のセレモニアル・クリスタルショットの会心ダメージ+45% |

## KQM 攻略記事

記事内検索用の語。味方や装備への言及も含むため、本人の効果とは限らない。

- [Navia Quick Guide - KQM](https://keqingmains.com/q/navia-quickguide/)　application、infusion、RES Shred、DMG Bonus、ATK buff
- [Navia Guide: The Soaring Yellow Rose - KQM](https://keqingmains.com/navia/)　ICD、snapshot、application、infusion、RES Shred、DMG Bonus、Additive Base DMG、ATK buff、Attack SPD、interruption resistance

## [TCL 検証記録](https://library.keqingmains.com/evidence/characters/geo/navia)
