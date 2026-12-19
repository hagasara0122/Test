# ウェンティ

[キャラ一覧・凡例](README.md)

## 付着と例外

[TCL 個別資料](https://library.keqingmains.com/characters/anemo/venti)

[TCL 付着量一覧](https://library.keqingmains.com/resources/compendiums/elemental-gauges)

| 通常 | 重撃 | スキル短押し | 長押し | 爆発 | その他 |
| --- | --- | --- | --- | --- | --- |
| - | 1U | 2U | 2U | DoT: 1U / Elemental Absorption: 1U | C1: 1U |

| 攻撃 | GU | ICD | 元素 | ダメージ区分 | Snapshot |
| --- | --- | --- | --- | --- | --- |
| Normal Attacks / Fully Charged | 1U | — | — | — | — |
| Skill / Tap | 2U | None | Anemo | Skill | - |
| Skill / Hold | 2U | Standard | Anemo | Skill | - |
| Burst / Burst DoT | 1U | 3 hits / 1s | Anemo | Burst | Snapshot |
| Burst / Burst Additional Elemental DMG | 1U | 3 hits / 1s | Absorbed Element | Burst | Snapshot |

## サイトのバフ・デバフ登録内容

[buffs.json](../../buffs.json) の分類。味方対象には本人を含む場合もある。条件と対象は天賦本文で確認する。

| ID | 由来 | 名称 | 対象 | 種類 | 計算キー | 効果・条件 |
| --- | --- | --- | --- | --- | --- | --- |
| 49 | 固有天賦 | 魔女からの贈り物・風を讃えて | 味方 | dmg | dAll | 元素爆発風神の詩によって生成された暴風の目が存在する場合、近くにいるフィールド上キャラクターが拡散または星拡散反応を起こした後の4秒間、そのキャラクターの与えるダメージが50%アップし、ウェンティ自身の暴風の目が与えるダメージも本来の135%となる |
| 50 | 固有天賦 | 魔女からの贈り物・風を讃えて | 自身 | mult | mulbu | 元素爆発風神の詩によって生成された暴風の目が存在する場合、近くにいるフィールド上キャラクターが拡散または星拡散反応を起こした後の4秒間、そのキャラクターの与えるダメージが50%アップし、ウェンティ自身の暴風の目が与えるダメージも本来の135%となる |
| 51 | 命ノ星座 第2重 | 恋い焦がれるそよ風 | 敵 | res | rd風, rd物理 | 高天の歌発動後、敵の風元素耐性と物理耐性-24%、継続時間10秒 |
| 52 | 命ノ星座 第2重 | 恋い焦がれるそよ風 | 自身 | mult | mulsk | 一回押しで元素スキル高天の歌を発動時、本来の300%分のダメージを与える |
| 53 | 命ノ星座 第4重 | 自由の凛風 | 味方 | dmg | d風 | ウェンティが元素スキル高天の歌または元素爆発風神の詩を発動した後、ウェンティとチーム内にいる自身のフィールド上の他のキャラクターの風元素ダメージ+25%、継続時間10秒 |
| 54 | 命ノ星座 第6重 | 抗争の暴風 | 敵 | res | rd風 | 風神の詩のダメージを受けた敵の風元素耐性-20% |
| 55 | 命ノ星座 第6重 | 抗争の暴風 | 自身 | crit | cd | さらに、ウェンティがこれらの敵に与えるダメージの会心ダメージ+100% |
| 1076 | 命ノ星座 第6重 | 抗争の暴風 | 敵 | res | rd炎, rd水, rd雷, rd氷 | 元素変化があった場合、変化した元素の耐性も-20% |

## KQM 攻略記事

記事内検索用の語。味方や装備への言及も含むため、本人の効果とは限らない。

- [Venti Quick Guide - KQM](https://keqingmains.com/q/venti-quickguide/)　snapshot、application、RES Shred、DMG Bonus、ATK buff、EM buff、interruption resistance
- [Venti Guide: Singer of Skyward Sonnets - KQM](https://keqingmains.com/venti/)　snapshot、application、RES Shred、DMG Bonus、ATK buff、EM buff

## [TCL 検証記録](https://library.keqingmains.com/evidence/characters/anemo/venti)

- [Venti autoattack after Elemental Skill faster switching](https://library.keqingmains.com/evidence/characters/anemo/venti#venti-autoattack-after-elemental-skill-faster-switching)
- [Venti 10 Frame Elemental Skill](https://library.keqingmains.com/evidence/characters/anemo/venti#venti-10-frame-elemental-skill)
- [Venti Q Absorbed Element ICD](https://library.keqingmains.com/evidence/characters/anemo/venti#venti-q-absorbed-element-icd)
- [Venti Burst Infusion Elemental Gauge Units](https://library.keqingmains.com/evidence/characters/anemo/venti#venti-burst-infusion-elemental-gauge-units)
- [Venti Burst Anemo Gauge Units](https://library.keqingmains.com/evidence/characters/anemo/venti#venti-burst-anemo-gauge-units)
- [Venti Elemental Absorption Proc Count Correction](https://library.keqingmains.com/evidence/characters/anemo/venti#venti-elemental-absorption-proc-count-correction)
- [C6 Venti Resistance Down Duration](https://library.keqingmains.com/evidence/characters/anemo/venti#c6-venti-resistance-down-duration)
