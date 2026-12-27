"""Run in genshin-buff with Python Playwright and Chromium. Never changes saved browser data."""
from pathlib import Path
import http.server
import json
import shutil
import threading
from playwright.sync_api import sync_playwright


class Site(http.server.SimpleHTTPRequestHandler):
    def log_message(self,*args):
        pass


with http.server.ThreadingHTTPServer(('127.0.0.1',0),Site) as server, sync_playwright() as pw:
    threading.Thread(target=server.serve_forever,daemon=True).start()
    browser=pw.chromium.launch(executable_path=shutil.which('chromium') or '/opt/pw-browsers/chromium-1243/chrome-linux64/chrome')
    page=browser.new_page(has_touch=True,viewport={'width':375,'height':812})
    # 項目タブで隠れた欄も操作できるよう、既存の検証では全欄を表示する（項目タブ自体は test-kqm.py で確認）
    page.add_init_script("addEventListener('DOMContentLoaded',()=>{const s=document.createElement('style');s.id='allsec';s.textContent='#aPan[data-sec] .asec{display:block!important}';document.head.append(s)})")
    errors=[]
    page.on('pageerror',lambda exc:errors.append(str(exc)))
    page.set_default_timeout(5000)
    html=Path('index.html').read_text().replace('function bAct(x,',
        'Object.assign(window,{AS,DATA,optPlan,optRead,optSet,optMax,aCalc,aDmg,hits:()=>ADP,aRender,OPT:()=>OPTB,gaLoad});function bAct(x,')
    page.route('**/',lambda route:route.fulfill(content_type='text/html',body=html))
    pieces=[]
    for i in range(2):
        for j,m in enumerate(['HP','攻撃力','攻撃力%','攻撃力%','会心ダメージ']):
            pieces.append(dict(id=str(i*5+j),n=str(j),j=j,r=5,l=20,m=m,
                set=['剣闘士のフィナーレ','絶縁の旗印'][i],
                s=[['会心率',3.89 if i else 2.72]]+[[None,0]]*3))
    page.add_init_script('localStorage.gart=JSON.stringify('+json.dumps(dict(v=1,p=pieces,k=[]))+')')
    page.goto('http://127.0.0.1:'+str(server.server_port),wait_until='networkidle')
    page.click('#vt-auto')
    page.click('.apick[data-p="c"]')
    page.locator('#aPkG .apki[data-n="ドゥリン"]').click()
    # Manual rate must match editing the underlying talent percentages.
    page.evaluate("""()=>{
      const x=AS.s[0],old=x.man,tl=DATA[x.c].tl,n=tl.n.rows,s=tl.s.rows;
      function run(p,rate){
        x.man={rate,mul:20,rateTo_atk_hp:1};
        tl.n.rows=[['1段ダメージ',Array(15).fill((50+p)+'%')]];
        tl.s.rows=['HP','防御力','元素熟知','攻撃力'].map((stat,i)=>['スキルダメージ'+i,Array(15).fill((20+p)+'%'+stat+(i===3?'+10%HP':''))]);
        aDmg();
        return hits().filter(g=>g.g<2).flatMap(g=>g.r.map(r=>r[2]));
      }
      try {
        const actual=run(0,30),expected=run(30,0);
        if(actual.length!==5||JSON.stringify(actual)!==JSON.stringify(expected))throw Error(JSON.stringify({actual,expected}));
      } finally {x.man=old;tl.n.rows=n;tl.s.rows=s;aDmg()}
    }""")
    page.evaluate("""()=>{
      const t=DATA[AS.s[0].c].tl.s;
      window.oldRows=t.rows;
      t.rows=[['スキルダメージ',Array(15).fill('50%攻撃力+20%HP')]];
      aDmg()
    }""")
    field=page.locator('[data-man="rate"]')
    field.fill('30');field.blur()
    page.locator('#rateDialog button',has_text='HP').click()
    assert '攻撃力50%＋HP50%' in page.inner_text('#aDm')
    page.click('[data-rate-group]')
    page.locator('#rateDialog button',has_text='攻撃力').click()
    assert '攻撃力80%＋HP20%' in page.inner_text('#aDm')
    field.fill('');field.blur()
    page.evaluate("()=>{DATA[AS.s[0].c].tl.s.rows=oldRows;AS.s[0].man={};aRender()}")
    # Compare the optimizer against the unmodified display path for every supported row.
    checks=page.evaluate("""()=>{
      const original=AS.s,result={};
      try {
        for(const c of ['シロネン','ヌヴィレット','ミティヤ','胡桃','モナ','雷電将軍','アナスターシャ','ドゥリン']){
          AS.s=structuredClone(original);
          const x=AS.s[0];x.c=c;x.w=c==='胡桃'?'護摩の杖':null;
          aDmg();
          result[c]=hits().filter(p=>p.g<3).flatMap(p=>p.r.map(([name,h,nc,cc],index)=>{
            const {hit,mains}=optPlan({g:p.g,index},'crit');
            if(hit.normal!==nc||hit.crit!==cc||mains.has('会心率'))throw Error(c+name);
            return [name,[...mains].slice(2,-1)];
          }))
        }
        AS.s=structuredClone(original);
        AS.s[0].c='シロネン';
        Object.assign(AS.s[1],{c:'重雲',inf:{on:true}});
        aDmg();
        result.infused=hits().find(p=>p.g===0).r.map(([name,h,nc,cc,el,ty])=>[name,el,ty]);
        AS.s=structuredClone(original);
        AS.s[0].rx='amp1';
        result.vape=[...optPlan({g:1,index:0},'crit').mains];
        AS.s[0].rx='';
        const plan=optPlan({g:0,index:0},'expected'),x=AS.s[0],scores=[];
        // Each of the 32 possible outfits has four gladiator pieces, two pairs or four emblem pieces, etc.
        for(let mask=0;mask<32;mask++){
          x.p=plan.pools.map((pool,j)=>pool[(mask>>j)&1].p);
          x.st=optSet(x.p);x.ae={};aDmg();
          const [,,nc,cc]=hits()[0].r[0],rate=aCalc(x).sum('cr')/100;
          scores.push(Math.round(nc+(cc-nc)*rate))
        }
        result.best=scores.sort((a,b)=>b-a).slice(0,3);
        return result
      }finally{AS.s=original;aDmg()}
    }""")
    blade=[stats for name,stats in checks['シロネン'] if name.startswith('ブレードハント')]
    assert blade==[['岩元素ダメージ','防御力%']]*7
    assert [stats for name,stats in checks['シロネン'] if '落下' in name and 'ブレードハント' not in name]==[['物理ダメージ','防御力%']]*3
    assert [(el,ty) for name,el,ty in checks['infused'] if name.startswith('ブレードハント')]==[('岩','na')]*4+[('岩','pl')]*3
    assert all(el=='氷' for name,el,ty in checks['infused'] if 'ブレードハント' not in name)
    assert any('衡平' in name and stats==['水元素ダメージ','HP%'] for name,stats in checks['ヌヴィレット'])
    assert any('星電導' in name and '元素熟知' in stats for name,stats in checks['ミティヤ'])
    assert 'HP%' in checks['胡桃'][0][1]
    assert all('元素チャージ効率' in checks[c][0][1] for c in ['モナ','雷電将軍'])
    assert checks['ドゥリン'][0][1]==['物理ダメージ','攻撃力%']
    assert '元素熟知' in checks['vape'] and '炎元素ダメージ' in checks['vape']
    # 探索中に別タブへ移っても続く（キャラ枠・項目・サイト上部のタブ、裏のブラウザタブ）
    many=[dict(id='m'+str(i),n='m',j=i%5,r=5,l=20,m=['HP','攻撃力','攻撃力%','攻撃力%','会心ダメージ'][i%5],set='剣闘士のフィナーレ',s=[['会心率',2.72+.39*(i//5%4)]]+[[None,0]]*3) for i in range(45)]
    keep=page.evaluate('v=>{const k=gaLoad().p;gaLoad().p=v;return k}',many)
    page.click('#optBox summary');page.wait_for_selector('#optMode + .ddb')
    page.click('#optSpeed + .ddb');page.locator('.ddl:not([hidden]) button').get_by_text('対象内の全組み合わせ').click()
    done=lambda:page.evaluate('OPT().querySelector("progress").value')
    page.click('.optStart');page.wait_for_timeout(150)
    page.click('#at1');page.wait_for_timeout(100);assert page.locator('#optBox').count()==0
    a=done();page.wait_for_timeout(500);b=done();assert b>a,(a,b)
    # 裏のブラウザタブ：間引かれる setTimeout を使わずに進む
    page.evaluate("()=>{Object.defineProperty(document,'hidden',{configurable:true,get:()=>true})}");page.wait_for_timeout(50)
    page.evaluate("()=>{window.st0=setTimeout;window.setTimeout=(f,t,...r)=>st0(f,Math.max(1000,t||0),...r)}")
    a=done();page.wait_for_timeout(500);c=done();assert c-a>20,(a,c)
    page.evaluate("()=>{window.setTimeout=st0;delete document.hidden}")
    page.click('#vt-char') if page.locator('#vt-char').count() else None
    page.wait_for_timeout(200);page.click('#vt-auto')
    page.click('.atab#at0');page.wait_for_selector('.optRank',timeout=90000)
    assert '完了' in page.inner_text('.optStatus') and '59,049 / 59,049' in page.inner_text('.optStatus'),page.inner_text('.optStatus')
    # 結果も別タブから戻って残る
    top=page.locator('.optRank summary b').all_inner_texts();page.click('#at1');page.click('#at0')
    assert page.locator('.optRank summary b').all_inner_texts()==top
    # 計算の設定が変わったら中止し、理由を示す
    page.click('.optStart');page.wait_for_timeout(100);page.evaluate('AS.e.lv=80;aRender()')
    assert '中止しました' in page.inner_text('.optStatus') and not page.locator('.optStart').is_disabled()
    page.evaluate('v=>{AS.e.lv=90;gaLoad().p=v}',keep);page.evaluate('aRender()')
    page.evaluate("document.querySelector('#optBox').open=false");page.wait_for_timeout(100)
    saved=page.evaluate('localStorage.gart')
    page.click('#optBox summary')
    page.wait_for_selector('#optMode + .ddb')
    assert page.evaluate('document.documentElement.scrollWidth')==375
    page.click('#optMode + .ddb')
    page.locator('.ddl:not([hidden]) button').get_by_text('期待値',exact=False).click()
    page.click('#optSpeed + .ddb')
    page.locator('.ddl:not([hidden]) button').get_by_text('対象内の全組み合わせ').click()
    before=page.evaluate('JSON.stringify(AS)')
    page.click('.optStart')
    page.wait_for_selector('.optRank')
    assert '32 / 32' in page.inner_text('.optStatus')
    assert checks['best']==[int(n.replace(',','')) for n in page.locator('.optRank summary b').all_inner_texts()]
    assert before==page.evaluate('JSON.stringify(AS)')
    assert page.locator('.optRank').count()==3
    result=page.locator('.optRank summary b').first.inner_text()
    # 反映の確認はサイト共通のダイアログ（キャンセルで変更なし）
    page.locator('[data-opt-apply="0"]').click()
    cf=page.locator('dialog.siteCfm');assert cf.is_visible() and 'この聖遺物セットに変更しますか？' in cf.inner_text()
    box=cf.bounding_box();assert box['x']>=0 and box['x']+box['width']<=375,box
    page.screenshot(path='/tmp/claude-0/s/064940210307/scratchpad/cfm.png')
    cf.locator('[data-cfm="no"]').click();page.wait_for_timeout(100)
    assert page.locator('dialog.siteCfm').count()==0 and before==page.evaluate('JSON.stringify(AS)')
    page.locator('[data-opt-apply="0"]').click()
    page.locator('dialog.siteCfm [data-cfm="ok"]').click()
    page.wait_for_timeout(200)
    assert page.evaluate('Math.round(optPlan({g:0,index:0},"expected").hit.expected)')==int(result.replace(',',''))
    assert page.evaluate('localStorage.gart')==saved
    equipped=page.evaluate('JSON.stringify(AS.s[0])')
    page.click('.aoffall')
    assert 'すべて外しますか' in page.inner_text('dialog.siteCfm')
    page.click('dialog.siteCfm [data-cfm="no"]')
    page.wait_for_timeout(150)
    assert page.evaluate('JSON.stringify(AS.s[0])')==equipped
    page.click('.aoffall')
    page.click('dialog.siteCfm [data-cfm="ok"]')
    page.wait_for_timeout(150)
    assert page.evaluate('AS.s[0].p.every(p=>p.off)&&!AS.s[0].st.f&&!AS.s[0].st.t.length&&!AS.s[0].st.o.length')
    page.click('[data-equip]')
    assert page.evaluate('AS.s[0].p')==json.loads(equipped)['p']
    page.evaluate('AS.s[0].p[0].off=true;aRender()')
    assert page.evaluate('document.documentElement.scrollWidth')==375
    page.click('.aoffall:not([data-equip])')
    page.click('dialog.siteCfm [data-cfm="ok"]')
    page.wait_for_timeout(150)
    assert page.evaluate('AS.s[0].p.every(p=>p.off)')
    assert page.evaluate('localStorage.gart')==saved
    # 草叢のオイル：草元素ダメージ+25%。選択して再読み込みしても残る
    page.evaluate("AS.i=0;AS.oil='';aRender()");base=page.evaluate("aCalc(AS.s[1].c?AS.s[1]:AS.s[0]).sum('d草')")
    page.evaluate("document.querySelector('.afcb[data-fdg=oil]').click()")
    page.locator('#fPkG button',has_text='草叢のオイル').click()
    assert page.evaluate("aCalc(AS.s[1].c?AS.s[1]:AS.s[0]).sum('d草')")==base+25
    page.reload(wait_until='networkidle');assert page.evaluate('AS.oil')=='草'
    # 裏バフ：検索・絞り込み・敵の耐性に1回だけ・チームにいると無効・保存
    page.evaluate("document.querySelector('#aSubs [data-sec=add]').click()")
    rd=lambda k:page.evaluate("k=>AS.s.filter(g=>g.c).map(g=>aCalc(g).sum(k))",k)
    page.evaluate("AS.s[0].c='胡桃';AS.s[1].c='フリーナ';AS.back={};aRender()");page.wait_for_timeout(400)
    r0=rd('rd炎');s0=rd('rd水')
    fl=lambda n:page.locator('#bkF input[aria-label="'+n+'"]').click()
    assert page.locator('.bkr').count()==0;fl('選択中');assert '選択中の裏バフはありません' in page.inner_text('#bkL')
    fl('すべて');assert page.locator('.bkr').count()==72;assert page.evaluate("()=>{const l=document.querySelector('#bkL');return l.scrollHeight<=l.clientHeight+1&&getComputedStyle(l).overflowY==='visible'}");print('row',page.locator('.bkr').first.evaluate('e=>e.offsetHeight'))
    page.locator('#backPanel').evaluate('e=>scrollTo(0,e.getBoundingClientRect().top+scrollY-190)');page.wait_for_timeout(200)
    page.screenshot(path='/tmp/claude-0/s/064940210307/scratchpad/back0.png');page.click('#bkReset');assert page.locator('.bkr').count()==0
    for kind in ['キャラ','武器','聖遺物']:
        fl(kind)
        assert page.locator('.bkr').count()>0
        assert page.locator('#bkCount').inner_text()==str(page.locator('.bkr').count())+'件'
    fl('武器');fl('熟知バフ')
    assert '原木刀' in page.inner_text('#bkL') and 'スクロース' not in page.inner_text('#bkL')
    fl('キャラ')
    assert 'スクロース' in page.inner_text('#bkL') and '原木刀' not in page.inner_text('#bkL')
    fl('熟知バフ');fl('キャラ')
    assert page.locator('.bkr').count()==0
    page.fill('#bkQ','しゅゔ');assert page.locator('.bkr').count()==1
    page.locator('[data-back="345"]').check();assert [b-a for a,b in zip(r0,rd('rd炎'))]==[40]*len(r0),(r0,rd('rd炎'))
    page.fill('#bkQ','')
    fl('水元素耐性ダウン')
    assert page.locator('.bkr').count()==7,page.locator('.bkr').count()
    page.locator('[data-back="1076"]').check();page.click('[data-backel="1076"][data-el="水"]')
    assert [b-a for a,b in zip(s0,rd('rd水'))]==[20]*len(s0)
    fl('攻撃力バフ')
    assert page.locator('.bkr').count()==18
    fl('防御デバフ')
    assert page.locator('.bkr').count()==6 and 'マーヴィカ' not in page.inner_text('#bkL')
    dd=rd('defdn');page.locator('[data-back="332"]').check();page.locator('[data-back="144"]').check();assert [b-a for a,b in zip(dd,rd('defdn'))]==[53]*len(dd)
    page.screenshot(path='/tmp/claude-0/s/064940210307/scratchpad/def.png')
    page.locator('[data-back="332"]').uncheck();page.locator('[data-back="144"]').uncheck()
    fl('物理ダメージバフ');assert page.locator('.bkr').count()==1 and 'モナ' in page.inner_text('#bkL')
    fl('草元素ダメージバフ');assert page.locator('[data-back="1100"]').count()==1
    page.fill('#bkQ','存在しない');assert 'まだ登録されていません' in page.inner_text('#bkL');page.fill('#bkQ','')
    page.click("#bkReset");fl('すべて')
    page.locator('[data-back="282"]').check();page.click('[data-backup="282"]')
    assert [b-a for a,b in zip(r0,rd('rd炎'))]==[75]*len(r0)
    assert page.evaluate('document.documentElement.scrollWidth')==375
    page.locator('#backPanel').evaluate('e=>scrollTo(0,e.getBoundingClientRect().top+scrollY-190)');page.wait_for_timeout(200)
    page.screenshot(path='/tmp/claude-0/s/064940210307/scratchpad/back.png')
    page.reload(wait_until='networkidle')
    assert page.evaluate('AS.back')=={'282':{'up':True},'345':{},'1076':{'el':'水'}}
    assert page.locator('.bkr').count()==0;fl('選択中');assert page.locator('.bkr').count()==3
    fl('すべて')
    page.evaluate("AS.s[2].c='シュヴルーズ';aRender()");page.wait_for_timeout(300)
    assert page.locator('[data-back="345"]').is_disabled() and rd('rd炎')[0]-r0[0]==35
    page.evaluate("document.querySelector('[data-backclr]').click()");assert page.evaluate('AS.back')=={} and rd('rd炎')[0]==r0[0]
    # 上限：耐性ダウン200%・防御ダウン90%・防御無視100%。敵の基準耐性には下限なし
    cap=page.evaluate('''()=>{const x=AS.s[0],m=x.man,r=AS.e.r,k=AS.e.k,out={};AS.e.k='normal';
      const row=()=>{aDmg();return hits()[0].r[0]};x.man={};AS.e.r=0;const base=row()[2];
      const f=man=>{x.man=man;return row()[2]};
      out.rd=[f({res:200}),f({res:350})];out.dd=[f({defdn:90}),f({defdn:150})];out.ig=[f({ign:100}),f({ign:150})];out.lt=[f({defdn:80}),f({ign:95}),f({res:190})];
      AS.e.r=-300;out.low=[f({}),f({res:200}),f({res:400})];out.base=base;
      x.man={res:400,defdn:150};aRender();x.man=m||{};AS.e.r=r;AS.e.k=k;return out}''')
    b=cap['base'];near=lambda a,c:abs(a/b-c)<.02
    assert cap['rd'][0]==cap['rd'][1] and near(cap['rd'][0],2),cap
    assert cap['dd'][0]==cap['dd'][1]>cap['lt'][0] and cap['ig'][0]==cap['ig'][1]>cap['lt'][1],cap
    assert near(cap['low'][0],2.5) and near(cap['low'][1],3.5) and cap['low'][1]==cap['low'][2],cap
    page.wait_for_timeout(200);page.evaluate('AS.s[0].man={res:400,defdn:150};aRender()');page.wait_for_timeout(200)
    t=page.locator('#enCap').text_content();assert '上限90%' in t and '炎元素耐性ダウンの合計400%は上限200%' in t,t
    page.evaluate('AS.s[0].man={};aRender()')
    # 装備の裏バフ：精錬・HP・天賦Lv・状態の選択、重ね掛け、対象
    page.evaluate("AS.s[2].c=null;AS.s.forEach(g=>{g.w=null;g.st.f=null;g.st.t=[]});aRender()");page.wait_for_timeout(200)
    e0,a0,w0=rd('em'),rd('atkP'),rd('rd水');df=lambda k,b:[round(y-x,2) for x,y in zip(b,rd(k))]
    ck=lambda i:page.locator(f'[data-back="{i}"]').check()
    ck(733);page.click('[data-bkn="733"][data-v="5"]');page.fill('[data-bki="733"]','50000');assert df('em',e0)==[200,0],df('em',e0)
    page.click('[data-bkto="733"][data-v="1"]');assert df('em',e0)==[200,200];page.click('[data-bkto="733"][data-v="0"]');assert df('em',e0)==[0,200];page.click('[data-bkto="733"][data-v="0"]')
    assert '元素熟知+200' in page.locator('.bkr',has_text='聖顕の鍵').inner_text()
    ck(739);ck(803);page.click('.songDlg [data-song=""]');page.click('[data-bkn="803"][data-v="3"]');assert df('atkP',a0)==[30,0];page.click('[data-bkto="739"][data-v="1"]');assert df('atkP',a0)==[30,20]
    ck(771);assert df('em',e0)==[260,200];page.click('[data-bkto="771"][data-v="1"]');assert df('em',e0)==[200,260];page.click('[data-bkto="771"][data-v="0"]')
    ck(1057);assert page.evaluate("aCalc(AS.s[0]).S['d炎'].some(a=>a[0]==='裏バフ：白辰の輪')&&!(aCalc(AS.s[1]).S['d炎']||[]).some(a=>a[0]==='裏バフ：白辰の輪')")
    ck(612);assert df('rd水',w0)==[30,30]
    page.evaluate("()=>{const t=document.querySelector('[data-bki=\"612\"]');t.value=13;t.dispatchEvent(new Event('input',{bubbles:true}))}");assert df('rd水',w0)==[35.4,35.4]
    ck(1124);page.click('[data-backel="1124"][data-el="水"]');assert df('rd水',w0)==[75.4,75.4] and rd('rd炎')[0]==r0[0]+40
    ck(1207);page.click('[data-bkn="1207"][data-v="2"]');page.click('[data-bkto="1207"][data-v="1"]');assert df('em',e0)==[380,320]
    assert page.evaluate('document.documentElement.scrollWidth')==375
    page.locator('#bkL').evaluate("e=>{const t=e.querySelector('[data-back=\"733\"]').closest('.bkr');scrollTo(0,t.getBoundingClientRect().top+scrollY-190)}");page.wait_for_timeout(300)
    page.screenshot(path='/tmp/claude-0/s/064940210307/scratchpad/back2.png')
    sv=page.evaluate('AS.back');page.reload(wait_until='networkidle');assert page.evaluate('AS.back')==sv and df('em',e0)==[380,320]
    fl('すべて')
    page.evaluate("AS.s[1].st.f='翠緑の影';aRender()");assert page.locator('[data-back="1124"]').is_disabled()
    page.evaluate("AS.s[1].st.f=null;AS.back={};aRender()")
    # キャラの攻撃力・熟知：重ね数・Lv×入力値・1凸・元素/魔導の限定
    page.evaluate("AS.s[2].c='ニィロウ';AS.back={};aRender()");page.wait_for_timeout(300)
    e0,a0,f0=rd('em'),rd('atkP'),rd('atkF')
    sl=lambda i,k,v:page.evaluate("([i,k,v])=>{const t=document.querySelector(`[data-bki=\"${i}\"][data-k=${k}]`);t.value=v;t.dispatchEvent(new Event('input',{bubbles:true}))}",[i,k,v])
    ck(319);assert df('atkP',a0)[0]==10;sl(319,'n',10);assert df('atkP',a0)==[20,0,0]
    ck(359);sl(359,'hp',1000);assert df('atkF',f0)==[1010,0,0],df('atkF',f0);page.click('[data-backup="359"]');sl(359,'lv',13);assert df('atkF',f0)==[1390,0,0]
    ck(91);sl(91,'hp',1000);assert df('em',e0)==[200,0,0]
    ck(90);assert df('em',e0)==[250,0,0] and page.locator('[data-bkto="90"][data-v="1"]').is_disabled()
    page.click('[data-backel="90"][data-el="水"]');page.click('[data-bkto="90"][data-v="1"]');page.click('[data-bkto="90"][data-v="2"]');assert df('em',e0)==[200,50,50]
    ck(61);assert page.locator('[data-bkto="61"][data-v="0"]').is_disabled() and df('atkP',a0)==[20,0,0]
    assert page.locator('[data-back="661"]').is_disabled()
    ck(135);page.click('[data-bkn="135"][data-v="3"]');assert df('em',e0)==[290,50,50]
    top=lambda:page.evaluate("document.querySelector('[data-back=\"332\"]').getBoundingClientRect().top")
    page.locator('[data-back="332"]').scroll_into_view_if_needed();y=top();ck(332);assert abs(top()-y)<2,(y,top())
    ck(144);tt=[t.replace('\n','') for t in page.locator('#bkT .bkz').all_inner_texts()]
    assert tt[0]=='共通敵の防御力-53%' and '攻撃力+20%' in tt[1] and '攻撃力+1,390' in tt[1] and '元素熟知+290' in tt[1] and tt[2:]==['オフ1元素熟知+50','オフ2元素熟知+50'],tt
    sl(91,'hp',2000);assert '元素熟知+490' in page.inner_text('#bkT');sl(91,'hp',1000)
    page.locator('#bkS').evaluate('e=>scrollTo(0,e.getBoundingClientRect().top+scrollY-190)');page.wait_for_timeout(200);page.screenshot(path='/tmp/claude-0/s/064940210307/scratchpad/tot.png')
    d0,p0,g0=rd('d炎'),rd('d物理'),rd('d水');ck(1100);ck(40);sl(40,'hp',1000);assert df('d炎',d0)==[100]*3 and df('d物理',p0)==[60]*3 and df('d水',g0)==[60]*3
    page.click('[data-backel="40"][data-el="水"]');assert df('d水',g0)==[100]*3
    t0=page.locator('#bkT .bkz').first.inner_text().replace('\n','');assert '与えるダメージ+60%' in t0 and '炎元素ダメージ+40%' in t0 and '水元素ダメージ+40%' in t0 and '物理' not in t0,t0
    page.locator('#bkS').evaluate('e=>scrollTo(0,e.getBoundingClientRect().top+scrollY-190)');page.wait_for_timeout(200);page.screenshot(path='/tmp/claude-0/s/064940210307/scratchpad/tot.png')
    assert page.evaluate('document.documentElement.scrollWidth')==375
    page.locator('#bkL').evaluate("e=>{const t=e.querySelector('[data-back=\"319\"]').closest('.bkr');scrollTo(0,t.getBoundingClientRect().top+scrollY-190)}");page.wait_for_timeout(300)
    page.screenshot(path='/tmp/claude-0/s/064940210307/scratchpad/back3.png')
    sv=page.evaluate('AS.back');page.reload(wait_until='networkidle');assert page.evaluate('AS.back')==sv and df('em',e0)==[290,50,50]
    page.evaluate("AS.back={};aRender()")
    # 唯識の葉は重ね掛け不可、千年の大楽章は後に発動した方を選べる
    page.evaluate("()=>{['胡桃','フリーナ','ナヒーダ','ディシア'].forEach((c,i)=>{const x=AS.s[i];x.c=c;x.w=null;x.we={};x.wr=1;x.b={};x.st.f=null});AS.back={};aRender()}");page.wait_for_timeout(300)
    e0,a0=rd('em'),rd('atkP');W=lambda i,w,r,k:page.evaluate("([i,w,r,k])=>{const x=AS.s[i];x.w=w;x.wr=r;x.we={[k]:1};aRender()}",[i,w,r,k])
    LF='唯識の葉を拾ったキャラ';W(1,'原木刀',1,LF);W(3,'森林のレガリア',5,LF);assert df('em',e0)==[120,0,0,0],df('em',e0)
    W(3,None,1,'x');page.evaluate("AS.back={829:{r:1}};aRender()");assert df('em',e0)[0]==60
    page.evaluate("AS.s[1].w=null;AS.back={771:{r:1},829:{r:3}};aRender()");assert df('em',e0)[0]==90
    page.evaluate("AS.back={};aRender()");W(1,'蒼古なる自由への誓い',5,'奮起の欠片を2枚消費');assert df('atkP',a0)[0]==40 and page.locator('.songP').count()==0
    W(3,'松韻の響く頃',1,'囁きの欠片を4枚消費');dl=page.locator('.songDlg');dl.wait_for();assert df('atkP',a0)[0]==40 and dl.locator('[data-song]').count()==3
    page.wait_for_timeout(200);page.screenshot(path='/tmp/claude-0/s/064940210307/scratchpad/song.png')
    dl.locator('[data-song="c:ディシア"]').click();dl.wait_for(state='detached');page.wait_for_timeout(50);assert df('atkP',a0)[0]==20 and page.evaluate("aCalc(AS.s[0]).sum('tna')")==32
    page.evaluate('aRender()');page.wait_for_timeout(200);assert dl.count()==0
    page.evaluate("AS.back={932:{r:3}};aRender()");dl.wait_for();assert dl.locator('[data-song]').count()==4
    dl.locator('[data-song="b:932"]').click();dl.wait_for(state='detached');page.wait_for_timeout(50);assert df('atkP',a0)[0]==30 and df('atkP',a0)[2]==40,df('atkP',a0)
    assert page.evaluate('document.documentElement.scrollWidth')==375
    page.reload(wait_until='networkidle');page.wait_for_timeout(300);assert dl.count()==0 and page.evaluate('AS.song')=='b:932' and df('atkP',a0)[0]==30
    page.click('#aSubs [data-sec=wpn]');page.locator('#songW').scroll_into_view_if_needed();page.screenshot(path='/tmp/claude-0/s/064940210307/scratchpad/song2.png')
    page.click('#songW [data-songask]');page.keyboard.press('Escape');page.wait_for_timeout(100);assert df('atkP',a0)[0]==30
    page.click('#songW [data-songask]');dl.locator('[data-song=""]').click();dl.wait_for(state='detached');page.wait_for_timeout(50);assert df('atkP',a0)[0]==40
    assert not errors,errors
    print('OK 8 characters, reactions, all 32 combinations, top 3, apply, 375px')
    browser.close()
