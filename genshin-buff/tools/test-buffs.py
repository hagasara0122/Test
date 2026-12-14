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
    browser=pw.chromium.launch(executable_path=shutil.which('chromium'))
    page=browser.new_page(has_touch=True,viewport={'width':375,'height':812})
    errors=[]
    page.on('pageerror',lambda exc:errors.append(str(exc)))
    # Expose helpers only in this test page.
    html=Path('index.html').read_text().replace('function bAct(x,',
        'Object.assign(window,{AS,aCalc,bRows,bId,bVal,bDefault,bRefs,bChoices,aRender,catalog:()=>ABD.c});function bAct(x,')
    page.route('**/',lambda route:route.fulfill(content_type='text/html',body=html))
    page.goto('http://127.0.0.1:'+str(server.server_port),wait_until='networkidle')
    page.click('#vt-auto')
    page.click('#at0')
    page.locator('#aPkG .apki[data-n="ドゥリン"]').click()
    bonuses=page.locator('#aReactionBonuses')
    assert bonuses.locator('.astr').count()==28
    vap=page.locator('.abf').filter(has_text='蒸発反応によるダメージ+40%').locator('input[type=checkbox]')
    vap.check()
    assert bonuses.locator('[data-id="rx-蒸発-"] summary b').inner_text()=='40.0%'
    assert bonuses.locator('.astr').nth(1).locator('b').inner_text()=='0.0%'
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
        slot.c=name;slot.b={};slot.cl=13;
        for(const r of bRows(slot))if(ids.includes(r[7].id))slot.b[bId(r)]=bDefault(r);
      }
      function pick(slot,i,...opts){slot.b[bId(bRows(slot).find(r=>r[7].id===i))][2].choice=opts}
      set(x,'ナヒーダ',143);aRender();
      const panel=document.querySelector('#aReactionBonuses');
      if(!panel.textContent.includes('烈開花・会心ダメージ')||panel.querySelectorAll('details').length!==8)throw Error('反応会心');
      set(x,'ミティヤ',165);aRender();
      if(!document.querySelector('#aReactionBonuses').textContent.includes('星電導・基礎ダメージボーナス'))throw Error('星電導');
      set(x,'ドゥリン',282,288);set(y,'胡桃');set(z,'ベネット',359,1090);set(u,'鍾離',431);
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
    assert result==[730,[50,50,50,0,40,40,40,20],30,75,56,0,36,375],result
    assert not errors,errors
    print('OK',result)
    browser.close()
