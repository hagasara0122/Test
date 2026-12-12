import json,re,glob,os,collections
from overrides import FORCE,SUP
FOUND=set()
N=r'[0-9０-９][0-9０-９.,]*\s*[%％]?(?:[/／][0-9０-９][0-9０-９.,]*\s*[%％]?)*'
P=r'\s*[+＋]\s*'
M=r'\s*[-－‐−]\s*'
LUN=r'(?:月感電|月開花|月結晶|星電導|星拡散|月反応|星反応)'
R=r'(?:'+LUN[3:-1]+r'|蒸発|溶解|過負荷|超電導|感電|拡散|結晶|燃焼|超開花|烈開花|開花|超激化|草激化|激化|元素反応|反応)'
UPW=r'(?:アップ|上昇|増加|強化)'
DNW=r'(?:ダウン|低下|減少)'
ADV=r'(?:(?:それぞれ|さらに|更に|追加で|より|も)\s*)*'
UP=r'(?:'+P+N+r'|(?:が|を|は)?\s*'+ADV+r'(?:'+P+r')?(?:'+N+r')?\s*'+UPW+r'|(?:が|は)\s*'+ADV+P+N+r')'
DN=r'(?:'+M+N+r'|(?:が|を|は)?\s*'+ADV+r'(?:'+M+r')?(?:'+N+r')?\s*'+DNW+r'|(?:が|は)\s*'+ADV+M+N+r')'
pats=[
 ('mult', r'(?:本来|元)の[0-9０-９.%％/／]+分(?:のダメージ(?:を与える)?|アップ)'),
 ('mult', r'ダメージが(?:本来|元)の'+N+r'分'+UPW),
 ('dmg', r'与えるダメージおよび[^。、\n]{0,8}?'+UPW),
 ('ign', r'防御力(?:の)?(?:を)?(?:'+N+r')?(?:を)?無視'),
 ('res', r'(?:[炎水氷雷草風岩]元素|物理|全元素|元素|対応する元素)?耐性'+DN),
 ('defdn', r'防御力'+DN),
 ('atk', r'(?:攻撃力|HP上限|防御力|元素熟知)(?:の)?'+N+r'分の攻撃力'+UP),
 ('def', r'(?:攻撃力|HP上限|防御力|元素熟知)(?:の)?'+N+r'分の防御力'+UP),
 ('hp', r'(?:攻撃力|HP上限|防御力|元素熟知)(?:の)?'+N+r'分のHP上限'+UP),
 ('atk', r'攻撃力が、?[^。\n]{0,24}?(?:攻撃力|HP上限|防御力|元素熟知)の'+N+r'分'+UPW),
 ('em', r'元素熟知が、?[^。\n]{0,24}?(?:攻撃力|HP上限|防御力|元素熟知)の'+N+r'分'+UPW),
 ('def', r'防御力が、?[^。\n]{0,24}?(?:攻撃力|HP上限|防御力|元素熟知)の'+N+r'分'+UPW),
 ('hp', r'HP上限が、?[^。\n]{0,24}?(?:攻撃力|HP上限|防御力|元素熟知)の'+N+r'分'+UPW),
 ('flat', r'(?:攻撃力|HP上限|防御力|元素熟知)(?:の)?'+N+r'分(?:の)?[^。、\n]{0,16}?'+UPW),
 ('flat', r'ダメージ(?:増加|アップ)量'),
 ('mult', r'(?:ダメージ|倍率)(?:は|が)?(?:通常の|元の)?[0-9０-９.]+倍'),
 ('mult', r'基礎ダメージ'+UP),
 ('react', R+r'(?:反応)?(?:の|による|で与える)?(?:ダメージ|反応ダメージ)(?:ボーナス)?'+UP),
 ('crit', r'会心(?:率|ダメージ)'+UP),
 ('em', r'元素熟知'+UP),
 ('hp', r'HP上限'+UP),
 ('def', r'(?<!敵の)防御力'+UP),
 ('atk', r'基礎攻撃力'+UP),
 ('atk', r'攻撃力'+UP),
 ('dmg', r'(?:'+R+r')?(?:反応)?ダメージ(?:が|は)?\s*'+ADV+r'(?:'+N+r')?\s*向上'),
 ('dmg', r'(?<!受ける)(?:与える|[炎水氷雷草風岩]元素|物理|通常攻撃|重撃|落下攻撃|元素スキル|元素爆発|全元素)?ダメージ(?:バフ)?'+UP),
]
cre=[(k,re.compile(p)) for k,p in pats]
# 個別の例外（自動判定のルールには含めない）
MAN={('アンバー','命ノ星座 第2重'):[('追加で200%のダメージを与える','dmg')],('煙緋','通常攻撃'):[('重撃の範囲とダメージが強化される','tmul')]}
OV={('宵宮','元素スキル'),('リオセスリ','元素スキル'),('放浪者','元素スキル'),('ドゥリン','固有天賦（突破4）')}
EXH={('宵宮','命ノ星座 第6重'),('放浪者','命ノ星座 第6重')}
def mark(text,cnt,tbl=False,ov=False,exh=False,res=()):
    if '{' in text: return text
    spans=[]
    fixed=[]
    DET={}
    for r_ in res:
        ph,kk=r_[0],r_[1]
        j=text.find(ph)
        if j>=0:
            fixed.append((j,j+len(ph),kk)); FOUND.add(ph)
            if len(r_)>2: DET[(j,j+len(ph))]=r_[2]
    spans=list(fixed)
    for pri,(k,c) in enumerate(cre):
        for m in c.finditer(text):
            s,e=m.span()
            if any(not(e<=a or s>=b) for a,b,_ in spans): continue
            if exh and re.match(r'(?:本来|元)の',m.group(0)): continue
            if k=='dmg' and re.search(r'会心|受ける',text[max(0,s-3):s+2]): continue
            spans.append((s,e,k))
    ext=[]
    for s_,e_,k in spans:
        if (s_,e_,k) in fixed: ext.append((s_,e_,k));continue
        TOK=r'(?!時の|際の|時、)[^、。\n：:「」（）()ぁ-ゖ・\s+＋%％][^、。\n：:「」（）()ぁ-ゖ\s+＋%％]{0,24}'
        m=re.search(r'((?:'+TOK+r'(?:(?<!時)(?<!場合)(?<!後)(?<!間)(?<!中)(?<!内)(?<!以上)(?<!以下)(?<!毎)(?<!際)、'+TOK+r')*(?:の|による|における|が与える|の与える|と|が|は、|は|を|および)){1,5})$',text[max(0,s_-90):s_])
        ns=s_-len(m.group(1)) if m else s_
        m2=re.search(r'((?:(?:[炎水氷雷草風岩]元素|物理|通常攻撃|重撃|落下攻撃|元素スキル|元素爆発|燃焼|過負荷|超電導|星電導|感電|月感電|氷砕き|氷元素拡散|拡散|星拡散|開花|月開花|超開花|烈開花|月結晶|蒸発|溶解)(?:耐性|反応)?、)+)$',text[max(0,ns-60):ns])
        if m2: ns-=len(m2.group(1))
        if any(not(e2<=ns or s2>=s_) for s2,e2,_ in spans if (s2,e2)!=(s_,e_)): ns=s_
        ext.append((ns,e_,k))
    spans=ext
    spans.sort()
    out=[];last=0
    for s,e,k in spans:
        if k is None: continue
        isfix=(s,e,k) in fixed
        seg=text[s:e]
        sent=text[max(text.rfind('。',0,s),text.rfind('\n',0,s))+1:text.find('。',e) if text.find('。',e)>=0 else len(text)]
        if k=='dmg' and not isfix and not re.search(r'[0-9０-９][0-9０-９.]*\s*[%％]',seg):
            pst=max(text.rfind('\n\n',0,s),0);pe=text.find('\n\n',e);pe=len(text) if pe<0 else pe
            para=text[pst:pe]
            if tbl or re.search(r'(?:攻撃力|HP上限|防御力|元素熟知)(?:の)?[0-9０-９.]+\s*[%％]分|(?:攻撃力|HP上限|防御力|元素熟知)(?:の[0-9０-９.]+\s*[%％])?を(?:基準|基|素)に|(?:攻撃力|HP上限|防御力|元素熟知)に基づ',para): k='flat'
        if ov and not isfix and k in('dmg','flat'): k='mult'
        if not isfix and k in('dmg','react') and re.search(r'[+＋]\s*[0-9０-９]',seg) and not re.search(r'[%％]',seg): k='flat'
        pst2=max(text.rfind('\n\n',0,s),0);pe2=text.find('\n\n',e);pe2=len(text) if pe2<0 else pe2
        TR=r'(?:燃焼|過負荷|(?<!星)超電導|(?<!月)感電|氷砕き|(?<!星)拡散|超開花|烈開花|列開花|(?<![超烈列月])開花)'
        NM=r'(?:'+LUN+r'|'+TR+r'|蒸発|溶解|水元素結晶|結晶|激化|超激化|草激化|原激化)'
        LST=NM+r'(?:反応)?(?:(?:、|と|および|または|/)'+NM+r'(?:反応)?)*(?:の|による|で与える|を起こした時に与える)?(?:反応)?(?:基礎)?ダメージ'
        def fl(x):
            q=''.join(m.group(0) for m in re.finditer(LST,x))
            f=''
            if re.search(LUN,q): f+='l'
            if re.search(TR,q): f+='t'
            if re.search(r'蒸発|溶解',q): f+='a'
            return f
        if k in('ign','defdn'): t='n'
        elif k in('dmg','mult') and re.match(r'(?:基礎)?ダメージ',seg) and re.search(LUN+r'(?:反応)?(?:の|による)?(?:与える)?(?:基礎)?ダメージ',text[pst2:pe2]): t='l'
        else:
            t=fl(seg)
            if not t and not re.search(NM,seg):
                t=fl(sent)
                if not t and re.search(LUN+r'(?:反応)?(?:の|による)?(?:基礎)?場合',sent): t='l'
            t=t or 'n'
        if k in('res','defdn'): pass
        if '向上' in seg: k,t='up','l'
        elif k=='dmg' and t=='l' and re.search(r'[炎水氷雷草風岩]元素ダメージ',seg): t='n'
        if isfix and (s,e) in DET:
            if len(DET[(s,e)])>1: t=DET[(s,e)][1]
            out.append(text[last:s]);out.append(('{%s|%s|%s|%s}'%(k,t,seg,DET[(s,e)][0])) if DET[(s,e)][0] else ('{%s|%s|%s}'%(k,t,seg)))
        else: out.append(text[last:s]);out.append('{%s|%s|%s}'%(k,t,seg));last=e;cnt[k]+=1;cnt['L' if t=='l' else 'N']+=1
    out.append(text[last:])
    return ''.join(out)
cnt=collections.Counter()
for f in sorted(glob.glob('clean/data-*.json')):
    d=json.load(open(f))
    for c,v in d.items():
        for t in v['tal']:
            tk={'通常攻撃':'n','元素スキル':'s','元素爆発':'b'}.get(t['t'])
            tb=bool(tk and tk in v['tl'] and any(re.search(r'ダメージ(?:アップ|増加)',r[0]) and re.search(r'攻撃力|HP|防御力|元素熟知',r[0]+str(r[1][0])) for r in v['tl'][tk]['rows']))
            rs=[(x[2],x[3])+((x[4:],) if len(x)>4 else ()) for x in FORCE if x[0]==c and (x[1] is None or x[1] in t['t'])]+[(ph,None) for cc,tt,ph in SUP if cc==c and (tt is None or tt in t['t'])]
            t['full']=mark(t['full'],cnt,tb,(c,t['t']) in OV,(c,t['t']) in EXH,rs)
    open('genshin-buff/'+os.path.basename(f),'w').write(json.dumps(d,ensure_ascii=False,separators=(',',':')))
print(cnt)
miss=[x[2] for x in FORCE if x[2] not in FOUND]+[x[2] for x in SUP if x[2] not in FOUND]
print('NOT FOUND:',miss)
