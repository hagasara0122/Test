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
    errors=[]
    page.on('pageerror',lambda exc:errors.append(str(exc)))
    # Expose helpers only in this test page.
    html=Path('index.html').read_text().replace('function bAct(x,',
        'Object.assign(window,{AS,hits:()=>ADP.flatMap(p=>p.r),weaponPanel,weapons:()=>AW.w,rankSeries,enhancements,asv,replaceable,infused,aCalc,bRows,bId,bVal,bDefault,bRefs,bChoices,aRender,catalog:()=>ABD.c});function bAct(x,')
    page.route('**/',lambda route:route.fulfill(content_type='text/html',body=html))
    page.goto('http://127.0.0.1:'+str(server.server_port),wait_until='networkidle')
    page.click('#vt-auto')
    page.click('.apick[data-p="c"]')
    page.locator('#aPkG .apki[data-n="ドゥリン"]').click()
    bonuses=page.locator('#aReactionBonuses')
    assert bonuses.locator('.astg > div').count()==28
    vap=page.locator('.abf').filter(has_text='蒸発反応によるダメージ+40%').locator('input[type=checkbox]')
    vap.check()
    assert bonuses.locator('.astg > div:first-child b').first.inner_text()=='40.0%'
    assert bonuses.locator('.astg > div').nth(1).locator('b').inner_text()=='0.0%'
    vap.uncheck()
    row=page.locator('.abf[data-bid*="底無き想い"]')
    def elements():
        data=page.locator('#aSt .astg').first.inner_text().splitlines()
        return dict(zip(data[::2],data[1::2]))
    row.locator('input[type=checkbox]').check()
    assert elements()['炎']=='50.0%' and elements()['水']=='0.0%'
    for el in '水氷雷風岩草':
        row.locator(f'[data-el="{el}"]').tap()
        assert elements()[el]==elements()['炎']=='50.0%'
    assert elements()['物理']=='0.0%'
    row.locator('[data-el="水"]').tap()
    page.reload(wait_until='networkidle')
    assert elements()['水']=='0.0%' and elements()['氷']=='50.0%'
    page.evaluate("""()=>{const s=JSON.parse(localStorage.gauto);for(const key in s.s[0].b)s.s[0].b[key]=['',0];localStorage.gauto=JSON.stringify(s)}""")
    page.reload(wait_until='networkidle')
    assert elements()['炎']=='50.0%' and elements()['氷']=='0.0%'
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
          if(!values.length||values.some(z=>!Number.isFinite(z[1])))throw Error(name+' '+i);
          total++;
        }
        const R=aCalc(x);
        if(!R||R==='load'||!Number.isFinite(R.atk.add))throw Error(name);
        aRender();
      }
      function set(slot,name,...ids){
        slot.c=name;slot.b={};slot.cl=13;slot.inf={on:name==='ベネット'};
        for(const r of bRows(slot))if(ids.includes(r[7].id))slot.b[bId(r)]=bDefault(r);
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
      const ben=R.S.atkF.filter(([src])=>src.includes('ベネット')).reduce((s,r)=>s+r[1],0);
      if(Math.abs(ben-base*1.21)>.001)throw Error('ベネット');
      set(z,'楓原万葉',40);pick(z,40,'炎','水');set(u,'フリーナ',653);
      const r=aCalc(y);
      if(Math.abs(r.sum('d炎')-125-aCalc(z).sum('em')*.04)>.001)throw Error('万葉');
      set(z,'シロネン',390,391);const h=aCalc(y);aRender();
      return [total,v,r.sum('inheal'),r.sum('d物理'),h.sum('rd炎'),h.sum('rd岩'),h.sum('rd水'),document.documentElement.scrollWidth]
    }""")
    assert result==[730,[65,50,50,0,40,40,40,20],30,75,56,0,36,375],result
    page.evaluate("""()=>{
      const [x,y,z,u]=AS.s;
      const set=(g,n)=>Object.assign(g,{c:n,b:{},inf:{on:false},cl:13,tl:[10,10,10]});
      const assert=(ok,n)=>{if(!ok)throw Error(n)};
      const near=(a,b)=>Math.abs(a-b)<.001;
      const normal=()=>document.querySelector('#aDm .admr').innerText;
      const toggle=()=>document.querySelector('[data-inf=on]').click();
      assert(Object.keys(enhancements).length===29,'対象数');
      for(const g of [y,z,u])set(g,null);for(const n in enhancements){
        set(x,n);aRender();
        const before=normal(),prev=aCalc(x);toggle();
        const r=aCalc(x);
        assert(x.inf.on&&normal()!==before&&!document.querySelector('#aDm').textContent.includes('NaN'),n+' ON '+normal());
        assert(document.documentElement.scrollWidth===375,n+' layout');
        const check={宵宮:['mulna',61.7],放浪者:['mulca',43],リオセスリ:['mulna',70.3],胡桃:['atkF',Math.min((r.hp.base+r.hp.add)*.0626,4*r.atk.base)],荒瀧一斗:['atkF',(r.def.base+r.def.add)*1.037],ノエル:['atkF',(r.def.base+r.def.add)*.72],魈:['tna',95.2],ナヴィア:['tna',40],フリーナ:['fna',(r.hp.base+r.hp.add)*.18],エミリエ:['fna',(r.atk.base+r.atk.add)*3],アルレッキーノ:['fna',(r.atk.base+r.atk.add)*2.38]}[n];
        if(check)assert(near(r.sum(check[0])-prev.sum(check[0]),check[1]),n+' '+r.sum(check[0])+' vs '+check[1]);
        if(n==='ドール'){
          document.querySelector('#enhance [data-el="水"]').click();
          assert(normal().includes('水'),'ドールの選択');
        }
        if(n==='アルレッキーノ'){
          document.querySelector('[data-inf=extra]').click();
          assert(near(aCalc(x).sum('fna'),(r.atk.base+r.atk.add)*3.38),'命の契約');
        }
        toggle();assert(normal()===before,n+' OFF');
      }
      set(x,'刻晴');set(y,'ベネット');set(z,'キャンディス');set(u,'重雲');
      function flip(i){AS.i=i;aRender();toggle();AS.i=0;aRender()}
      const initial=aCalc(x).sum('atkF');flip(0);assert(normal().includes('雷'),'刻晴');
      flip(1);assert(normal().includes('炎')&&near(aCalc(x).sum('atkF')-initial,aCalc(y).atk.base*1.21),'ベネット');
      flip(2);assert(normal().includes('水'),'水優先');
      flip(3);assert(normal().includes('氷'),'最後の氷');
      flip(1);assert(normal().includes('氷')&&aCalc(x).sum('atkF')===initial,'氷優先');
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
          if(!txt.querySelector('.bf')||txt.textContent!==w.e.replace(rankSeries,s=>s.split('/')[i-1]))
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
        Object.assign(AS.s[0],{c,w:null,we:{},b:{},cl:13,tl:[10,10,10],inf:{},direct:{mode,q10:200}});
        aRender();
        const rows=hits();
        if(!rows.some(a=>a[0].startsWith(mode+'・'))||rows.some(a=>!Number.isFinite(a[2]+a[3])))throw Error(c+JSON.stringify(rows));
      }
    }""")
    page.locator('[data-direct=mode][data-value=""]').tap()
    assert not page.evaluate("hits().some(a=>a[0].startsWith('星電導・'))")
    page.locator('[data-direct=mode][data-value=星拡散]').tap()
    assert page.evaluate("hits().filter(a=>a[0].startsWith('星拡散・')).length")==3
    page.locator('[data-direct=mode][data-value=星電導]').tap()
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
    page.click('#vt-dmg')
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
    assert not errors,errors
    print('OK',result)
    browser.close()
