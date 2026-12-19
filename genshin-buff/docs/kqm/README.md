# 原神の付着・バフ実装用ノート

[自動計算の検証記録・全件CSV](audit/README.md)

サイト登録131件（旅人は元素別）。[KQM攻略記事](https://keqingmains.com/) と [Theorycrafting Library](https://library.keqingmains.com/) を調べ、キャラ別に出典をまとめた。攻略記事は125件に対応。TCLの[付着量一覧](https://library.keqingmains.com/resources/compendiums/elemental-gauges)は84件、個別の攻撃表を含めると85件に表データがある。残る46件では記事本文から拾えた条件のみを使い、未確認の数値を補完しない。ドールは英語名との対応未確認。

## 付着しない攻撃の例

| キャラ | 対象 | 判定 |
| --- | --- | --- |
| [閑雲](xianyun.md) | Skyladder | 0U。落下の衝撃波は1U |
| [リネ](lyney.md)・[旅人・水](traveler-hydro.md) | 霊息の棘 | 0U。本体とは別判定 |
| [シュヴルーズ](chevreuse.md)・[リネット](lynette.md) | 迸発の刃 | 0U |
| [ナヴィア](navia.md) | ウーシア追撃 | 岩付着なし。結晶を起こさない |
| [ニコ](nicole.md) | 爆発の追加攻撃 | 元素ダメージだが付着・反応なし |
| [リサ](lisa.md) | 爆発召喚時 | 付着なし。継続部分は1U |
| [モナ](mona.md) | 短押しスキルの発動時 | 水付着なし。虚影の攻撃と分ける |
| [エウルア](eula.md) | 光臨の剣 | 物理。氷付着なし |

## 計算するときの読み方

- GUは元素量。1Uなどは付着元の値で、敵に残る量や反応による消費量とは区別する。GU欄の0U・Noneは付着なし。空欄、横線、未掲載は未判定。通常・重撃は元素変化、天賦、命ノ星座の条件も確認する。
- ICD欄のNoneは付着クールタイムなし。Standardは通常、初回付着後に2.5秒経過または追加3ヒットで再付着できる。敵とICD共有グループごとに管理する。個別の秒数・ヒット数や注記を優先する。粒子生成や追撃発生の間隔は別に扱う。
- Snapshot・On Castは発動時などに固定、Dynamicは動的参照。固定の対象に含まれないバフもある。Noteや星印はリンク先で条件を読む。攻撃名と表の値は照合のため原語を残した。
- バフ表は取得時点の [buffs.json](../../buffs.json) の c 以下から抜粋。atk・def・hp・emは能力値、critは会心、dmgはダメージボーナス、flatは基礎ダメージ加算、resは耐性関連。種類だけで計算式を確定せず、ID、計算キーと天賦本文を照合する。同じ説明でも対象や条件で登録行が分かれる。
- 攻略記事の検索語にはチーム例や武器も含む。検証記録には過去バージョンの挙動もある。表は機械抽出、冒頭の補足は選択した論点の要約。全攻撃・全バフを個別に検証した資料ではない。食い違いはキャラ、攻撃段、凸、記事の版、検証記録を確認してから実装する。

## キャラ別索引

個別の攻撃行はTCLのGU・ICD表から抽出した行数。0件でも本文に補足がある場合がある。

| キャラ | 付着一覧 | 個別の攻撃行 | バフ登録行 | 攻略記事 |
| --- | --- | --- | --- | --- |
| [ニコ](nicole.md) | — | 0 | 7 | 2 |
| [ドゥリン](durin.md) | — | 0 | 11 | 2 |
| [マーヴィカ](mavuika.md) | — | 0 | 9 | 2 |
| [アルレッキーノ](arlecchino.md) | ○ | 1 | 5 | 2 |
| [リネ](lyney.md) | ○ | 4 | 4 | 2 |
| [ディシア](dehya.md) | ○ | 5 | 7 | 2 |
| [宵宮](yoimiya.md) | ○ | 5 | 6 | 2 |
| [胡桃](hu-tao.md) | ○ | 2 | 6 | 2 |
| [クレー](klee.md) | ○ | 9 | 7 | 2 |
| [ディルック](diluc.md) | ○ | 6 | 5 | 2 |
| [旅人・炎](traveler-pyro.md) | — | 0 | 10 | 2 |
| [嘉明](gaming.md) | ○ | 2 | 5 | 2 |
| [シュヴルーズ](chevreuse.md) | ○ | 7 | 4 | 2 |
| [トーマ](thoma.md) | ○ | 3 | 2 | 2 |
| [煙緋](yanfei.md) | ○ | 8 | 4 | 2 |
| [辛炎](xinyan.md) | ○ | 3 | 4 | 1 |
| [ベネット](bennett.md) | ○ | 5 | 4 | 2 |
| [香菱](xiangling.md) | ○ | 5 | 3 | 2 |
| [アンバー](amber.md) | ○ | 3 | 4 | 2 |
| [ヴォジャニーツァ](vodyanitsa.md) | — | 0 | 12 | 2 |
| [コロンビーナ](columbina.md) | — | 0 | 15 | 2 |
| [ムアラニ](mualani.md) | — | 0 | 6 | 2 |
| [シグウィン](sigewinne.md) | — | 0 | 7 | 2 |
| [フリーナ](furina.md) | ○ | 5 | 6 | 2 |
| [ヌヴィレット](neuvillette.md) | ○ | 7 | 3 | 2 |
| [ニィロウ](nilou.md) | ○ | 5 | 8 | 2 |
| [夜蘭](yelan.md) | ○ | 3 | 3 | 2 |
| [神里綾人](kamisato-ayato.md) | ○ | 3 | 4 | 2 |
| [珊瑚宮心海](sangonomiya-kokomi.md) | ○ | 8 | 5 | 2 |
| [タルタリヤ](tartaglia.md) | ○ | 17 | 0 | 2 |
| [モナ](mona.md) | ○ | 13 | 14 | 2 |
| [アイノ](aino.md) | — | 0 | 4 | 2 |
| [ダリア](dahlia.md) | — | 0 | 0 | 2 |
| [キャンディス](candace.md) | ○ | 4 | 3 | 2 |
| [行秋](xingqiu.md) | ○ | 3 | 3 | 2 |
| [バーバラ](barbara.md) | ○ | 9 | 1 | 2 |
| [アーロイ](aloy.md) | ○ | 4 | 5 | 2 |
| [オデット](odette.md) | — | 0 | 9 | 2 |
| [サンドローネ](sandrone.md) | — | 0 | 8 | 2 |
| [ローエン](lohen.md) | — | 0 | 8 | 2 |
| [スカーク](skirk.md) | — | 0 | 5 | 2 |
| [エスコフィエ](escoffier.md) | — | 0 | 3 | 2 |
| [シトラリ](citlali.md) | — | 0 | 9 | 2 |
| [リオセスリ](wriothesley.md) | ○ | 1 | 11 | 2 |
| [申鶴](shenhe.md) | ○ | 4 | 7 | 2 |
| [神里綾華](kamisato-ayaka.md) | ○ | 2 | 4 | 2 |
| [甘雨](ganyu.md) | ○ | 4 | 4 | 2 |
| [エウルア](eula.md) | ○ | 5 | 4 | 2 |
| [七七](qiqi.md) | ○ | 2 | 7 | 2 |
| [シャルロット](charlotte.md) | ○ | 5 | 4 | 2 |
| [フレミネ](freminet.md) | ○ | 2 | 5 | 2 |
| [ミカ](mika.md) | ○ | 2 | 2 | 2 |
| [レイラ](layla.md) | ○ | 4 | 4 | 2 |
| [重雲](chongyun.md) | ○ | 2 | 2 | 2 |
| [ディオナ](diona.md) | ○ | 6 | 7 | 2 |
| [ガイア](kaeya.md) | ○ | 2 | 1 | 2 |
| [リサ](lisa.md) | ○ | 8 | 2 | 2 |
| [北斗](beidou.md) | ○ | 5 | 7 | 2 |
| [フィッシュル](fischl.md) | ○ | 8 | 2 | 2 |
| [レザー](razor.md) | ○ | 4 | 8 | 2 |
| [久岐忍](kuki-shinobu.md) | ○ | 2 | 3 | 2 |
| [ドリー](dori.md) | ○ | 3 | 2 | 2 |
| [セトス](sethos.md) | — | 0 | 5 | 2 |
| [オロルン](ororon.md) | — | 0 | 4 | 2 |
| [イアンサ](iansan.md) | — | 0 | 6 | 2 |
| [アリョーシャ](alyosha.md) | — | 0 | 5 | 2 |
| [フリンズ](flins.md) | — | 0 | 9 | 2 |
| [八重神子](yae-miko.md) | ○ | 2 | 9 | 2 |
| [刻晴](keqing.md) | ○ | 5 | 4 | 2 |
| [雷電将軍](raiden-shogun.md) | ○ | 4 | 5 | 2 |
| [セノ](cyno.md) | ○ | 3 | 8 | 2 |
| [クロリンデ](clorinde.md) | — | 0 | 8 | 2 |
| [ヴァレサ](varesa.md) | — | 0 | 9 | 2 |
| [イネファ](ineffa.md) | — | 0 | 5 | 2 |
| [バレリー](valeriy.md) | — | 0 | 6 | 0 |
| [ミティヤ](mitya.md) | — | 0 | 8 | 0 |
| [早柚](sayu.md) | ○ | 4 | 3 | 2 |
| [スクロース](sucrose.md) | ○ | 8 | 6 | 2 |
| [鹿野院平蔵](shikanoin-heizou.md) | ○ | 3 | 5 | 2 |
| [ファルザン](faruzan.md) | ○ | 5 | 4 | 2 |
| [リネット](lynette.md) | ○ | 5 | 3 | 2 |
| [藍硯](lan-yan.md) | — | 0 | 2 | 2 |
| [イファ](ifa.md) | — | 0 | 6 | 2 |
| [ヤフォダ](jahoda.md) | — | 0 | 3 | 2 |
| [プルーネ](prune.md) | — | 0 | 7 | 2 |
| [楓原万葉](kaedehara-kazuha.md) | ○ | 7 | 4 | 2 |
| [ウェンティ](venti.md) | ○ | 5 | 8 | 2 |
| [ジン](jean.md) | ○ | 2 | 2 | 2 |
| [魈](xiao.md) | ○ | 1 | 6 | 2 |
| [放浪者](wanderer.md) | ○ | 6 | 4 | 2 |
| [閑雲](xianyun.md) | ○ | 3 | 6 | 2 |
| [チャスカ](chasca.md) | — | 0 | 2 | 2 |
| [夢見月瑞希](yumemizuki-mizuki.md) | — | 0 | 12 | 2 |
| [ファルカ](varka.md) | — | 0 | 8 | 2 |
| [ヴェスナ](vesna.md) | — | 0 | 8 | 0 |
| [雲菫](yun-jin.md) | ○ | 4 | 4 | 2 |
| [ゴロー](gorou.md) | ○ | 4 | 7 | 2 |
| [凝光](ningguang.md) | ○ | 7 | 1 | 2 |
| [荒瀧一斗](arataki-itto.md) | ○ | 1 | 5 | 2 |
| [ノエル](noelle.md) | ○ | 3 | 3 | 2 |
| [鍾離](zhongli.md) | ○ | 4 | 5 | 2 |
| [アルベド](albedo.md) | ○ | 4 | 15 | 2 |
| [ナヴィア](navia.md) | ○ | 4 | 8 | 2 |
| [千織](chiori.md) | ○ | 0 | 2 | 2 |
| [カチーナ](kachina.md) | — | 0 | 3 | 2 |
| [シロネン](xilonen.md) | — | 0 | 11 | 2 |
| [兹白](zibai.md) | — | 0 | 9 | 2 |
| [イルーガ](illuga.md) | — | 0 | 11 | 2 |
| [リンネア](linnea.md) | — | 0 | 13 | 2 |
| [ティナリ](tighnari.md) | ○ | 6 | 6 | 2 |
| [コレイ](collei.md) | ○ | 4 | 2 | 2 |
| [ナヒーダ](nahida.md) | ○ | 4 | 9 | 2 |
| [ヨォーヨ](yaoyao.md) | ○ | 3 | 2 | 2 |
| [アルハイゼン](alhaitham.md) | ○ | 3 | 6 | 2 |
| [カーヴェ](kaveh.md) | ○ | 2 | 4 | 2 |
| [白朮](baizhu.md) | ○ | 2 | 7 | 2 |
| [綺良々](kirara.md) | ○ | 4 | 3 | 2 |
| [エミリエ](emilie.md) | — | 0 | 6 | 2 |
| [キィニチ](kinich.md) | — | 0 | 5 | 2 |
| [ラウマ](lauma.md) | — | 0 | 12 | 2 |
| [ネフェル](nefer.md) | — | 0 | 9 | 2 |
| [ロサリア](rosaria.md) | ○ | 2 | 4 | 2 |
| [九条裟羅](kujou-sara.md) | ○ | 5 | 3 | 2 |
| [旅人・水](traveler-hydro.md) | — | 2 | 5 | 2 |
| [旅人・氷](traveler-cryo.md) | — | 0 | 9 | 0 |
| [旅人・雷](traveler-electro.md) | ○ | 2 | 5 | 1 |
| [旅人・風](traveler-anemo.md) | ○ | 5 | 4 | 1 |
| [旅人・岩](traveler-geo.md) | ○ | 2 | 2 | 1 |
| [旅人・草](traveler-dendro.md) | ○ | 5 | 6 | 2 |
| [ドール](doll.md) | — | 0 | 0 | 0 |
| [アナスターシャ](anastasya.md) | — | 0 | 9 | 0 |
