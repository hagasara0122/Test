"""Run in genshin-buff with Python Playwright and Chromium. Never changes saved browser data."""
from pathlib import Path
import http.server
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
    # Expose helpers only in this test page.
    html=Path('index.html').read_text().replace('function bAct(x,',
        'Object.assign(window,{AS,starMode,directEM,danicaSweep,aDmg,bMin,bLevels,bStacks,artifactPanel,artifactEffects,weaponEffects,optMax,bEligible,hits:()=>ADP.flatMap(p=>p.r),weaponPanel,weapons:()=>AW.w,rankSeries,enhancements,asv,replaceable,infused,aCalc,bRows,bId,bVal,bDefault,bRefs,bChoices,aRender,catalog:()=>DATA});function bAct(x,')
    # 実際に生成された全キャラの全行で、元素別・攻撃種別の加算を1つずつ切り替える。
    html=html.replace('const hitSum=hitBonus(R,x.c,k,a,ty,el2);',
        "const hitSum=hitBonus(window.flatTest?{...R,sum:key=>R.sum(key)+(key===(window.flatTest==='flat'?'flat'+el2:window.flatTest)?100:0)}:R,x.c,k,a,ty,el2);")
    page.route('**/',lambda route:route.fulfill(content_type='text/html',body=html))
    page.goto('http://127.0.0.1:'+str(server.server_port),wait_until='networkidle')
    page.click('#vt-auto')
    page.click('.apick[data-p="c"]')
    page.locator('#aPkG .apki[data-n="ドゥリン"]').click()
    bonuses=page.locator('#aReactionBonuses')
    assert bonuses.locator('.astg > div').count()==28
    vap=page.locator('.abf').filter(has_text='蒸発・溶解反応によるダメージ+40%').locator('input[type=checkbox]')
    white=page.locator('#enhance [data-value="white"]')
    dark=page.locator('#enhance [data-value="dark"]')
    def verify_mode(is_dark):
        assert (dark if is_dark else white).get_attribute('aria-pressed')=='true'
        ids=page.evaluate('''()=>bRows(AS.s[0]).filter(r=>Array.from(document.querySelectorAll('#aBf [data-bid]')).some(d=>d.dataset.bid===bId(r))).map(r=>r[7].id)''')
        assert set(ids)=={285,288,289,290}|({283,287,292} if is_dark else {282,286,291}),ids
        attacks=page.evaluate("()=>hits().filter(r=>r[5]==='bu'||r[5]==='sk').map(r=>r[0])")
        assert len(attacks)==3 and all(any(word in n for word in (['漆黒','黒蝕'] if is_dark else ['純白','白焔'])) for n in attacks),attacks
        assert ('漆黒の法則・燻る星' if is_dark else '純白の法則・変転する光') in page.locator('#aDm').inner_text()
    verify_mode(False)
    dark.click()
    verify_mode(True)
    vap.check()
    assert bonuses.locator('.astg > div:first-child b').first.inner_text()=='40.0%'
    assert bonuses.locator('.astg > div').nth(1).locator('b').inner_text()=='40.0%'
    white.click()
    verify_mode(False)
    assert bonuses.locator('.astg > div:first-child b').first.inner_text()=='0.0%'
    dark.click()
    assert vap.is_checked()
    page.reload(wait_until='networkidle')
    verify_mode(True)
    assert vap.is_checked()
    vap.uncheck()
    white.click()
    row=page.locator('.abf[data-bid*="底無き想い"]')
    def elements():
        data=page.locator('#aSt .astg').first.inner_text().splitlines()
        return dict(zip(data[::2],data[1::2]))
    row.locator('input[type=checkbox]').check()
    # ドゥリン2凸の炎は反応を選んだときだけ（2026-12-15 ユーザー指定で常時対象を解除）
    assert elements()['炎']=='0.0%' and elements()['水']=='0.0%'
    for el in '水氷雷風岩草':
        row.locator(f'[data-el="{el}"]').tap()
        assert elements()[el]==elements()['炎']=='50.0%'
    assert elements()['物理']=='0.0%'
    row.locator('[data-el="水"]').tap()
    page.reload(wait_until='networkidle')
    assert elements()['水']=='0.0%' and elements()['氷']=='50.0%'
    page.evaluate("""()=>{const s=JSON.parse(localStorage.gauto);for(const key in s.s[0].b)s.s[0].b[key]=['',0];localStorage.gauto=JSON.stringify(s)}""")
    page.reload(wait_until='networkidle')
    assert elements()['炎']=='0.0%' and elements()['氷']=='0.0%'
    result=page.evaluate("""()=>{
      const [x,y,z,u]=AS.s;
      let total=0;
      for(const name in catalog()){
        x.c=name;x.b={};x.cl=13;
        for(const r of bRows(x)){
          const v=bDefault(r),i=r[7].id;
          v[2].choice=bChoices[i]?.map(z=>z[1])||[];
          x.b[bId(r)]=v;
          const values=bVal(r,x,x,v,bRefs());
          // シロネンのスキル（390・391）は炎水氷雷が2種類未満の編成では発動しない（2026-12-19 ユーザー指定）
          if(!values.length&&!(name==='シロネン'&&(i===390||i===391))||values.some(z=>!Number.isFinite(z[1])))throw Error(name+' '+i);
          if((bLevels[i]||bStacks[i])&&!bMin[i]){
            const zero=bVal(r,x,x,['auto',0,{...v[2],n:0}],bRefs());
            if(!zero.length||zero.some(([,a])=>a!==(i===670?1:0)))throw Error('0層 '+name+i);
          }
          total++;
        }
        const R=aCalc(x);
        if(!R||R==='load'||!Number.isFinite(R.atk.add))throw Error(name);
        aRender();
        for(const label of document.querySelectorAll('#aBf .abfx')){
          if(/実数ダメージ加算[+＋]|^に/.test(label.textContent))throw Error(name+' 加算説明 '+label.textContent);
          if(!/[0-9]/.test(label.textContent)||/undefined|NaN|Infinity/.test(label.textContent))throw Error(name+' バフ説明 '+label.textContent);
        }
        if(document.querySelector('#aBf .bopts details'))throw Error('天賦の折りたたみ');
        if(name==='閑雲'&&!document.querySelector('#aBf').textContent.includes('閑雲の攻撃力の200%'))throw Error('閑雲の加算説明');
        if(name==='クレー'&&!document.querySelector('#aBf').textContent.includes('ポンポン轟撃へのダメージバフ+50%'))throw Error('クレーの重撃説明');
        const before=hits();
        const types=['na','ca','pl','sk','bu'];
        for(const key of ['flat',...types.map(t=>'f'+t)]){
          window.flatTest=key;aDmg();window.flatTest=null;
          const after=hits();
          before.forEach(([label,,v,cc,e,t],i)=>{
            const expected=key==='flat'?types.includes(t):key==='f'+t;
            if((after[i][2]>v)!==expected||(after[i][3]>cc)!==expected)throw Error(name+' '+label+' '+t+' '+key);
          });
        }
        if(hits().some(row=>!Number.isFinite(row[2])||!Number.isFinite(row[3])))throw Error('ダメージ '+name);
      }
      function set(slot,name,...ids){
        slot.c=name;slot.b={};slot.cl=13;slot.inf={on:name==='ベネット'};
        for(const r of bRows(slot))if(ids.includes(r[7].id)||name==='ベネット'&&[359,1090].includes(r[7].id))slot.b[bId(r)]=bDefault(r);
      }
      function pick(slot,i,...opts){slot.b[bId(bRows(slot).find(r=>r[7].id===i))][2].choice=opts}
      set(x,'ナヒーダ',143);aRender();
      const panel=document.querySelector('#aReactionBonuses');
      if(!panel.textContent.includes('烈開花会心ダメージ')||panel.querySelectorAll('details').length!==1)throw Error('反応会心');
      set(x,'ミティヤ',165);aRender();
      if(!document.querySelectorAll('#aReactionBonuses .astc')[1].textContent.includes('星電導'))throw Error('星電導');
      set(x,'ドゥリン',282,288);set(y,'胡桃');set(z,'ベネット');set(u,'鍾離',431);
      pick(x,282,'雷','風');pick(x,288,'氷','水');
      const R=aCalc(y),base=aCalc(z).atk.base;
      const v=['d炎','d氷','d水','d雷','rd炎','rd雷','rd風','rd物理'].map(k=>R.sum(k));
      if(R.sum('d炎')!==50||R.S.atkF?.some(([src])=>src.includes('ベネット')))throw Error('ベネット待機枠');
      const ben=aCalc(x).S.atkF.filter(([src])=>src.includes('ベネット')).reduce((s,r)=>s+r[1],0);
      if(Math.abs(ben-base*1.21)>.001)throw Error('ベネット');
      set(z,'楓原万葉',40);pick(z,40,'炎','水');set(u,'フリーナ',653);
      const r=aCalc(y);
      if(Math.abs(r.sum('d炎')-125-aCalc(z).sum('em')*.04)>.001)throw Error('万葉');
      set(z,'シロネン',390,391);const h=aCalc(y);aRender();
      return [total,v,r.sum('inheal'),r.sum('d物理'),h.sum('rd炎'),h.sum('rd岩'),h.sum('rd水'),document.documentElement.scrollWidth]
    }""")
    assert result==[750,[50,50,50,0,40,40,40,20],30,75,56,0,36,375],result
    page.evaluate("""()=>{
      const [x,y,z,u]=AS.s;
      const init=(g,c)=>Object.assign(g,{c,b:{},inf:{},direct:{},tl:[10,10,10],cl:13,w:null,rx:'',st:{f:null,t:[],o:[],r:{}}});
      for(const g of [y,z,u])init(g,null);
      const find=n=>{const a=hits().find(a=>a[0].includes(n));if(!a)throw Error(x.c+' missing '+n);return a};
      const ratio=(n,source,k)=>{for(const i of [2,3]){
        const a=find(n),v=find(source);if(!Number.isFinite(a[i])||Math.abs(a[i]-v[i]*k)>.001)throw Error(n+' '+a+' '+v);
      }};
      for(const [c,label,f,count] of [['放浪者','空居・不生断',.4,3],['宵宮','熾焔の矢の',.6,5]]){
        init(x,c);aRender();
        if(hits().some(a=>a[0].startsWith('6凸')))throw Error('off '+c);
        x.inf.on=true;
        for(const lv of [1,10]){
          x.tl=[lv,lv,lv];asv();
          for(let i=1;i<=count;i++)ratio('6凸 '+label+(c==='放浪者'?'の40%':'60%（確率50%）')+'・'+i+'段',i+'段ダメージ',f);
        }
      }
      for(const [c,n,t] of [['アルレッキーノ','凶月血炎','etc'],['フィッシュル','オズ連携','etc'],['エミリエ','清露コロン','etc'],['珊瑚宮心海','遊魚','etc'],['シトラリ','スカル・黒星','etc'],['ナヒーダ','破業障','sk'],['エウルア','光臨の剣の欠片','bu'],['チャスカ','流紅','ca'],['楓原万葉','乱れ嵐斬・炎','pl']]){
        init(x,c);aRender();if(find(n)[5]!==t)throw Error(c+' '+find(n));
      }
      for(const [c,n,t] of [['八重神子','殺生櫻3株','etc'],['セノ','6凸 渡荒','sk']]){
        init(x,c);aRender();const before=find(n)[2];
        x.st.t=['黄金の劇団'];asv();
        if(find(n)[5]!==t||((find(n)[2]>before)!==(t==='sk')))throw Error(c+' スキル判定');
        AS.star.星電導=true;asv();const star=find(n);
        x.st.t=[];asv();if(star[5]!=='星電導'||star[2]!==find(n)[2])throw Error(c+' 反応判定');AS.star.星電導=false;
      }
      init(x,'チャスカ');aRender();ratio('流紅・風','シャドウチェイサー弾のダメージ',1.5);
      init(y,'胡桃');init(z,'夜蘭');aRender();
      for(const e of ['炎','水'])ratio('流紅・'+e,'光輝のダメージ・'+e,1.5);
      if(hits().some(a=>a[0].includes('流紅・風'))||hits().filter(a=>a[0].includes('流紅')).length!==2)throw Error('元素変化');
      x.tl[1]=1;asv();ratio('流紅・炎','光輝のダメージ・炎',1.5);
      init(x,'シグウィン');aRender();ratio('追加分','ヒーリングバブルのダメージ',1);
      init(x,'千織');aRender();ratio('きぬ','「たもと」のダメージ',1.7);
      init(x,'神里綾華');aRender();ratio('小型・斬撃','斬撃ダメージ',.2);
      init(x,'セノ');aRender();ratio('6凸 渡荒の雷','渡荒の雷',1);
      init(x,'ナヒーダ');aRender();find('6凸 滅浄三業');
      const onlyExtra=label=>{
        const rows=[...document.querySelectorAll('#aDm .admr')].filter(r=>r.querySelector('b')?.textContent.includes(label));
        if(rows.length!==1||!rows[0].closest('#extraDamage')||rows[0].querySelectorAll('.admv').length!==2)throw Error('追撃欄 '+label);
      };
      onlyExtra('破業障');
      init(x,'イネファ');x.direct={c2:true,c6:true};aRender();
      for(const n of ['追加放電','懲戒訓示','雷撃後の追撃'])onlyExtra(n);
      x.direct.c2=false;asv();if(hits().some(r=>r[0].includes('懲戒訓示')))throw Error('2凸OFF');
      init(x,'セノ');AS.star.星電導=true;aRender();onlyExtra('6凸 渡荒の雷・伴星');AS.star.星電導=false;
      init(x,'放浪者');x.inf.on=true;aRender();onlyExtra('空居・不生断の40%・1段');
      init(x,'チャスカ');aRender();onlyExtra('流紅・炎');
      init(x,'リンネア');init(y,'アイノ');init(z,'行秋');aRender();
      if(!document.querySelector('#extraDamage [data-reaction="2凸 月籠の共鳴"]'))throw Error('リンネア');
      init(x,'コロンビーナ');aRender();
      if(document.querySelectorAll('#extraDamage [data-reaction^="新月の法則"]').length!==2)throw Error('新月の法則');
      if(document.documentElement.scrollWidth>375)throw Error('追撃幅');
    }""")
    page.evaluate("""()=>{
      const [x,y,z,u]=AS.s;
      const set=(g,n)=>Object.assign(g,{c:n,b:{},inf:{on:false},cl:13,tl:[10,10,10]});
      const assert=(ok,n)=>{if(!ok)throw Error(n)};
      const near=(a,b)=>Math.abs(a-b)<.001;
      const normal=()=>document.querySelector('#aDm .admr').innerText;
      const toggle=()=>document.querySelector('[data-inf=on]').click();
      assert(Object.keys(enhancements).length===30,'対象数');
      for(const g of [y,z,u])set(g,null);for(const n in enhancements){
        set(x,n);aRender();
        if(n==='ウェンティ'){
          assert(document.querySelector('#enhance [data-inf=on]').disabled,'魔導1名');
          set(y,'スクロース');aRender();
        }
        const before=normal(),prev=aCalc(x);toggle();
        const r=aCalc(x);
        assert(x.inf.on&&normal()!==before&&!document.querySelector('#aDm').textContent.includes('NaN'),n+' ON '+normal());
        assert(document.documentElement.scrollWidth===375,n+' layout');
        if(n==='ウェンティ'){
          assert(infused(x,'na')==='風'&&!infused(x,'ca')&&!infused(x,'pl'),'暴風の矢の対象');
          assert(hits().filter(h=>h[0].startsWith('暴風の矢・')&&h[4]==='風').length===6,'暴風の矢6段');
          set(y,null);aRender();assert(!infused(x,'na')&&!hits().some(h=>h[0].includes('暴風の矢')),'魔導解除');
          set(y,'スクロース');aRender()
        }
        const check={宵宮:['mulna',61.7],放浪者:['mulca',43],リオセスリ:['mulna',70.3],胡桃:['atkF',Math.min((r.hp.base+r.hp.add)*.0626,4*r.atk.base)],荒瀧一斗:['atkF',(r.def.base+r.def.add)*1.037],ノエル:['atkF',(r.def.base+r.def.add)*.72],魈:['tna',95.2],ナヴィア:['tna',40],エミリエ:['ratena',300],アルレッキーノ:['ratena',238]}[n];
        if(check)assert(near(r.sum(check[0])-prev.sum(check[0]),check[1]),n+' '+r.sum(check[0])+' vs '+check[1]);
        if(n==='ドール'){
          document.querySelector('.adoll [data-el="水"]').click();assert(!document.querySelector('#enhance [data-infsel]'),'ドールの元素は天賦Lvの下');
          assert(normal().includes('水'),'ドールの選択');
        }
        if(n==='アルレッキーノ'){
          document.querySelector('[data-inf=extra]').click();
          assert(near(aCalc(x).sum('ratena'),338),'命の契約');
        }
        // ベネットは6凸オンで爆発の攻撃力（359）も連動オン。6凸だけ切っても爆発は残るので、比較前に外す（2026-12-20 ユーザー指定）
        if(n==='ベネット'){const r=bRows(x).find(r=>r[7].id===359);assert(x.b[bId(r)],'ベネット爆発連動');toggle();delete x.b[bId(r)];aRender();assert(normal()===before,n+' OFF')}
        else toggle();assert(normal()===before,n+' OFF');if(n==='ウェンティ')set(y,null);
      }
      set(x,'フリーナ');x.inf={on:true,extra:true};aRender();
      const furBox=id=>document.querySelector('[data-bc="'+bId(bRows(x).find(r=>r[7].id===id))+'"]');
      function furCheck(ratio){
        const R=aCalc(x),hp=R.hp.base+R.hp.add;
        assert(!document.querySelector('#enhance [data-inf]')&&!!furBox(656).checked===!!ratio&&furBox(657).checked===(ratio===.43),'フリーナ完凸表示');
        assert(infused(x,'na')===(ratio?'水':''),'水付与');
        for(const k of ['fna','fca','fpl'])assert(near(R.sum(k),hp*ratio),'フリーナ加算 '+k);
        return hits().find(r=>r[0].includes('落下期間'))[2];
      }
      const during=furCheck(.43);furBox(657).click();assert(near(furCheck(.18),during),'落下期間');
      furBox(656).click();furCheck(0);furBox(657).click();furCheck(.43);furBox(656).click();furCheck(0);
      set(x,'刻晴');set(y,'ベネット');set(z,'キャンディス');set(u,'重雲');
      function flip(i){AS.i=i;aRender();toggle();AS.i=0;aRender()}
      const initial=aCalc(x).sum('atkF');flip(0);assert(normal().includes('雷'),'刻晴');
      flip(1);assert(normal().includes('炎')&&near(aCalc(x).sum('atkF')-initial,aCalc(y).atk.base*1.01),'ベネット'); // 6凸オンで爆発（359）だけ連動。1凸（1090）は別チェック
      flip(2);assert(normal().includes('水'),'水優先');
      flip(3);assert(normal().includes('氷'),'最後の氷');
      flip(1);assert(normal().includes('氷')&&near(aCalc(x).sum('atkF')-initial,aCalc(y).atk.base*1.01),'氷優先'); // 6凸を切っても爆発の攻撃力は残る
      flip(1);assert(normal().includes('炎'),'最後の炎');
      flip(2);assert(normal().includes('炎'),'炎優先');
      flip(2);assert(normal().includes('水'),'最後の水');
      for(const n of replaceable){set(x,n);x.inf.on=true;assert(infused(x,'na')==='水',n)}
      set(x,'胡桃');x.inf.on=true;aRender();assert(normal().includes('炎'),'胡桃優先');
      set(x,'刻晴');x.inf.on=true;aRender();asv();
    }""")
    page.reload(wait_until='networkidle')
    assert '水' in page.locator('#aDm .admr').first.inner_text()
    # Checkbox effects retain their original description at each refinement.
    page.evaluate("""()=>{
      const panel=document.createElement('div'),x=AS.s[0];
      Object.assign(x,{c:'旅人・炎',we:{},inf:{}});
      for(const w of weapons()){
        x.w=w.n;
        for(let i=1;i<=5;i++){
          x.wr=i;
          panel.innerHTML=weaponPanel(x,w);
          if(!panel.querySelector('.weCheck input[type=checkbox]'))continue;
          const txt=panel.querySelector('.weTxt');
          if(!txt.querySelector('.bf')||txt.textContent!==w.e.replace(/([\\d.]+%?(?:\\/[\\d.]+%?)+%)（精錬2：([^、）]+)、精錬3：([^、）]+)、精錬4：([^、）]+)、精錬5：([^、）]+)）/g,(m,r1,...r)=>i>1?r[i-2]:r1).replace(rankSeries,s=>s.split('/')[i-1]))
            throw Error(w.n+' R'+i);
        }
      }
      Object.assign(x,{c:'旅人・炎',w:'蝶の羽化',wr:1});aRender();
    }""")
    assert page.locator('.weTxt .weName').all_inner_texts()==['忠誠の風','叛逆の風']
    page.locator('#wePanel .weCheck span').last.tap()
    assert page.locator('.weTxt .weName.on').all_inner_texts()==['叛逆の風']
    page.evaluate("""()=>{
      Object.assign(AS.s[0],{c:'胡桃',w:'護摩の杖',wr:1,we:{}});aRender();
    }""")
    page.locator('#wePanel .weCheck span').tap()
    page.locator('#wePanel .bf').last.tap()
    assert '1%' in page.locator('#pop .pq').inner_text()
    page.locator('#pop .px').tap()
    page.locator('[data-wr="5"]').tap()
    assert '1.8%' in page.locator('#wePanel .bf').last.inner_text()
    assert page.locator('#wePanel input[type=checkbox]').is_checked()
    page.evaluate("""()=>{
      AS.i=0; AS.s.slice(1).forEach(x=>x.c=null);
      for(const [mode,names] of Object.entries({
        月感電:'イネファ フリンズ コロンビーナ',月開花:'ネフェル ラウマ',月結晶:'兹白 リンネア',
        星拡散:'夢見月瑞希 ヴェスナ',星電導:'ミティヤ セノ 八重神子 リオセスリ 七七 旅人・氷 オデット サンドローネ'
      }))for(const c of names.split(' ')){
        Object.assign(AS.s[0],{c,w:null,we:{},b:{},cl:13,tl:[10,10,10],inf:{},direct:{q10:200}});AS.star={星電導:mode==='星電導',星拡散:mode==='星拡散'};
        aRender();
        const rows=hits();
        if(!rows.some(a=>a[0].startsWith(mode+'・'))||rows.some(a=>!Number.isFinite(a[2]+a[3])))throw Error(c+JSON.stringify(rows));
      }
    }""")
    page.click('[data-star=星電導]')
    assert not page.evaluate("hits().some(a=>a[0].startsWith('星電導・'))")
    page.click('[data-star=星拡散]')
    assert page.evaluate("hits().filter(a=>a[0].startsWith('星拡散・')).length")==3
    page.click('[data-star=星電導]')
    # 両方起こす時は輝映・星電導が優先（ゲーム内用語の説明）
    assert page.evaluate("hits().some(a=>a[0].startsWith('星電導・'))&&!hits().some(a=>a[0].startsWith('星拡散・'))")
    assert '輝映・星電導が優先' in page.locator('#talTop').inner_text()
    page.click('[data-star=星拡散]')
    page.evaluate("""()=>{
      const x=AS.s[0],y=AS.s[1];
      Object.assign(y,{c:'セノ',w:null,b:{},inf:{}});
      const snap=()=>[aCalc(x).sum('d氷'),aCalc(y).sum('d雷'),aCalc(x).sum('d水'),hits().find(a=>a[0].startsWith('星電導・'))[2]];
      const base=snap();
      [20,29,30,31,32,33,34,35,36,37,38,39,40].forEach((buff,i)=>{
        document.querySelector('[data-direct=polar][data-value="'+i+'"]').click();
        const v=snap();
        const expected=[base[0]+buff,base[1]+buff,base[2],base[3]*buff/20];
        if(v.some((n,j)=>Math.abs(n-expected[j])>1e-6))throw Error(i+' '+v+' '+expected);
      });
      if(JSON.parse(localStorage.gauto).polar!=='12')throw Error('polar save');
      document.querySelector('[data-direct=polar][data-value=off]').click();
      if(String(snap())!==String(base))throw Error('polar reset');
      y.c=null;
    }""")
    page.set_default_timeout(3000)
    # 手動タブは2026-12-18から非表示（中身は残る）。表示用のクラスを直接切り替えて検証する
    page.evaluate("()=>{document.body.classList.remove('vauto');document.body.classList.add('vdmg')}")
    def radio(name,value):
        page.locator(f'input[name="{name}"][value="{value}"]').tap()
    radio('dk','l')
    radio('dr','星電導')
    page.locator('[data-s=polar][data-x="1"]').tap()
    assert page.locator('#dRows .dv').first.inner_text()=='1.45'
    radio('dk','n')
    page.locator('[data-s=polarEl][data-x="1"]').tap()
    db=page.locator('#dRows .dv').nth(4)
    assert db.inner_text()=='1.756',db.inner_text()
    page.locator('[data-s=polar][data-x="0"]').tap()
    assert db.inner_text()=='1.666'
    page.locator('[data-s=polarEl][data-x="0"]').tap()
    assert db.inner_text()=='1.466'
    page.click('#vt-auto')
    page.evaluate("""()=>{
      const x=AS.s[0];
      Object.assign(x,{c:'フリンズ',b:{},direct:{},rx:''});aRender();
      const before=hits(),r=bRows(x).find(r=>r[7].id===171);
      x.b[bId(r)]=bDefault(r);aRender();
      const R=aCalc(x),em=R.sum('em'),bonus=1+6*em/(2000+em)+(R.sum('月感電')+R.sum('月反応'))/100;
      hits().forEach(([n,h,d],i)=>{
        const expected=before[i][2]*(n.startsWith('月感電・')?bonus/(bonus-.2):1);
        if(Math.abs(d-expected)>1e-6)throw Error(n+' '+d+' '+expected);
      });
    }""")
    # Old saved switches and optimizer defaults must obey the same eligibility rules.
    page.evaluate("""()=>{
      const old=AS.s;
      try{
        AS.s=structuredClone(old);
        const [x,y,z,u]=AS.s;
        Object.assign(x,{c:'ディルック',wr:1,st:{f:null,t:['黒曜の秘典'],o:[],r:{}},ae:{},we:{},inf:{}});
        y.c='シロネン';z.c=null;u.c=null;
        const val=(key,fn=artifactEffects)=>fn(x).filter(r=>r[0]===key).reduce((v,r)=>v+r[1],0);
        const eq=(a,b,label)=>{if(Math.abs(a-b)>.001||!Number.isFinite(a))throw Error(label+' '+a+' / '+b)};
        const max=()=>{x.ae={};optMax(x,{element:'炎'})};
        const set=f=>{x.st.t=[];x.st.f=f;max()};
        max();eq(val('dAll'),0,'黒曜2・夜魂の味方だけ');
        x.c='旅人・炎';max();eq(val('dAll'),15,'黒曜2・旅人');
        set('黒曜の秘典');eq(val('cr'),40,'黒曜4');
        x.c='ディルック';eq(val('dAll')+val('cr'),0,'黒曜・旧設定');
        if(artifactPanel(x))throw Error('黒曜の設定欄');
        set('灰燼の都に立つ英雄の絵巻');eq(val('d炎'),12,'灰燼・通常');
        x.c='マーヴィカ';max();eq(val('d炎'),40,'灰燼・夜魂');
        x.w='千烈の日輪';x.we={'焚光':1,'夜魂の加護':1};
        eq(val('atkP',weaponEffects),49,'焚光・夜魂');
        x.c='ディルック';eq(val('atkP',weaponEffects),28,'焚光・通常');
        if(weaponPanel(x,weapons().find(w=>w.n===x.w)).includes('data-we="夜魂の加護"'))throw Error('夜魂のチェック欄');
        x.w='狼の武勲詩';x.we={'四風の詩':4,'魔導秘儀':1};
        eq(val('cd',weaponEffects),0,'魔導秘儀なし');
        y.c='モナ';z.c='フィッシュル';eq(val('cd',weaponEffects),30,'魔導秘儀あり');
        set('諧律奇想の断章');eq(val('dAll'),54,'断章・外部付与で最大発動');
        x.ae={};
        const key='諧律奇想の断章|命の契約増減後（層）';
        const panel=document.createElement('div');panel.innerHTML=artifactPanel(x);
        const slider=panel.querySelector('input[data-ae="'+key+'"]');
        if(!slider||slider.type!=='range'||slider.max!=='3'||slider.value!=='0')throw Error('断章の層数選択');
        for(const n of [1,2,3,0]){
          x.ae[key]=n;eq(val('dAll'),18*n,'断章・外部付与'+n);
        }
        x.c='行秋';x.w='海淵のフィナーレ';max();eq(val('dAll'),54,'契約武器');
        x.w='静謐の笛';x.we={'元素反応後':1,'月兆・満照':1};
        set('月を紡ぐ夜の歌');eq(val('em'),0,'月兆なし');
        y.c='フリンズ';max();eq(val('em'),60,'初照');eq(val('hpP',weaponEffects),16,'武器・初照');
        z.c='アイノ';max();eq(val('em'),120,'満照');eq(val('hpP',weaponEffects),32,'武器・満照');
        set('天穹の顕現せし夜');eq(val('cr'),30,'天穹');
        y.c='イルーガ';max();eq(val('cr'),0,'月反応未解放');
        set('翠緑の影');eq(val('rd炎'),0,'拡散不可');
        x.c='ウェンティ';max();eq(val('rd炎'),40,'拡散可能');
        set('紅血の証');eq(val('cr'),0,'星拡散未解放');
        y.c='ヴェスナ';max();eq(val('cr'),0,'星拡散を選んでいない');AS.star.星拡散=true;max();eq(val('cr'),16,'星拡散解放');AS.star.星拡散=false;
      }finally{AS.s=old}
    }""")
    # 固定の出場枠、待機者、元素・装備条件と閲覧タブの独立性
    page.evaluate("""()=>{
      const [x,y,z,u]=AS.s;
      const init=(g,c,...ids)=>{
        Object.assign(g,{c,b:{},inf:{},cl:13,w:null,we:{},ae:{},st:{f:null,t:[],o:[],r:{}},wr:1});
        for(const r of bRows(g))if(ids.includes(r[7].id))g.b[bId(r)]=bDefault(r);
      };
      function check(label,fn,expected){
        const v=AS.s.map(fn);
        if(v.some((a,i)=>Math.abs(a-expected[i])>.001||!Number.isFinite(a)))throw Error(label+' '+v);
      }
      const buff=id=>g=>aCalc(g).byId(id);
      const src=(name,key)=>g=>(aCalc(g).S[key]||[]).filter(([s])=>s.includes(name)).reduce((v,r)=>v+r[1],0);
      AS.i=0;
      init(x,'行秋');init(y,'リンネア',377);init(z,'九条裟羅',257);init(u,'重雲');
      check('水岩キャラの会心',buff(377),[40,40,0,0]);
      const critOf=r=>Math.round((r[3]/r[2]-1)*100);
      const normal=()=>critOf(hits().find(r=>r[0]==='1段ダメージ'));
      aRender();
      const physical=normal();
      u.inf.on=true;asv();
      if(normal()!==physical)throw Error('氷付与でキャラ対象の会心が変化');
      init(z,'申鶴',523);asv();
      if(normal()!==physical+15)throw Error('氷付与への申鶴2凸');
      u.inf.on=false;asv();
      if(normal()!==physical)throw Error('物理に申鶴2凸');
      init(x,'コロンビーナ');x.direct={};init(z,'九条裟羅');aRender();
      const moonCrit=()=>hits().filter(r=>r[0].startsWith('新月の法則')).map(r=>[r[4],critOf(r)]);
      const base=moonCrit();
      init(z,'九条裟羅',257);asv();
      if(base.length!==2||moonCrit().some(([e,v],i)=>v!==base[i][1]+(e==='雷'?60:0)))throw Error('裟羅6凸 '+JSON.stringify([base,moonCrit()]));
      AS.i=0;init(x,'行秋');init(y,'ベネット');init(z,'七七');init(u,'北斗');aRender();
      const names=()=>Array.from(document.querySelectorAll('[data-reaction]'),b=>b.dataset.reaction);
      if(names().length!==5||names().includes('過負荷'))throw Error('water '+names());
      y.inf={on:true};asv();
      if(!names().includes('過負荷')||names().length!==9)throw Error('field '+names());
      init(x,'凝光');aRender();
      // 結晶（シールド耐久値）は表示しない（2026-12-15 ユーザー指定）
      if(names().some(n=>/^[炎水氷雷]結晶$/.test(n))||names().join()!=='月結晶'||document.querySelector('#autoReactions').innerText.includes('NaN'))throw Error('geo '+names());
      init(x,'チャスカ');aRender();
      if(!names().includes('過負荷')||!names().includes('超開花')||names().includes('開花')||new Set(names()).size!==names().length)throw Error('chasca '+names());
      const moon=()=>document.querySelector('[data-reaction="月感電"] .admv').innerText;
      const beforeMoon=moon();document.querySelector('[data-join="join月感電北斗"]').click();
      if(moon()===beforeMoon||document.querySelector('#autoReactions').innerText.includes('NaN'))throw Error('moon');
      if(document.documentElement.scrollWidth>375)throw Error('reaction width');
      AS.i=0;init(x,'フリンズ');init(y,'アイノ');init(z,'ニィロウ');init(u,'白朮');aRender();
      const selectMoon=n=>document.querySelector('[data-moon="'+n+'"]').click();
      const lunar=g=>aCalc(g).sum('月反応');
      selectMoon('ニィロウ');const hp=aCalc(z).hp;
      check('満照・水',lunar,Array(4).fill(Math.min(36,(hp.base+hp.add)*.0006)));
      const saved=z.p[0].s;z.p[0].s=[['HP',70000]];
      check('満照・上限',lunar,[36,36,36,36]);z.p[0].s=saved;
      selectMoon('白朮');check('満照・上書き',lunar,Array(4).fill(Math.min(36,aCalc(u).sum('em')*.0225)));
      if(document.documentElement.scrollWidth>375)throw Error('moon width');
      init(y,'行秋');asv();check('初照',lunar,[0,0,0,0]);
      init(x,'胡桃');init(y,'夜蘭',670,671);init(z,'シロネン',390,394,395,396,397);init(u,'七七');
      AS.i=3;aRender();
      check('夜蘭・自動',buff(669),[0,30,0,0]);
      x.w='千岩長槍';check('千岩',src(x.w,'atkP'),[21,0,0,0]);x.w=null;
      x.st.f='剣闘士のフィナーレ';check('剣闘士',src(x.st.f,'tna'),[35,0,0,0]);x.st.f=null;
      init(y,'行秋',699);check('旧保存データ',buff(699),[0,20,0,0]);
      y.cl=7;check('突破前',buff(699),[0,0,0,0]);
      init(y,'珊瑚宮心海');check('常時治療',buff(1099),[0,25,0,0]);
      init(y,'夜蘭',670,671);
      check('夜蘭',buff(670),[1,0,0,0]);
      check('岩',buff(394),[0,0,50,0]);
      check('炎',buff(395),[45,0,0,0]);
      check('水',buff(396),[0,45,0,0]);
      check('氷',buff(397),[0,0,0,60]);
      init(z,'イアンサ',242);check('待機中の付与者',buff(242),[30,0,0,0]);
      init(x,'イアンサ',242);init(z,'コレイ',1081);
      check('出場中の付与者',buff(242),[0,0,0,0]);
      check('待機自己',buff(1081),[0,0,20,0]);
      init(y,'シグウィン',647);
      const row=bRows(y).find(r=>r[7].id===647);
      check('待機・本人除外',g=>+bEligible(row,y,g),[0,0,1,1]);
      const old=y.p[0].s;
      y.p[0].s=[['HP',25000]];
      check('シグウィン',g=>+(buff(647)(g)>0),[0,0,1,1]);
      y.p[0].s=old;
      init(y,'アイノ',693);check('本人と出場者',buff(693),[80,80,0,0]);
      init(y,'ヴォジャニーツァ',619);check('デュエット',buff(619),[50,0,0,0]);
      init(y,'ヴォジャニーツァ',619,622);check('デュエット6凸',buff(619),[50,50,50,50]);
      init(y,'リンネア');check('非月兆',g=>+(buff(370)(g)>0),[0,1,0,0]);
      init(x,'アイノ');check('月兆',g=>+(buff(370)(g)>0),[1,0,0,0]);
      init(x,'刻晴');init(y,'ベネット');init(z,'モナ');init(u,'フィッシュル');
      y.w='黒蝕';y.we={'白昼の刃':1,'出場中の味方':4};
      check('黒蝕',src(y.w,'atkP'),[16,20,0,0]);
      z.w='龍殺しの英傑譚';z.we={'次に登場するキャラ':4};
      check('龍殺し',src(z.w,'atkP'),[24,0,0,0]);
      z.w='塵と光の七つの誓約';z.we={'導きの光の対象':1,'魔導秘儀':1};
      check('モナはシールド生成不可',src(z.w,'d雷'),[0,0,0,0]);
      z.c='ニコ';
      const light=src(z.w,'d雷'),v=light(x);
      if(!(v>0))throw Error('導きの光');
      check('魔導待機',light,[v,0,v/2,v/2]);
      for(const g of AS.s){g.st.f=null;g.ae={}}
      x.st.f='創始の遺物';
      x.ae={'創始の遺物|星火あり・対象':2};
      if(artifactPanel(x)||src(x.st.f,'cr')(x))throw Error('刻晴に氷限定効果');
      x.c='旅人・氷';
      check('創始2',src(x.st.f,'atkP'),[18,0,0,0]);
      for(const n of [0,1,2,0]){
        x.ae['創始の遺物|星火あり・対象']=n;
        check('星火'+n,src(x.st.f,'cr氷'),[n?20:0,0,0,0]);
        check('星火・星反応'+n,src(x.st.f,'cr氷星'),[n===2?20:0,0,0,0]);
      }
      if((artifactPanel(x).match(/class="setMark"/g)||[]).length!==2)throw Error('創始の強調');
      x.c='刻晴';x.st.f='遥天奉翠華引';
      const panel=document.createElement('div');panel.innerHTML=artifactPanel(x);
      const toggle=panel.querySelector('input[data-ae]');
      if(!toggle?.checked||!panel.querySelector('.setMark'))throw Error('遥天の表示');
      for(const n of [1,0,1]){
        x.ae[toggle.dataset.ae]=n;
        for(const key of ['tsk','tbu'])check('遥天'+key,src(x.st.f,key),[25*n,0,0,0]);
        check('遥天2',src(x.st.f,'er'),[20,0,0,0]);
        check('遥天通常',src(x.st.f,'tna'),[0,0,0,0]);
      }
      for(const g of AS.s){g.st.f='黄金の劇団';g.ae={'黄金の劇団|待機中':1}}
      check('黄金',src('黄金の劇団','tsk'),[45,70,70,70]);
      for(const g of AS.s){g.st.f='黒曜の秘典';g.ae={'黒曜の秘典|夜魂値消費後':1}}
      check('黒曜・刻晴',src('黒曜の秘典','cr'),[0,0,0,0]);
      x.c='シロネン';
      check('黒曜・シロネン',src('黒曜の秘典','cr'),[40,0,0,0]);
      x.c='刻晴';
      for(const g of AS.s)g.st.f='剣闘士のフィナーレ';
      check('武器制限',src('剣闘士','tna'),[35,35,0,0]);
      for(const g of AS.s)g.st.f='大地を流浪する楽団';
      check('弓・法器',src('大地を流浪する楽団','tca'),[0,0,35,35]);
      init(y,'ヤフォダ',66);init(u,'フリンズ');check('月兆限定',buff(66),[0,5,0,5]);
      init(y,'クレー');init(z,'モナ',689);check('魔導限定',buff(689),[0,15,15,0]);
      init(y,'ベネット');init(u,'フィッシュル');init(z,'ニコ');
      z.w='塵と光の七つの誓約';z.we={'導きの光の対象':1,'魔導秘儀':1};
      AS.i=2;aRender();asv();
    }""")
    page.reload(wait_until='networkidle')
    assert page.evaluate("AS.i===2&&aCalc(AS.s[0]).sum('d雷')>0")
    page.locator('#at1').tap()
    assert page.evaluate("AS.i===1&&aCalc(AS.s[0]).sum('d雷')>0")
    page.evaluate("""()=>{
      const y=AS.s[1];
      Object.assign(y,{c:'ヴォジャニーツァ',b:{},inf:{}});
      const r=bRows(y).find(r=>r[7].id===619);
      y.b[bId(r)]=bDefault(r);
      aRender();
    }""")
    assert page.evaluate("aCalc(AS.s[2]).byId(619)")==0
    page.locator('[data-six]').tap()
    assert page.evaluate("aCalc(AS.s[2]).byId(619)")==50
    assert page.evaluate("document.documentElement.scrollWidth")==375
    page.evaluate("""()=>{
      for(const [i,c] of [[1,'胡桃'],[2,'ドゥリン'],[3,'リンネア'],[1,'コレイ'],[0,'胡桃']]){
        AS.i=i;
        const x=AS.s[i];Object.assign(x,{c,b:{},inf:{}});
        if(c==='コレイ'){
          const r=bRows(x).find(r=>r[7].id===1081);
          x.b[bId(r)]=bDefault(r);
        }
        aRender();
        const shown=new Set([...document.querySelectorAll('#aBf [data-bid]')].map(d=>d.dataset.bid));
        for(const r of bRows(x)){
          const id=r[7].id,visible=shown.has(bId(r));
          if(i&&[325,326,378,283,284,285,287,289,290,292].includes(id)&&visible)throw Error('自己 '+id);
          if([1081,328,324,282,288,377].includes(id)&&!visible)throw Error('味方・敵 '+id);
        }
        if(c==='胡桃'&&document.querySelector('#enhance [data-inf]').disabled!==(i!==0))throw Error('本人強化');
        if(c==='コレイ'&&aCalc(x).byId(1081)!==20)throw Error('保存済み自己バフ');
      }
    }""")
    damage=page.locator('.dkTr').inner_text()
    for i in (1,2,3,0):
        page.locator(f'#at{i}').tap()
        assert page.locator('#aSt .astbg > *').count()==10
        assert page.locator('.dkTr').inner_text()==damage
        if i:
            assert page.locator('#aSt h4').all_inner_texts()==['基本ステータス']
            assert page.locator('#aSt > *').count()==1
            page.locator('#aSt [data-id=hp] summary').tap()
            assert page.locator('#aSt [data-id=hp] .astu').is_visible()
            page.locator('#aSt [data-id=hp] summary').tap()
        else:
            assert page.locator('#aReactionBonuses').is_visible()
    roster=sorted({line.split('|')[1] for line in Path('tools/extra-attack-types.md').read_text().splitlines() if line.startswith('|') and not line.startswith(('|キャラ|','|---'))})
    assert len(roster)==85
    page.evaluate("""names=>{
      AS.i=0;
      const [x,y,z,u]=AS.s;
      for(const g of AS.s)Object.assign(g,{c:null,w:null,b:{},inf:{},direct:{},cl:13,tl:[10,10,10]});
      for(const c of names){
        x.c=c;y.c=c==='アイノ'?'イネファ':'アイノ';z.c=c==='胡桃'?'宵宮':'胡桃';
        x.direct={c1:true,c2:true,c4:true,c6:true};AS.star={星電導:!['夢見月瑞希','ヴェスナ'].includes(c),星拡散:['夢見月瑞希','ヴェスナ'].includes(c)};
        if(c==='マーヴィカ')x.direct.mavBurst='on';
        x.inf={on:true};aRender();
        // ニコがオンフィールドのときの影は元素爆発の欄、1凸の合性は追撃欄（2026-12-20 ユーザー指定）
        const p=document.querySelector('#extraDamage');
        if(!p?.querySelector('.admr')||p.textContent.includes('NaN')||c==='ニコ'&&(!p.textContent.includes('合性')||p.textContent.includes('ニコ・ミステリウムの影'))||document.documentElement.scrollWidth>375)throw Error('追撃表示 '+c);
      }
    }""",roster)
    # リンネア突破1の岩耐性ダウンは2つとも加算（同じ出所名で1つにまとめない）
    page.evaluate('''()=>{
      const [x,y,z,u]=AS.s;x.c='リンネア';x.cl=13;x.b={};x.w=null;y.c=z.c=u.c=null;AS.i=0;
      for(const [ids,v] of [[[368],15],[[369],30]]){for(const r of bRows(x))if(ids.includes(r[7].id))x.b[bId(r)]=bDefault(r);aRender();if(aCalc(x).sum('rd岩')!==v)throw Error('リンネア '+aCalc(x).sum('rd岩'))}
    }''')
    # ダニカ（2026-12-26）：侍女状態で効くバフが切り替わり、掃討の意思だけの補正は他の星電導に入らない
    page.evaluate('''()=>{
      const [x,y,z,u]=AS.s,near=(a,b,n)=>{if(!(Math.abs(a-b)<=Math.max(.01,Math.abs(b)*1e-6)))throw Error('ダニカ '+n+' '+a+' '+b)};
      Object.assign(x,{c:'ダニカ',cl:13,tl:[10,10,10],b:{},w:null,direct:{danicaMode:'sweep'}});AS.star={星電導:true,星拡散:false};
      Object.assign(y,{c:'胡桃',cl:13,b:{},w:null});z.c=u.c=null;AS.i=0;AS.polar='';
      const hit=n=>hits().find(a=>a[0]==='星電導・'+n)?.[2];
      aRender();
      for(const n of ['1段','2段','3段','4段'])if(!hits().some(a=>a[0].includes('「雷の錨」通常攻撃・'+n)&&a[4]==='雷'&&a[5]==='na'))throw Error('雷の錨の通常攻撃 '+n);
      const s0=hit('掃討の意思'),g0=hit('護衛の意思'),atk=aCalc(x),A=atk.atk.base+atk.atk.add;
      near(aCalc(y).sum('星電導基礎ダメージボーナス'),Math.min(14,A*.007),'基礎');
      near(s0/g0,143.7/122.1,'倍率');
      const on=(...ids)=>{for(const r of bRows(x))if(ids.includes(r[7].id))x.b[bId(r)]=bDefault(r);aRender()};
      const em=directEM(aCalc(x).sum('em')||0);
      on(1261);near(hit('掃討の意思')/s0,(1+em+.703)/(1+em),'爆発');near(hit('護衛の意思'),g0,'護衛に混入');
      on(1267);near(hit('掃討の意思')/s0,(1+em+.703*2.2)/(1+em),'1凸');
      on(1269);near(hit('掃討の意思')/s0,(1+em+.703*2.2)/(1+em)*1.5,'2凸の150%');near(hit('護衛の意思'),g0,'2凸の混入');
      on(1274);near(aCalc(x).sum('掃討の意思会心率'),Math.min(10,A*.005),'6凸会心率');near(aCalc(x).sum('掃討の意思会心ダメージ'),Math.min(100,A*.05),'6凸会心ダメージ');
      on(1270);near(aCalc(x).sum('星電導実数ダメージ加算'),A*.8,'祝歌');on(1271);near(aCalc(x).sum('星電導実数ダメージ加算'),A*5,'祝歌2層');near(aCalc(y).sum('星電導実数ダメージ加算'),A*.8,'味方の祝歌');
      on(1262,1263);near(aCalc(y).sum('rd雷'),30,'雷耐性');near(aCalc(y).sum('rd氷'),30,'氷耐性');
      x.b={};x.direct.danicaMode='guard';on(1260);near(aCalc(y).byId(1260),A*.1,'護衛');on(1268);near(aCalc(y).byId(1260)+aCalc(y).byId(1268),A*.2,'護衛1凸');
      if(aCalc(x).sum('掃討の意思ダメージバフ'))throw Error('護衛中に掃討の補正');
      on(1264);x.b={};on(1273);near(aCalc(x).sum('星電導'),A*.01,'6凸護衛');near(aCalc(y).sum('星電導'),0,'6凸護衛はオンフィールドのみ');
      if(document.documentElement.scrollWidth>375)throw Error('ダニカ 横幅');
      x.direct={};AS.star.星電導=false;aRender();if(hit('1段')||!hits().some(a=>a[0]==='1段・雷元素'))throw Error('輝映なしの爆発');
      if(!danicaSweep(x)||danicaSweep({c:'ダニカ'}))throw Error('侍女状態の初期値');
    }''')
    page.evaluate('''()=>{
      const [x,y,z,u]=AS.s;
      Object.assign(x,{c:'アナスターシャ',cl:10,tl:[10,10,2],b:{},w:null,direct:{}});AS.star={星電導:false,星拡散:true};
      Object.assign(y,{c:'胡桃',b:{}});
      z.c=u.c=null;AS.i=0;
      for(const r of bRows(x))if([1246,1247,1249,1250].includes(r[7].id))x.b[bId(r)]=bDefault(r);
      aRender();
      const h=hits().filter(a=>a[0].includes('蒼星の聖冠')&&!a[0].includes('追加'));
      if(h.length!==2||h.some(a=>a[1]!==1))throw Error('聖冠の輝映');
      if(aCalc(x).byId(1249)!==15||aCalc(y).byId(1250)!==60||aCalc(y).byId(1249))throw Error('勲功の元素');
      for(const [lv,bonus] of [[3,19.5],[10,30]]){
        x.tl[2]=lv;
        if(aCalc(x).byId(1246)!==bonus||aCalc(y).byId(1246)!==bonus)throw Error('新世界へ Lv'+lv);
      }
      x.direct['seal胡桃']=true;x.tl[2]=14;
      if(aCalc(x).byId(1247)!==24||aCalc(y).byId(1247)||aCalc(x).byId(1246))throw Error('勲功分配・未登録倍率');
    }''')
    # 2026-12-26 の総点検：置き換わる強化を足さない、層数・人数・エネルギー量、抜けていた特殊乗算
    audit=page.evaluate("""()=>{
      const out=[],[x,y,z,u]=AS.s;
      const set=(c,ids,o={},party=[])=>{
        AS.s.forEach((q,i)=>Object.assign(q,{c:i?party[i-1]||null:c,b:{},direct:{},cl:13,tl:[10,10,10],w:null}));AS.i=0;AS.star={星電導:ids.some(i=>[227,1275,236,480].includes(i)),星拡散:false};
        for(const i of ids){const r=bRows(x).find(r=>r[7].id===i);if(!r){out.push(c+' 行なし '+i);continue}
          const v=bDefault(r);if(o[i]!=null)v[2].n=o[i];x.b[bId(r)]=v}
        try{aRender()}catch(e){out.push(c+' '+e.message)}
        return aCalc(x)};
      const eq=(l,a,b)=>{if(!(Math.abs(a-b)<1e-6))out.push(l+' '+a+' != '+b)};
      const sum=(l,c,ids,k,n,o,party)=>{const R=set(c,ids,o,party);eq(l,R.sum(k),n)};
      const base=(c,k,party)=>set(c,[],{},party).sum(k);
      const add=(l,c,ids,k,n,o,party)=>{const b=base(c,k,party);eq(l,set(c,ids,o,party).sum(k)-b,n)};
      add('ネフェル2凸','ネフェル',[97,101],'em',200);
      add('旅人氷2凸','旅人・氷',[595,596],'em',120);
      add('刻晴6凸','刻晴',[226],'d雷',24,{226:4});
      add('オロルン2凸','オロルン',[245,246],'d雷',32,{246:3});
      add('サンドローネ2凸','サンドローネ',[479,480],'cdca',100,{480:3});
      add("プルーネ2凸","プルーネ",[62,63],"atkP",40,{63:6});
      for(const [n,e] of [[1,0],[2,100]])add('アリョーシャ6凸熟知'+n,'アリョーシャ',[237],'em',e,{237:n});
      {const a=set('アリョーシャ',[233,236]);const f=a.byId(233),g=a.byId(236);const b=set('アリョーシャ',[233,236,237],{237:2});
       eq('アリョーシャ233',b.byId(233),2*f);eq('アリョーシャ236',b.byId(236),2*g)}
      eq('シグウィン',set('シグウィン',[645],{645:2}).byId(645),10);
      for(const [party,n] of [[[],60],[['ベネット'],80],[['ベネット','香菱'],100],[['ベネット','香菱','胡桃'],100]])eq('リネ'+party.length,set('リネ',[307],{},party).byId(307),n);
      eq('ミカ',set('ミカ',[556],{556:5}).byId(556),50);
      {const a=set('スカーク',[490],{490:12}).byId(490);eq('スカーク2凸',set('スカーク',[490],{490:22}).byId(490)/a,22/12)}
      {const a=set('ローエン',[482],{482:100}).byId(482);eq('ローエン1凸',set('ローエン',[482],{482:300}).byId(482)/a,3)}
      {const R=set('バレリー',[1275,227],{227:100});eq('バレリー突破4',R.byId(227)/R.byId(1275),.9/1.3133);
       eq('バレリー40',set('バレリー',[1275,227]).byId(227)/R.byId(227),.4)}
      for(const [name,ids] of [['ウェンティ',[49,50]],['スクロース',[92,93]],['アルベド',[419,421]],['フィッシュル',[258,259,1281,1282]],['クレー',[330]]]){
        const r=set(name,ids);
        for(const id of ids)eq(name+' 魔導1名 '+id,r.byId(id),0);
        if(name==='アルベド'){
          eq('白芒の書の項目数',bRows(x).filter(row=>row[1].includes('白芒の書')).length,2);
          const a=set(name,ids,{},['モナ']);
          eq('陽華と銀華',a.sum('tna'),(a.def.base+a.def.add)*.014)
        }
      }
      const venti=ids=>{set('ウェンティ',ids);return hits().filter(h=>h[5]==='sk').map(h=>h[2])};
      const beforeV=venti([]),afterV=venti([52]);
      eq('風吹く時・一回押し',afterV[0],beforeV[0]*3);eq('風吹く時・長押し',afterV[1],beforeV[1]);
      add('フィッシュル6凸','フィッシュル',[259,1282],'em',180,{},['モナ']);
      add('フィッシュル6凸攻撃','フィッシュル',[258,1281],'atkP',45,{},['モナ']);
      eq('ドゥリン通常',set('ドゥリン',[282]).byId(282),20);eq('ドゥリン魔導',set('ドゥリン',[282],{},['ニコ']).byId(282),35);
      eq('リンネア4凸',set('リンネア',[379]).byId(379),50);
      {const R=set('リンネア',[375,1283]);eq('リンネア6凸',R.byId(1283)/R.byId(375),.5)}
      {const R=set('リオセスリ',[508,1284]);eq('リオセスリ1凸',R.byId(508)+R.byId(1284),200)}
      {set('イルーガ',[438,439,440,444,445,446],{},['千織']);const R=(AS.s.reverse(),AS.s.unshift(AS.s.splice(2,1)[0]),aCalc(AS.s[0]));
       eq('イルーガ率',R.byId(438)+R.byId(444),10);eq('イルーガダメ',R.byId(439)+R.byId(445),30);eq('イルーガ熟知',R.byId(440)+R.byId(446),80);
       AS.s.splice(0,4,x,y,z,u)}
      // 攻撃を限定した特殊乗算：対象の攻撃だけが倍率どおりに増える
      const dmg=()=>Object.fromEntries(hits().map(r=>[r[5]+'|'+r[0],r[2]]));
      const ratio=(l,c,id,n,re,want,direct={},party=[])=>{
        const run=on=>{set(c,on?[id]:[],{[id]:n},party);AS.star={星電導:!!direct.mode||id===1280||id===1279,星拡散:id===1278};Object.assign(x.direct,direct);aRender();return dmg()};
        const a=run(false),b=run(true);let hit=0;
        for(const k in a){const e=re.test(k)?want(k):1;if(re.test(k))hit++;if(!(Math.abs(b[k]/a[k]-e)<2e-3))out.push(l+' '+k+' '+b[k]/a[k]+' != '+e)}
        if(!hit)out.push(l+' 対象なし '+Object.keys(a).join(' / '))};
for(const [n,na,bu] of [[1,1.1,1.05],[2,1.2,1.15],[3,1.7,1.6]])
        ratio('スカーク'+n,'スカーク',1277,n,/^(na|bu)[|].*(斬撃|段)/,k=>k.startsWith('bu')?bu:na);
      ratio('ヴェスナ','ヴェスナ',1278,6,/霊剣/,()=>1.6);
for(const [party,n] of [[['ベネット','香菱'],30],[['ベネット','行秋'],30],[['ベネット','行秋','タルタリヤ'],0]])eq('ヤフォダ'+party,set('ヤフォダ',[],{},party).byId(1286),n);
      ratio('ミティヤ','ミティヤ',1285,1,/安定状態コア/,()=>1.15);
      ratio('サンドローネ光線','サンドローネ',1279,10,/負温度エネルギー光線/,()=>2,{mode:'星電導'});
      ratio('サンドローネ弾','サンドローネ',1280,1,/プリズム弾・2発目/,()=>4,{mode:'星電導'});
      // リオセスリ：星電導の倍率は元の60%/80%、1凸は星電導ダメージバフ、2凸（星電導以外）は別枠の乗算（2026-12-26 ユーザー確認）
      {const run=(ids,d={},inf=true)=>{set('リオセスリ',ids);x.inf={on:inf};AS.star={星電導:!!d.mode,星拡散:false};Object.assign(x.direct,d);aRender();return Object.fromEntries(hits().map(r=>[r[0],r]))};
       const m={mode:'星電導',c6:true},a=run([],m),b=run([511],m),c=run([512],m);
       const f=(o,re)=>Object.keys(o).filter(k=>re.test(k));
       const five=/リペルブロー・5段|5段・氷柱/,ten=/天輝/;
       for(const k in a){const r1=b[k][2]/a[k][2],r2=c[k][2]/a[k][2];
         if((r1>1.05)!==five.test(k)||(r2>1.05)!==ten.test(k))out.push('リオセスリ1凸範囲 '+k+' '+r1+' '+r2)}
       if(f(a,five).length!==2||f(a,ten).length!==2)out.push('リオセスリ星電導の攻撃 '+Object.keys(a));
       const txt=document.querySelector('#aDm').innerText;if(!/79\\.74%/.test(txt))out.push('リオセスリ3段倍率 '+txt.slice(0,600));
       for(const inf of [false,true]){const p=run([],{},inf),q=run([1287],{},inf);
         for(const k in p){const e=/^\\d段/.test(k)?1.25:/^重撃|誅罰の氷柱/.test(k)?1.3:1;eq('リオセスリ2凸'+inf+k,Math.round(q[k][2]/p[k][2]*1000)/1000,e)}}
       const n=run([1287],m),o=run([],m);for(const k in o)eq('星電導中の2凸 '+k,n[k][2],o[k][2])}
      // 旧保存・同時に起きない状態
      set('ミティヤ',[168,169]);eq('ミティヤ2凸',aCalc(x).byId(168)&&aCalc(x).byId(169),0);
      return out}""")
    assert not audit,'\n'.join(audit)
    page.evaluate("()=>{const x=AS.s[0];AS.star={星電導:false,星拡散:false};AS.s.forEach((q,i)=>Object.assign(q,{c:i?null:'リオセスリ',b:{},direct:{},cl:13}));AS.i=0;aRender()}")
    shown=lambda:page.locator('#aBf').inner_text()
    assert '125%' in shown() and '天輝' not in shown()
    page.click('[data-star=星電導]')
    assert '125%' not in shown() and '天輝' in shown()
    # 輝映：チーム共通の選択からキャラごとに判定。両方に入れるキャラは星電導優先、片方だけのキャラは対応する方
    page.evaluate("""()=>{
      const [x,y,z,u]=AS.s;['オデット','ヴェスナ','リオセスリ','七七'].forEach((c,i)=>Object.assign(AS.s[i],{c,b:{},direct:{},inf:{},cl:13,tl:[10,10,10],w:null}));AS.i=0;
      const is=(e,w,want)=>{AS.star={星電導:e,星拡散:w};const got=AS.s.map(starMode).join();if(got!==want)throw Error(e+' '+w+' '+got)};
      is(false,false,',,,');is(true,false,'星電導,,星電導,星電導');is(false,true,'星拡散,星拡散,,星拡散');is(true,true,'星電導,星拡散,星電導,星電導');
      // 対応する反応・元素（オデット2凸470・七七542）は状態から自動で決まる
      const put=(g,i)=>{const r=bRows(g).find(r=>r[7].id===i);g.b[bId(r)]=bDefault(r)};put(x,470);put(u,542);
      const ids=()=>[470,542].flatMap(i=>aCalc(x).effects.filter(e=>e[0]===i).map(e=>e[1])).sort().join();
      const want=(e,w,t)=>{AS.star={星電導:e,星拡散:w};aRender();const S=aCalc(x).S,g=['rd氷','rd雷','rd風','星電導','星拡散'].filter(k=>(S[k]||[]).some(v=>/オデット|雪鳥|七宝/.test(v[0]))).join();if(g!==t)throw Error('輝映の元素 '+g+' != '+t)};
      want(true,false,'rd氷,rd雷,星電導');want(false,true,'rd氷,rd風,星拡散');want(false,false,'');want(true,true,'rd氷,rd雷,星電導');
      if(document.documentElement.scrollWidth>375)throw Error('輝映 横幅');
    }""")
    # 武器・聖遺物の輝映・星反応の条件も「起こす星反応」から自動判定
    page.evaluate("""()=>{
      const x=AS.s[0],v=(k)=>aCalc(x).sum(k),set=(c,w,we={},f=null)=>{AS.s.forEach((q,i)=>Object.assign(q,{c:[c,'オデット','ミティヤ',null][i],b:{},direct:{},inf:{},w:null,we:{},ae:{},wr:1,st:{f:null,t:[],o:[],r:{}}}));x.w=w;x.we=we;x.st.f=f};
      const run=(e,w)=>{AS.star={星電導:e,星拡散:w};aRender()};
      const eq=(n,got,want)=>{if(JSON.stringify(got)!==JSON.stringify(want))throw Error(n+' '+JSON.stringify(got)+' '+JSON.stringify(want))};
      const all=f=>[[0,0],[1,0],[0,1],[1,1]].map(([e,w])=>{run(!!e,!!w);return f()});
      const src=(k,n)=>+(aCalc(x).S[k]||[]).filter(a=>a[0]===n).reduce((s,a)=>s+a[1],0).toFixed(2);
      set('七七','新たなる枝',{繁茂:3});eq('新たなる枝',all(()=>[src('atkP','新たなる枝'),src('em','新たなる枝'),src('星反応','新たなる枝')]),[[12,60,0],[18,0,24],[18,0,24],[18,0,24]]);
      if(document.querySelector('#wePanel [data-we="輝映・星閃"]'))throw Error('手動の輝映が残存');
      if(!document.querySelector('#wePanel').textContent.includes('輝映・星閃：適用中'))throw Error('自動表示');
      // 輝映に入れないキャラは変わらない
      set('刻晴','新たなる枝',{繁茂:3});eq('新たなる枝・輝映なし',all(()=>src('em','新たなる枝')),[60,60,60,60]);
      set('八重神子','秘星の聖典',{晶質調合:1,'炉中の法則':3});eq('秘星の聖典',all(()=>src('星電導会心','秘星の聖典')),[0,36,0,36]);
      set('八重神子','雪に沈む心');eq('雪に沈む心',all(()=>src('星反応','雪に沈む心')>0),[false,true,false,true]);
      // 星反応後：装備者がその反応を起こせる時だけ（雷は星拡散を起こせない）
      set('八重神子','胸中の谺');eq('胸中の谺',all(()=>src('星反応','胸中の谺')),[0,16,0,16]);
      set('七七',null,{},'紅血の証');eq('紅血の証',all(()=>src('星拡散','紅血の証')),[0,0,40,40]);
      set('七七',null,{},'炉炎溶錬の心');eq('炉炎溶錬の心',all(()=>src('星反応','炉炎溶錬の心')),[0,50,50,50]);
      // 超電導でも満たせる条件は、星電導を選んでいない間だけ手動のチェック
      set('七七',null,{},'影に沈む幻');eq('影に沈む幻',all(()=>[src('cr','影に沈む幻'),!!document.querySelector('#aePanel input[type=checkbox]')]),[[0,true],[16,false],[0,true],[16,false]]);
      run(false,false);x.ae={'影に沈む幻|超電導・星電導の影響を受けた敵':1};aRender();eq('影・手動',src('cr','影に沈む幻'),16);
      // 旧保存：手動の輝映・星反応のチェックは星反応の選択へ
      set('七七','新たなる枝',{繁茂:3,'輝映・星閃':1});run(false,false);window.old3=JSON.stringify(AS);
      set('七七',null,{},'紅血の証');x.ae={'紅血の証|星拡散後':1};window.old4=JSON.stringify(AS);
      if(document.documentElement.scrollWidth>375)throw Error('装備 横幅');
      ['オデット','ヴェスナ','リオセスリ','七七'].forEach((c,i)=>Object.assign(AS.s[i],{c,w:null,we:{},ae:{},b:{},st:{f:null,t:[],o:[],r:{}}}));aRender();
    }""")
    gear=page.evaluate('[old3,old4]')
    # 自身への元素付与：ヴェスナの臨戦、旅人の「異邦の〜」の特殊な重撃（どちらも味方の付与で上書きされない）
    page.evaluate("""()=>{
      const [x,y]=AS.s,el=re=>[...new Set(hits().filter(a=>re.test(a[0])).map(a=>a[4]))].join();
      const set=c=>{AS.s.forEach((q,i)=>Object.assign(q,{c:[c,'重雲'][i]||null,b:{},direct:{},inf:{},cl:13,tl:[10,10,10],w:null,we:{},ae:{},st:{f:null,t:[],o:[],r:{}}}));aRender()};
      const eq=(n,re,w)=>{const g=el(re);if(g!==w)throw Error(n+' '+g+' != '+w)};
      set('ヴェスナ');eq('ヴェスナ通常',/^\\d段|重撃|落下/,'物理');
      document.querySelector('#enhance [data-inf=on]').click();eq('ヴェスナ臨戦',/^\\d段|重撃|落下/,'風');
      y.inf={on:true};aRender();eq('ヴェスナ臨戦・重雲',/^\\d段|重撃|落下/,'風');
      x.inf={};aRender();eq('ヴェスナ・重雲',/^\\d段|重撃|落下/,'氷');
      for(const [c,e,rate,...ids] of [['旅人・炎','炎',200,575],['旅人・水','水',150,587],['旅人・雷','雷',100,598],['旅人・風','風',60,601],['旅人・岩','岩',120,604],['旅人・草','草',80,609]]){
        set(c);eq(c,/^\\d段|重撃ダメージ|落下/,'物理');
        for(const r of bRows(x))if(ids.includes(r[7].id))x.b[bId(r)]=bDefault(r);aRender();
        eq(c+'重撃',/^重撃ダメージ/,e);eq(c+'通常',/^\\d段|落下/,'物理');
        const ca=()=>hits().find(a=>/^重撃ダメージ/.test(a[0]))[2],on=ca(),keep=x.b;x.b={};aRender();const off=ca();x.b=keep;aRender();if(!(on>off*1.2))throw Error(c+' 加算 '+rate+' '+off+' '+on);
        y.inf={on:true};aRender();eq(c+'重撃・重雲',/^重撃ダメージ/,e);
      }
      // ファルカ：編成の元素（炎→水→雷→氷の優先順）で右手側が変わる。突破1の元素ダメージが左右に等しく乗るので比で確認
      set('ファルカ');y.c=null;aRender();
      const plain=Object.fromEntries(hits().map(a=>[a[0],a[2]])),n0='疾風怒涛・2段ダメージ';
      eq('ファルカ単独',/^(疾風怒涛|出づる四風|蒼牙|スキル)/,'風');
      y.c='重雲';AS.s[2].c='行秋';aRender();
      eq('ファルカ右手',/・右手（/,'水');eq('ファルカ左手',/・左手（/,'風');eq('ファルカ爆発1',/^スキル1段/,'水');eq('ファルカ爆発2',/^スキル2段/,'風');
      const rows=hits().filter(a=>a[0].startsWith(n0));if(rows.length!==2||Math.abs(rows[1][2]/rows[0][2]-110.1/59.3)>.01||rows[0][2]+rows[1][2]<plain[n0])throw Error('ファルカ合計 '+JSON.stringify([rows,plain[n0]]));
      if(!(rows.find(a=>a[4]==='水')[2]>rows.find(a=>a[4]==='風')[2]))throw Error('ファルカ左右');
      // 攻撃順（2026-12-26 ユーザー確認）
      const order=['1段','2段','3段','4段','5段','重撃'].map(n=>hits().filter(a=>a[0].startsWith('疾風怒涛・'+n)).map(a=>a[4]==='風'?'左':'右').join('')).concat(['出づる四風','蒼牙'].map(n=>hits().filter(a=>a[0].startsWith(n)).map(a=>a[4]==='風'?'左':'右').join(''))).join();
      if(order!=='右,左右,左右,右左,右左,右左,右左,右左')throw Error('ファルカ攻撃順 '+order);
      AS.s[3].c='ベネット';aRender();eq('ファルカ優先順',/・右手（/,'炎');
      ['オデット','ヴェスナ','リオセスリ','七七'].forEach((c,i)=>Object.assign(AS.s[i],{c,inf:{},b:{}}));aRender();
    }""")
    # 味方への元素付与は付与者の名前を示す
    page.evaluate("""()=>{
      const has=(s,w=true)=>{if(document.querySelector('#enhance').innerText.includes(s)!==w)throw Error('付与者 '+s+' / '+document.querySelector('#enhance').innerText)};
      const fx=()=>{[...document.querySelectorAll('#aDm .admr')].find(r=>r.innerText.startsWith('1段')).click();const t=document.querySelector('#aFx .afxs').innerText;document.querySelector('#aFxX').click();return t};
      AS.s.forEach((q,i)=>Object.assign(q,{c:['刻晴','ベネット','キャンディス','重雲'][i],b:{},direct:{},inf:{},cl:13,w:null}));AS.i=0;
      for(const [i,n,e] of [[1,'ベネット','炎'],[2,'キャンディス','水'],[3,'重雲','氷']]){
        AS.s.forEach((q,j)=>q.inf={on:j===i});aRender();has(n+'「');has('通常攻撃：'+e+'（'+n+'の元素付与）');has('優先される付与',false);
        if(!fx().includes(e+'（'+n+'の元素付与）'))throw Error('計算式の付与者 '+fx())}
      AS.s.forEach((q,j)=>q.inf={on:j===1||j===2});aRender();has('優先される付与：水元素（キャンディス）');
      AS.s.forEach((q,j)=>q.inf={on:j===0});aRender();has('通常攻撃：雷');has('の元素付与',false);if(fx().includes('元素付与'))throw Error('自己付与');
      if(document.documentElement.scrollWidth>375)throw Error('付与者 横幅');
      // 弓・法器がオンフィールドなら書かない（付与者のタブでも同じ）。チェック欄は残す
      for(const c of ['甘雨','八重神子']){AS.s[0].c=c;AS.s.forEach((q,j)=>q.inf={on:j>0});AS.i=0;aRender();
        if(/付与|通常攻撃：/.test(document.querySelector('#enhance').innerText))throw Error(c+' 対象外の表示');
        AS.i=1;aRender();has('出場者への付与',false);if(!document.querySelector('#enhance [data-inf=on]'))throw Error('付与者のチェック');AS.i=0}
      ['オデット','ヴェスナ','リオセスリ','七七'].forEach((c,i)=>Object.assign(AS.s[i],{c,inf:{},b:{}}));aRender();
    }""")
    # 旧保存（キャラごとの輝映、輝映が条件のチェック）の引き継ぎ
    page.evaluate("()=>{const o=JSON.parse(JSON.stringify(AS));delete o.star;o.s.forEach((x,i)=>{x.b={};x.direct={mode:i?'':'星拡散'}});window.old1=JSON.stringify(o);o.s[0].direct={};o.s[2].b={};const g=AS.s[2],r=bRows(g).find(r=>r[7].id===511);o.s[2].b[bId(r)]=bDefault(r);window.old2=JSON.stringify(o)}")
    olds=page.evaluate('[old1,old2]')+gear
    page.route('**/weapons.json*',lambda route:(__import__('time').sleep(.4),route.continue_()))
    for old,want in zip(olds,[[False,True],[True,False],[True,False],[False,True]]):
        page.evaluate('v=>{persistInput=()=>{};localStorage.gauto=v}',old)
        page.reload(wait_until='networkidle')
        # 引き継ぎは buffs.json の取得後に行うので、終わるまで待つ
        page.wait_for_function('w=>JSON.stringify(Object.values(AS.star))===JSON.stringify(w)',arg=want,timeout=8000)
        assert page.evaluate('Object.values(AS.star)')==want and not page.evaluate("'starOld' in AS"),want
        assert not page.evaluate("AS.s.some(g=>[g.we,g.ae].some(o=>Object.keys(o||{}).some(k=>/輝映|星拡散後/.test(k))))")
    page.unroute('**/weapons.json*')
    assert not errors,errors
    # アルベドの旧重複欄だけがオンだった場合も統合先に復元する。
    page.evaluate("""localStorage.gauto=JSON.stringify({s:[{c:'アルベド',b:{
      '固有天賦|魔女からの贈り物・白芒の書|2':['auto',0,{}],
      '固有天賦|魔女からの贈り物・白芒の書|4':['auto',0,{}]}},{c:'モナ'},{c:'胡桃'}]})""")
    page.reload(wait_until='networkidle')
    assert page.locator('[data-bc*="白芒の書"]:checked').count()==2
    page.evaluate("AS.s[1].c=null;aRender()")
    assert page.locator('[data-bc*="白芒の書"]:disabled:not(:checked)').count()==2
    assert page.evaluate("aCalc(AS.s[0]).sum('tna')")==0
    # 天賦の到着前に装備・バフを描画しても取得済みデータを破棄しない
    page.evaluate("""localStorage.gauto=JSON.stringify({s:['アナスターシャ','ベネット','スクロース','シトラリ'].map(c=>({c,rx:'amp1',tl:[10,10,10]}))})""")
    pending=[]
    page.route('**/data-ice.json*',lambda r:pending.append(r),times=1)
    page.reload(wait_until='domcontentloaded')
    page.wait_for_function("""()=>typeof AS!=='undefined' && bRows(AS.s[0]).some(r=>r[7]?.id===1246)
        && document.querySelector('[data-p=w]') && document.querySelector('[data-p=a]')""",timeout=10000)
    pending[0].continue_()
    page.wait_for_selector('.atlJump[data-talent=b]',state='attached')
    assert page.locator('#aPan [data-p=w]').count()==1 and page.locator('#aPan [data-p=a]').count()>0
    assert '読み込めませんでした' not in page.locator('#aPan').text_content()
    assert not errors,errors
    print('OK',result)
    browser.close()
