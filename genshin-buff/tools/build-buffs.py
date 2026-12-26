"""Run from genshin-buff. Attach reviewed catalog classifications to stable buff rows."""
import json,re
from pathlib import Path
from unicodedata import normalize

catalog=json.loads(Path('tools/buff-catalog.json').read_text())
data=json.loads(Path('buffs.json').read_text())
fields={'攻撃力%':'atkP','攻撃力実数値':'atkF','基礎攻撃力実数値':'baseAtk','防御力%':'defP','防御力実数値':'defF','HP%':'hpP','HP実数値':'hpF','元素熟知':'em','会心率':'cr','会心ダメージ':'cd','元素チャージ効率':'er','与える治療効果':'heal','受ける治療効果':'inheal','防御無視':'ign','防御ダウン':'defdn','全ダメージバフ':'dAll','蒸発ダメージバフ':'rxVap','溶解ダメージバフ':'rxMelt','超激化ダメージバフ':'rxAgg','草激化ダメージバフ':'rxSpr'}
for name,key in [('通常攻撃','na'),('重撃','ca'),('落下攻撃','pl'),('元素スキル','sk'),('元素爆発','bu')]:
    for suffix,prefix in [('ダメージバフ','t'),('実数ダメージ加算','f'),('会心率','cr'),('会心ダメージ','cd'),('防御無視','ign'),('特殊乗算','mul'),('天賦倍率アップ','rate')]:
        fields[name+suffix]=prefix+key
for el in [*'炎水雷氷風岩草','物理']:
    for suffix,prefix in [('ダメージバフ','d'),('実数ダメージ加算','flat'),('耐性ダウン','rd'),('会心率','cr'),('会心ダメージ','cd')]:
        fields[el+('' if el=='物理' else '元素')+suffix]=prefix+el
for name in ['星拡散','星電導','開花','超開花','烈開花','月結晶','月感電','月開花','感電','星反応']:
    fields[name+'ダメージバフ']=name
ids={}
for key,r in catalog['effects'].items():
    if r['source']!='キャラ':continue
    i=int(key[1:])
    identity=(r['owner'],r['section'],r['name'],r['position'])
    assert identity not in ids
    ids[identity]=(i,r)
labels={}
for owner,rows in data['c'].items():
    for row in rows:
        i,r=ids.pop((owner,*row[:3]))
        assert row[5]==r['text'] and row[6]==r['scope']
        text=normalize('NFKC',row[5])
        cats=r['categories']
        if len(cats)>1 and '防御無視' in cats:cats=[c for c in cats if c!='防御無視']
        if i==497:cats=['氷元素実数ダメージ加算']
        if i==617:cats=['水元素実数ダメージ加算','氷元素実数ダメージ加算']
        if i in (119,124,366):cats=['元素スキルダメージバフ']
        if i in (120,198,199,303,550):cats=['元素爆発ダメージバフ']
        if i in (244,333):cats=[r['name']+'・固有ダメージバフ']
        if i in [52,403,652]:cats=['元素スキル特殊乗算']
        if i==430:cats=['元素爆発実数ダメージ加算']
        if i==641:cats=['通常攻撃特殊乗算']
        if i==600:cats=['元素爆発特殊乗算']
        if i in [436,441]:cats=['岩元素実数ダメージ加算']
        if i==293:cats+=['元素爆発実数ダメージ加算']
        if i in [203,204,639,640,643]:cats=['通常攻撃実数ダメージ加算']
        if i in [205,206,212,253,585]:cats=['元素スキル実数ダメージ加算']
        if i in [575,587]:cats=['重撃実数ダメージ加算']
        if i==590:cats=[t+'実数ダメージ加算' for t in ['通常攻撃','重撃','落下攻撃']]
        if i==303:cats=['元素爆発実数ダメージ加算']
        if i in [121,210,194]:cats=['元素スキル天賦倍率アップ']
        if i==613:cats=['元素爆発天賦倍率アップ']
        if i==615:cats=['星拡散実数ダメージ加算','水元素実数ダメージ加算','氷元素実数ダメージ加算']
        if i==634:cats=[x+'実数ダメージ加算' for x in ['月感電','月開花','月結晶']]
        if i in (8,9):cats=['通常攻撃特殊乗算','重撃特殊乗算']
        # 発動条件と強化対象が異なる攻撃は、強化される側の種別を使う。
        if i==28:cats=['重撃ダメージバフ']
        if i==29:cats=['重撃会心ダメージ']
        if i==511:cats=['リペルブロー5段・星電導ダメージバフ']
        if i==512:cats=['天輝・星電導ダメージバフ']
        if i==513:cats=['元素爆発ダメージバフ']
        if i==1077:cats=['風元素実数ダメージ加算']
        if i in (195,197):cats=['通常攻撃実数ダメージ加算','元素爆発実数ダメージ加算']
        if i in (598,601,604,609):cats=['重撃実数ダメージ加算']
        keys=[fields.get(c,c) for c in cats]
        for k,c in zip(keys,cats):labels[k]=c
        pct=re.findall(r'(\d+(?:\.\d+)?)%',text)
        nums=re.findall(r'\d+(?:\.\d+)?',text)
        val=None
        if len(pct)==1:val=float(pct[0])
        elif len(nums)==1 and keys[0] in ['em','atkF','defF','hpF','baseAtk'] and not re.search(r'\d+(秒|層|回|名)',text):val=float(nums[0])
        if i in (23,106,143):val=[float(pct[int('ダメージ' in k)]) for k in keys]
        if r['kind']=='flat' and pct:val=None
        if r['kind']=='mult' and val and '本来' in text:val-=100
        if i in [551,691]:val=100
        if i==1078:val=40
        if i==641:val=-28
        if i==403:val=100
        if i==542:val=50
        if i==569:val=40
        if i==1263:val=[15,30]
        if i in (1277,1283):val=None
        if i in (1278,1279):val=10
        if i==1280:val=300
        if i==1281:val=22.5
        if i==1282:val=90
        if i==1284:val=200
        if i==1287:val=[25,30]
        if i==1285:val=15
        if i==1286:val=30
        meta=dict(id=i,keys=keys,value=val,context=r['context'])
        if r['kind']=='flat' and len(pct)==1:
            hit=re.search(r'(攻撃力|HP上限|防御力|元素熟知)(?:の)?[0-9.]+%',text)
            if hit:
                meta.update(ref={'攻撃力':'atk','HP上限':'hp','防御力':'def','元素熟知':'em'}[hit[1]],ratio=float(pct[0])/100)
        row[7:]=[meta]
assert not ids,ids
data['labels']=labels
Path('buffs.json').write_text(json.dumps(data,ensure_ascii=False,separators=(',',':'))+'\n')
