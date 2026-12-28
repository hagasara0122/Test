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
    page.set_default_timeout(5000)
    html=Path('index.html').read_text().replace('function bAct(x,',
        'Object.assign(window,{bLock,odetteBonus,aCalc,bAct,optPlan,bDefault,bRows,bId,AS,aDmg,enR,asv,hits:()=>ADP,aRender});function bAct(x,')
    page.route('**/',lambda route:route.fulfill(content_type='text/html',body=html))
    page.goto('http://127.0.0.1:'+str(server.server_port),wait_until='networkidle')
    page.click('#vt-auto')
    page.click('.apick[data-p="c"]')
    page.locator('#aPkG .apki[data-n="ドゥリン"]').click()
    quick=page.locator('.dkRx button')
    assert quick.all_text_contents()==['蒸発','溶解']
    def selected_rx():
        return page.locator('#talTop [data-rx][aria-pressed=true]').get_attribute('data-rx')
    def burst_value():
        return page.evaluate("()=>hits().find(p=>p.g===2).r[0][3]")
    base=burst_value()
    quick.first.click()
    assert selected_rx()=='amp1' and burst_value()>base
    page.locator('#talTop [data-rx=amp2]').click()
    assert quick.last.get_attribute('aria-pressed')=='true'
    quick.last.click()
    assert selected_rx()=='' and burst_value()==base
    page.evaluate("()=>{AS.i=1;aRender()}")
    quick.first.click()
    assert page.evaluate("()=>AS.s[0].rx==='amp1'&&!AS.s[1].rx")
    quick.first.click()
    page.evaluate("()=>{AS.i=0;aRender()}")
    result=page.evaluate("""()=>{
      const initial=structuredClone(AS.s);
      function run(name,id=0,rx='',support=null){
        AS.s=structuredClone(initial);
        const x=AS.s[0];
        Object.assign(x,{c:name,w:null,b:{},cl:13,tl:[10,10,10],rx,inf:{},direct:{}});
        AS.s[1].c=support;
        if(name==='マーヴィカ')x.direct.mavBurst='on';
        if(id){
          const r=bRows(x).find(r=>r[7].id===id);
          x.b[bId(r)]=bDefault(r);
        }
        aDmg();
        return hits().flatMap(p=>p.r.map(([n,h,v,cc,e,t])=>({g:p.g,n,v,cc,e,t,lv:p.lv})));
      }
      function check(ok,msg){if(!ok)throw Error(msg)}
      for(const [name,gate,ids] of [
        ['セノ',2,[202]],['セノ',8,[203,204,205,206]],['ロサリア',2,[562]],['ロサリア',8,[563]],
        ['重雲',8,[572]],['アルベド',2,[416,417]],['アルベド',8,[418]],['凝光',8,[464]],
        ['カーヴェ',8,[158]],['ローエン',8,[485]],['兹白',2,[381]]]){
        run(name);
        const x=AS.s[0];
        for(const id of ids){
          const row=bRows(x).find(r=>r[7].id===id);
          x.b[bId(row)]=bDefault(row);
          for(const cl of [gate-1,gate,13,gate-1]){
            x.cl=cl;
            check(!!bLock(row,x)===(cl<gate),name+id+' 解放 '+cl);
            if(cl<gate)check(!aCalc(x).byId(id),name+id+' 保存値');
          }
        }
      }
      run('オデット');
      for(const [cl,atk,want] of [[7,3000,0],[8,990,0],[8,2000,15],[13,4000,30],[7,4000,0]]){
        AS.s[0].cl=cl;
        for(const r of ['星電導','星拡散','月感電'])check(odetteBonus(AS.s[0],{atk:{base:900,add:atk-900}},r)===(r==='月感電'?0:want),'オデット'+cl+r);
      }
      for(const name of ['バーバラ','リオセスリ','フリーナ']){
        run(name);
        const [x,g,n]=AS.s;
        g.c='ヴォジャニーツァ';n.c='ニコ';n.b={};
        for(const p of g.p){p.off=false;p.s=[['HP',15000]]}
        function compare(id){
          g.b={};
          if(id){const r=bRows(g).find(r=>r[7].id===id);g.b[bId(r)]=bDefault(r)}
          aDmg();return hits().flatMap(p=>p.r);
        }
        const base=compare(0),flat=compare(615);
        check(aCalc(x).sum('星拡散実数ダメージ加算')>0&&!aCalc(n).sum('flat水'),'メロディの対象者');
        const bonus=compare(623);
        check(base.filter(r=>r[0].includes('ミステリウム')).length===2,'ニコの影・合性');
        base.forEach(([label,,v,cc,e,t],i)=>{
          if(!['水','氷'].includes(e))return;
          const eligible=['na','ca','pl','sk','bu'].includes(t);
          check((flat[i][2]>v)===eligible&&(flat[i][3]>cc)===eligible,name+label+' メロディ');
          if(label.includes('ミステリウム'))check(t==='etc'&&flat[i][2]===v&&flat[i][3]===cc&&bonus[i][2]>v,name+label+' 元素バフ');
        });
      }
      for(const [name,id,target,crit] of [
        ['早柚',87,/旋舞蹴・一回押し/,false],['早柚',88,/旋舞蹴.*長押し/,false],
        ['フレミネ',552,/高圧粉砕/,false],['レイラ',560,/飛星/,false],
        ['エウルア',537,/光臨の剣|エネルギー1重/,false],['エミリエ',124,/スキルダメージ|瓶の攻撃|清露コロン/,false],
        ['リオセスリ',1287,/^[1-5]段|^重撃|誅罰の氷柱/,false],
        ['リオセスリ',513,/^スキルダメージ/,false],['ヌヴィレット',660,/衡平な裁量/,true],
        ['アルベド',416,/刹那の花/,false],['チャスカ',29,/^シャドウチェイサー弾/,true],
        ['クロリンデ',195,/駆猟|穿夜|^スキルダメージ|夜巡りの影|明燭の影/,false]]){
        const a=run(name),b=run(name,id),key=crit?'cc':'v';
        check(a.some(r=>target.test(r.n)),name+id+' 対象なし');
        a.forEach((r,i)=>check((b[i][key]>r[key]+1e-6)===target.test(r.n),name+id+r.n));
      }
      // 嘉明の固有天賦・6凸は踏雲献瑞だけ。通常天賦の落下期間・低空・高空も比較。
      function gaming(id){
        run('嘉明',id);
        return hits().filter(p=>p.g<=1).flatMap(p=>p.r.map(([name,,normal,crit],index)=>{
          const h=optPlan({g:p.g,index},'expected').hit;
          return {name,normal,crit,chance:h.chance,expected:h.expected};
        }));
      }
      const plain=gaming(0);
      check(plain.filter(r=>r.name.includes('落下')).length>=4,'嘉明の落下攻撃');
      for(const id of [341,343,344]){
        const rows=gaming(id);
        rows.forEach((r,i)=>{
          const b=plain[i];
          if(!r.name.includes('踏雲献瑞'))check(JSON.stringify(r)===JSON.stringify(b),'嘉明 '+id+r.name);
          else {
            check(r.expected>b.expected,'踏雲献瑞 期待値'+id);
            check(Math.abs(r.chance-b.chance-(id===343 ? 0.2 : 0))<1e-8,'踏雲献瑞 会心率');
            check(Math.abs(r.crit/r.normal-b.crit/b.normal-(id===344 ? 0.4 : 0))<1e-8,'踏雲献瑞 会心ダメージ');
            check((r.normal>b.normal)===(id===341),'踏雲献瑞 固有天賦');
          }
        });
      }
      const baseDehya=run('ディシア'),hp0=aCalc(AS.s[0]).hp;
      const c1=run('ディシア',310),D=aCalc(AS.s[0]),hp=D.hp.base+D.hp.add;
      check(Math.abs(hp-hp0.base*1.2-hp0.add)<1e-6,'ディシア1凸 HP');
      check(Math.abs(D.sum('fsk')-hp*.036)<1e-6&&Math.abs(D.sum('fbu')-hp*.06)<1e-6,'ディシア1凸 加算');
      const changed=c1.filter((r,i)=>r.cc>baseDehya[i].cc);
      check(changed.map(r=>r.g).join()==='1,1,1,2,2','ディシア1凸 対象');
      check(optPlan({g:1,index:0},'crit').hit.crit===c1.find(r=>r.g===1).cc,'ディシア1凸 最適化');
      const mav=run('マーヴィカ');
      for(const id of [298,301,293]){
        run('マーヴィカ',id).forEach((r,i)=>{
          const bike=r.g===2||r.n.startsWith('双駆輪')||r.n.includes('3秒ごと');
          const expect=id===298?!bike:id===301?bike:bike&&['na','ca','bu'].includes(r.t);
          check((r.cc>mav[i].cc+1e-6)===expect,id+JSON.stringify([r,mav[i]]));
        });
      }
      for(const [name,n,el,ty] of [
        ['クロリンデ','駆猟','雷','na'],['クロリンデ','穿夜','雷','na'],
        ['ヴァレサ','大火山おろし','雷','pl'],['チャスカ','マルチ照準一回押し','風','na'],
        ['フリーナ','霊息の棘','水','etc'],['クロリンデ','迸発の刃','雷','etc'],
        ['閑雲','閑雲衝撃波','風','pl'],['嘉明','踏雲献瑞','炎','pl'],
        ['荒瀧一斗','荒瀧逆袈裟','物理','ca'],['エウルア','光臨の剣基礎','物理','bu'],
        ['リネ','プロップアロー','炎','ca'],['リネ','クラッカーバレットの','炎','ca'],
        ['タルタリヤ','断流・破','水','na'],['ムアラニ','サメサメバイト','水','na'],
        ['シグウィン','思いやりバブル','水','ca'],['イアンサ','ライトニング','雷','ca'],
        ['フレミネ','ランク4','物理','sk'],['セトス','貫影の矢','雷','ca']]){
        const a=run(name).find(r=>r.n.includes(n));
        check(a&&a.e===el&&a.t===ty,name+n);
      }
      for(const name of ['旅人・水','ニコ','シュヴルーズ','エウルア','フレミネ','リネ','フリーナ','クロリンデ']){
        const base=run(name);
        for(const rx of ['amp1','amp2','agg']){
          const test=run(name,0,rx);
          base.forEach((r,i)=>{
            if(/霊息の棘|迸発の刃|ミステリウムの影|光臨の剣|ランク4|・物理/.test(r.n))
              check(r.v===test[i].v,name+r.n+rx);
          });
        }
      }
      for(const [name,id,count,pattern] of [
        ['マーヴィカ',299,8,/双駆輪|スキルダメージ/],['荒瀧一斗',415,3,/荒瀧逆袈裟|左一文字/],
        ['神里綾人',672,3,/瞬水剣/],['閑雲',35,3,/閑雲衝撃波/],
        ['ニィロウ',663,1,/^剣舞のステップ・水月ダメージ$/],['ディシア',314,1,/領域/],
        ['キィニチ',119,2,/廻狩貫鱗砲/],['旅人・水',585,1,/飛散する激流/],
        ['旅人・水',1095,1,/露雫/],['旅人・雷',600,1,/威光の落雷/],
        ['アルベド',430,1,/^生滅の花/],['セトス',248,3,/瞑弦の矢/],
        ['ムアラニ',639,1,/サメサメバイト/],['ナヴィア',403,1,/ロースラ晶弾/]]){
        const a=run(name),b=run(name,id);
        const changed=b.filter((r,i)=>Math.abs(a[i].cc-r.cc)>1e-6);
        check(changed.length===count&&changed.every(r=>pattern.test(r.n)),name+id+JSON.stringify(changed));
      }
      for(const [name,group,el] of [['セノ',2,'雷'],['ローエン',1,'氷'],['スカーク',1,'氷'],['タルタリヤ',1,'水']]){
        const a=run(name).filter(r=>r.g===group);
        check(a.some(r=>r.t==='na'&&r.e===el)&&a.some(r=>r.t==='ca'&&r.e===el),name);
      }
      for(const name of ['ダリア','ヤフォダ','プルーネ','イルーガ','七七']){
        const a=run(name);
        check([0,1,2].every(g=>a.some(r=>r.g===g&&r.v>0)),name+'倍率');
      }
      check(!run('ディシア').some(r=>r.n.includes('カット')),'軽減');
      check(run('ニィロウ').filter(r=>r.n.includes('ステップ')).map(r=>r.n).join()==='剣舞のステップ・1段ダメージ,旋舞のステップ・1段ダメージ,剣舞のステップ・2段ダメージ,旋舞のステップ・2段ダメージ,剣舞のステップ・水月ダメージ,旋舞のステップ・水輪ダメージ','舞');
      check(run('セトス').filter(r=>r.n.includes('貫影の矢')).length===1,'貫影');
      for(const [name,rx] of [['クレー','amp1'],['クレー','amp2'],['リサ','agg']]){
        const base=run(name),test=run(name,0,rx);
        const i=base.findIndex(r=>r.n.includes('落下期間'));
        check(i>=0&&test[i].v===base[i].v&&test[i].cc===base[i].cc,name+rx+'落下期間');
        const land=base.map((r,j)=>r.n.includes('低空/高空')?j:-1).filter(j=>j>=0);
        check(land.length===2&&land.every(j=>test[j].v>base[j].v&&test[j].cc>base[j].cc),name+rx+'着地');
        check(!optPlan({g:0,index:i},'crit').hit.reaction,name+rx+'落下期間の最適化');
      }
      function chasca(team,rx=''){
        run('チャスカ');
        team.forEach((c,i)=>AS.s[i+1].c=c);
        AS.s[0].rx=rx;
        aDmg();
        return hits().find(p=>p.g===2).r;
      }
      const bullets=team=>chasca(team).map(r=>r[4]+r[1]).join(',');
      check(bullets(['鍾離','ナヒーダ'])==='風1,風6','変換なし');
      check(bullets(['胡桃','ベネット','甘雨'])==='風1,炎4,氷2','同元素');
      const party=['行秋','刻晴'];
      check(bullets(party)==='風1,風2,水2,雷2','光溢');
      const base=chasca(party),vap=chasca(party,'amp1');
      check(vap[2][2]>base[2][2]&&vap[3][2]===base[3][2]&&vap[2][5]==='bu','光溢の蒸発');
      const plan=optPlan({g:2,index:2},'crit');
      check(plan.hit.element==='水'&&plan.hit.crit===vap[2][3]&&plan.mains.has('水元素ダメージ'),'光溢の最適化');
      AS.s[0].p[3].m='水元素ダメージ';AS.s[0].p[3].off=false;AS.s[0].p[3].l=20;AS.s[0].p[3].rank=5;
      aDmg();
      const goblet=hits().find(p=>p.g===2).r;
      check(goblet[2][2]>vap[2][2]&&goblet[3][2]===vap[3][2],'光溢の水杯');
      const a=run('胡桃')[0],b=run('胡桃',0,'','タルタリヤ')[0];
      check(a.lv===10&&b.lv===11&&b.v>a.v,'天賦Lv');
      aRender();
      check(document.documentElement.scrollWidth<=375,'幅');
      return 'OK';
    }""")
    page.evaluate("""()=>{
      const x=AS.s[0];x.c='シロネン';x.b={};
      const r=bRows(x).find(r=>r[7].id===391);
      x.b[bId(r)]=bDefault(r);
      const old=bRows(x).find(r=>r[7].id===396);
      x.b[bId(old)]=bDefault(old);
      localStorage.gauto=JSON.stringify(AS);
    }""")
    page.reload(wait_until='networkidle')
    page.click('#vt-auto')
    check=page.locator('#aBf [data-bc*="ヨワル・スクラッチ"]')
    assert check.count()==1 and check.is_checked()
    # 2026-12-19 ユーザー指定：スキルは炎水氷雷2種類以上で発動。未満でも2凸なら岩の耐性ダウンと岩へのバフだけ。岩の常時発動はなし
    c2=page.locator('#aBf [data-bc*="燎原リミックス"]')
    assert c2.count()==1 and c2.is_checked()
    assert '常時発動' not in page.locator('#aBf').inner_text()
    def geo_res():
        return page.evaluate("()=>bAct(AS.s[0]).filter(r=>r[3]===390).map(r=>r.slice(0,2))")
    def c2_buffs():
        return page.evaluate("()=>AS.s.map(x=>bAct(x).filter(r=>r[3]>=394&&r[3]<=397).map(r=>r.slice(0,2)))")
    def team(*names):
        page.evaluate("n=>{AS.s.slice(1).forEach((x,i)=>{x.c=n[i]||null})}",list(names))
    assert geo_res()==[['rd岩',36]] and c2_buffs()[0]==[['dAll',50]]
    assert '2種類未満' in page.locator('#aBf').inner_text()
    check.uncheck()
    assert page.evaluate("()=>!Object.keys(AS.s[0].b).some(k=>k.includes('ヨワル・スクラッチ'))")
    assert geo_res()==[] and c2_buffs()[0]==[]
    check.check()
    c2.uncheck()
    assert page.evaluate("()=>!Object.keys(AS.s[0].b).some(k=>k.includes('燎原リミックス'))")
    assert geo_res()==[]
    c2.check()
    team('胡桃','行秋','甘雨')
    assert c2_buffs()==[[['dAll',50]],[['atkP',45]],[['hpP',45]],[['cd',60]]]
    assert geo_res()==[['rd炎',36],['rd水',36],['rd氷',36],['rd岩',36]]
    team('胡桃','行秋')
    assert geo_res()==[['rd炎',36],['rd水',36],['rd岩',36]]
    team('胡桃')
    assert geo_res()==[['rd岩',36]] and c2_buffs()[:2]==[[['dAll',50]],[]]
    c2.uncheck()
    assert geo_res()==[] and c2_buffs()[:2]==[[],[]]
    team('胡桃','行秋','甘雨')
    assert geo_res()==[['rd炎',36],['rd水',36],['rd氷',36]] and c2_buffs()==[[],[],[],[]]
    c2.check()
    check.uncheck()
    assert geo_res()==[] and c2_buffs()==[[],[],[],[]]
    # ミステリウムの影：ニコがオンフィールドなら元素爆発の欄、ほかなら追撃欄（2026-12-20 ユーザー指定）
    shadow=page.evaluate("""()=>{
      const names=()=>Object.fromEntries((hits()||[]).map(p=>[p.g,p.r.map(r=>r[0])]));
      const set=(...n)=>{AS.s.forEach((x,i)=>{x.c=n[i]||null;x.b={}});aDmg();return names()};
      const a=set('ニコ','フィッシュル'),b=set('フィッシュル','ニコ');
      const has=(L,t)=>(L||[]).some(n=>n.includes(t));
      return [has(a[2],'ミステリウムの影・ダメージ'),has(a[2],'合性'),has(a[3],'合性')&&!has(a[3],'ニコ・ミステリウムの影'),has(b[3],'ニコ・ミステリウムの影'),has(b[3],'合性'),has(b[2],'ミステリウム')];
    }""")
    assert shadow==[True,False,True,True,True,False],shadow
    # ニコ突破1（276）：ニコ本人はチェックだけで+300、ほかはオンフィールドのみ（2026-12-20 ユーザー指定）
    nico=page.evaluate("""()=>{
      const run=(order,on)=>{AS.s.forEach((x,i)=>{x.c=order[i]||null;x.b={};x.cl=13});
        const n=AS.s.find(x=>x.c==='ニコ');if(on){const r=bRows(n).find(r=>r[7].id===276);n.b[bId(r)]=bDefault(r)}
        return AS.s.filter(x=>x.c).map(x=>bAct(x).filter(r=>r[3]===276).reduce((s,r)=>s+r[1],0))};
      return [run(['フィッシュル','ニコ','ベネット'],false),run(['フィッシュル','ニコ','ベネット'],true),run(['ニコ','フィッシュル','ベネット'],true)];
    }""")
    assert nico==[[0,0,0],[300,300,0],[300,0,0]],nico
    # キャラ選択で他の枠のキャラを押すと枠を入れ替える（2026-12-20 ユーザー指定）
    page.evaluate("""()=>{AS.s.forEach((x,i)=>{x.c=['ニコ','ドゥリン','アルレッキーノ','マーヴィカ'][i];x.b={};x.we={}});
      AS.s[2].b.k=['auto',0,{recipient:1}];AS.s[3].b.k=['auto',0,{recipient:2}];AS.s[3].we['甘美なメロディーの治療対象']=1;AS.s[0].cl=5;AS.i=1;aRender()}""")
    page.click('.apick[data-p="c"]')
    nb=page.locator('#aPkG .apki[data-n="ニコ"]')
    assert not nb.is_disabled() and '1人目と入れ替え' in nb.inner_text()
    nb.click()
    sw=page.evaluate("()=>[AS.s.map(x=>x.c),AS.s[1].cl,AS.s[2].b.k[2].recipient,AS.s[3].b.k[2].recipient,AS.s[3].we['甘美なメロディーの治療対象'],AS.i]")
    assert sw==[['ドゥリン','ニコ','アルレッキーノ','マーヴィカ'],5,2,1,2,1],sw
    # ドゥリン6凸：漆黒の否では290と292を連動、純白の正は個別（2026-12-20 ユーザー指定）
    page.evaluate("()=>{AS.s.forEach((x,i)=>{x.c=['ドゥリン','ニコ',null,null][i];x.b={};x.direct={}});AS.i=0;aRender()}")
    def c6():
        return page.evaluate("()=>{const x=AS.s[0];return [290,292].map(i=>!!x.b[bId(bRows(x).find(r=>r[7].id===i))])}")
    def box(i):
        return page.locator('#aBf [data-bc="'+page.evaluate("i=>bId(bRows(AS.s[0]).find(r=>r[7].id===i))",i)+'"]')
    box(290).check()
    assert c6()==[True,False],c6()
    page.click('[data-direct="durinMode"][data-value="dark"]')
    assert c6()==[True,True],c6()
    box(292).uncheck()
    assert c6()==[False,False],c6()
    box(292).check()
    assert c6()==[True,True],c6()
    page.click('[data-direct="durinMode"][data-value="white"]')
    box(290).uncheck()
    assert c6()==[False,True],c6()
    # ドゥリン固有天賦1：蒸発（283）・溶解（284）は1つのチェック（2026-12-20 ユーザー指定）
    page.click('[data-direct="durinMode"][data-value="dark"]')
    assert box(284).count()==0 and '蒸発・溶解反応によるダメージ+70%' in page.locator('#aBf').inner_text()
    def a1():
        return page.evaluate("()=>{const x=AS.s[0];return [283,284].map(i=>!!x.b[bId(bRows(x).find(r=>r[7].id===i))])}")
    box(283).check()
    assert a1()==[True,True],a1()
    assert page.evaluate("()=>{const k=bAct(AS.s[0]).map(r=>r[0]);return k.includes('rxVap')&&k.includes('rxMelt')}")
    box(283).uncheck()
    assert a1()==[False,False],a1()
    # 千烈の日輪：焚光オフで夜魂の加護もオフ、夜魂の加護オンで焚光もオン（2026-12-20 ユーザー指定）
    page.evaluate("()=>{const x=AS.s[0];x.c='マーヴィカ';x.w='千烈の日輪';x.wr=1;x.we={};x.b={};aRender()}")
    gated=[293,297,298,299,301]
    burst=lambda v:page.click('[data-direct="mavBurst"][data-value="'+v+'"]')
    assert not any(box(i).count() for i in gated)
    burst('on')
    assert box(293).is_checked()
    for i in gated[1:]:box(i).check()
    both=page.evaluate("()=>hits().flatMap(p=>p.r.map(r=>r[3]))")
    box(301).uncheck()
    ring=page.evaluate("()=>hits().flatMap(p=>p.r.map(r=>r[3]))")
    assert sum(b>a for b,a in zip(both,ring))==11
    burst('off')
    assert not any(box(i).count() for i in gated)
    assert not page.evaluate("ids=>bAct(AS.s[0]).some(r=>ids.includes(r[3]))",gated)
    burst('on')
    assert box(298).is_checked() and not box(301).is_checked()
    sun=lambda k:page.locator('#wePanel input[data-we="'+k+'"]')
    we=lambda:page.evaluate("()=>[AS.s[0].we['焚光']||0,AS.s[0].we['夜魂の加護']||0]")
    sun('夜魂の加護').check()
    assert we()==[1,1],we()
    assert sun('焚光').is_checked()
    sun('焚光').uncheck()
    assert we()==[0,0] and not sun('夜魂の加護').is_checked(),we()
    sun('焚光').check()
    assert we()==[1,0],we()
    # アルレッキーノ：特殊強化と6凸（303）の命の契約を一致（2026-12-20 ユーザー指定）
    page.evaluate("()=>{const x=AS.s[0];x.c='アルレッキーノ';x.w=null;x.we={};x.b={};x.inf={on:true,bond:120};aRender()}")
    c6=page.locator('#aBf [data-bc="'+page.evaluate("()=>bId(bRows(AS.s[0]).find(r=>r[7].id===303))")+'"]')
    c6.check()
    arle=lambda:page.evaluate("()=>{const x=AS.s[0],r=bRows(x).find(r=>r[7].id===303);return [x.inf.bond,x.b[bId(r)][2].n]}")
    assert arle()==[120,120],arle()
    page.click('#enhance .abondb[data-d="1"]')
    assert arle()==[121,121],arle()
    sl=page.locator('#aBf input[data-bn*="この先"]')
    sl.fill('150')
    assert arle()==[150,150],arle()
    assert page.locator('#enhance input[data-inf="bond"]').input_value()=='150'
    # 武器説明の「（精錬2：…）」は選択中の精錬の数値だけ表示（2026-12-20 ユーザー指定：始まりの大魔術）
    page.evaluate("()=>{const x=AS.s[0];x.c='リネ';x.w='始まりの大魔術';x.wr=3;x.we={};x.b={};aRender()}")
    txt=page.locator('#wePanel .weTxt').inner_text()
    assert '攻撃力がそれぞれ+24/48/72%' in txt and '移動速度がそれぞれ+8/11/14%' in txt and '精錬2' not in txt,txt
    # 精錬で変わる数値は色付き（.rv）（2026-12-20 ユーザー指定）
    assert page.locator('#wePanel .weTxt .rv').all_inner_texts()==['24','24/48/72%','8/11/14%'],page.locator('#wePanel .weTxt .rv').all_inner_texts()
    # リネの元素スキル（306）の層数は0から選べる（2026-12-20 ユーザー指定）
    page.evaluate("()=>{const x=AS.s[0];x.c='リネ';x.w=null;x.we={};x.b={};const r=bRows(x).find(r=>r[7].id===306);x.b[bId(r)]=bDefault(r);aRender()}")
    sl=page.locator('#aBf input[data-bn*="ビウィルダー"]')
    assert sl.get_attribute('min')=='0'
    sl.fill('0')
    assert page.evaluate("()=>bAct(AS.s[0]).filter(r=>r[3]===306).reduce((s,r)=>s+r[1],0)")==0
    sl.fill('2')
    assert page.evaluate("()=>bAct(AS.s[0]).filter(r=>r[3]===306).reduce((s,r)=>s+r[1],0)")>0
    # リネ2凸（308）の層数も0から（2026-12-20 ユーザー指定）
    page.evaluate("()=>{const x=AS.s[0];const r=bRows(x).find(r=>r[7].id===308);x.b[bId(r)]=bDefault(r);aRender()}")
    sl=page.locator('#aBf input[data-bn*="巧言令色"]')
    assert sl.get_attribute('min')=='0'
    sl.fill('0')
    assert page.evaluate("()=>bAct(AS.s[0]).filter(r=>r[3]===308).reduce((s,r)=>s+r[1],0)")==0
    sl.fill('3')
    assert page.evaluate("()=>bAct(AS.s[0]).filter(r=>r[3]===308).reduce((s,r)=>s+r[1],0)")==60
    assert not errors,errors
    # クレーのドッカン勲章は0枚で追加倍率なし。
    page.evaluate("()=>{const x=AS.s[0];x.c='クレー';x.b={};AS.s[1].c='スクロース';aRender()}")
    box(330).check()
    medals=page.locator('#aBf [data-bn]')
    assert medals.get_attribute('min')=='0'
    for n,bonus in enumerate([0,15,30,50,0]):
        medals.fill(str(n%4))
        assert page.evaluate("()=>aCalc(AS.s[0]).byId(330)")==bonus
    # ディシア6凸は会心率を維持し、爆発2種の会心ダメージだけを変更。
    page.evaluate("()=>{const x=AS.s[0];x.c='ディシア';x.b={};AS.s[1].c=null;aRender()}")
    box(315).check()
    box(316).check()
    layers=page.locator('#aBf input[data-bn*="黄金を裂く焔爪"]')
    assert [layers.get_attribute(k) for k in ('min','max')]==['0','4']
    for n in range(5):
        layers.fill(str(n))
        rate,cd,rows=page.evaluate("""()=>{const R=aCalc(AS.s[0]);return [R.sum('crbu'),R.sum('cdbu'),hits().flatMap(p=>p.r.map(r=>[p.g,r[2],r[3]]))]}""")
        assert (rate,cd)==(10,n*15),(rate,cd)
        if n==0: initial=rows
        assert sum(g==2 for g,_,_ in rows)==2
        for (g,v,c),(_,base,crit) in zip(rows,initial):
            assert v==base and abs(c-crit-(v*n*.15 if g==2 else 0))<1e-6
    # 胡桃の自己強化欄に現在の攻撃力アップを表示（2026-12-20 ユーザー指定）
    page.evaluate("()=>{const x=AS.s[0];x.c='胡桃';x.w=null;x.we={};x.b={};x.inf={};aRender()}")
    page.locator('#enhance input[data-inf="on"]').check()
    hu=page.evaluate("()=>Math.round(bAct(AS.s[0]).filter(r=>r[3]===323).reduce((a,r)=>a+r[1],0))")
    assert hu>0 and page.locator('#huAtk').inner_text()=='現在の攻撃力アップ +'+format(hu,','),(hu,page.locator('#huAtk').inner_text())
    # 胡桃のHPは自己強化・護摩・血のかまど・爆発で共有
    page.evaluate("()=>{const x=AS.s[0];x.w='護摩の杖';x.direct={};x.wr=1;aRender()}")
    homa=page.locator('#wePanel [data-we="HP50%未満"]')
    def hu_state(low):
        assert homa.is_checked()==low
        assert page.locator('#enhance [data-direct="huHP"][aria-pressed=true]').get_attribute('data-value')==('low' if low else 'high')
        buff,atk,rows=page.evaluate("""()=>{const R=aCalc(AS.s[0]);return [R.byId(325),R.atk.base+R.atk.add,hits().find(p=>p.g===2).r]}""")
        assert buff==(33 if low else 0) and len(rows)==1 and ('低HP' in rows[0][0])==low,(buff,rows)
        return atk,rows[0][3]
    high=hu_state(False)
    page.click('#enhance [data-direct="huHP"][data-value="low"]')
    low=hu_state(True)
    assert low[0]>high[0] and low[1]>high[1]
    homa.uncheck()
    assert hu_state(False)==high
    homa.check()
    assert hu_state(True)==low
    page.locator('#enhance input[data-inf="on"]').uncheck()
    low_off=hu_state(True)
    page.click('#enhance [data-direct="huHP"][data-value="high"]')
    high_off=hu_state(False)
    # HP区分ごとに冥蝶の舞による攻撃力の比と爆発ダメージの比が一致する。
    for on,off in [(high,high_off),(low,low_off)]:
        assert on[0]>off[0] and abs(on[1]/off[1]-on[0]/off[0])<1e-8,(on,off)
    # 低HPの会心ダメージは攻撃力・天賦倍率・炎バフの比だけ変わる。
    page.evaluate("""()=>{const x=AS.s[0];x.inf.on=true;x.tl[2]=10;x.rx='amp1';x.p[2].m='HP%';x.p[3].m='炎元素ダメージ';aRender()}""")
    atk1,c1=hu_state(False)
    bonus=page.evaluate("()=>aCalc(AS.s[0]).sum('d炎')+aCalc(AS.s[0]).sum('tbu')")
    homa.check()
    atk2,c2=hu_state(True)
    assert abs(c2/c1-(atk2/atk1)*(617/494)*(133+bonus)/(100+bonus))<1e-6,(c1,c2,bonus)
    assert page.evaluate("()=>optPlan({g:2,index:0},'crit').hit.refs")==['atk']
    # 簡易ダメージを下へスクロールした状態でバフのチェックを変えても位置が戻らない（2026-12-20 ユーザー指定）
    page.evaluate("""()=>{const x=AS.s[0];x.c='胡桃';x.b={};AS.i=0;aRender()}""");page.wait_for_timeout(200)
    pg0=page.locator('.dkDm .dkPg').first
    pg0.evaluate('p=>p.scrollTop=40');page.wait_for_timeout(100)
    top=pg0.evaluate('p=>p.scrollTop');assert top>0,top
    page.locator('#aBf input[type=checkbox]').first.click();page.wait_for_timeout(200)
    assert page.locator('.dkDm .dkPg').first.evaluate('p=>p.scrollTop')==top
    # コロンビーナ1〜6凸の月反応ダメージ向上は凸バフ先頭に6つ。大きい凸オン→以下もオン、小さい凸オフ→以上もオフ（2026-12-20 ユーザー指定）
    page.evaluate("""()=>{const x=AS.s[0];x.c='コロンビーナ';x.cn=6;x.b={};AS.i=0;aRender()}""");page.wait_for_timeout(200)
    # 旧保存で1種類が選択済みでも、引力の干渉を全種類表示。月開花は1凸も5ヒット。
    page.evaluate("""()=>{AS.s[0].direct={gravity:'月感電'};aDmg()}""")
    gravity=lambda:page.evaluate("""()=>hits().flatMap(p=>p.r.filter(r=>r[0].includes('引力の干渉')).map(r=>[p.g,r[5],r[4],r[1],r[2],r[3]]))""")
    skill=gravity()
    assert [r[:4] for r in skill]==[[1,'月感電','雷',1],[1,'月開花','草',5],[1,'月結晶','岩',1]],skill
    assert all(0<r[4]<r[5] for r in skill)
    assert page.locator('.dkPg').nth(1).locator('.dkR').filter(has_text='引力の干渉').count()==3
    page.locator('#aDm input[data-direct="c1"]').check()
    assert gravity()==skill+[[3,*r[1:]] for r in skill],gravity()
    page.locator('#aDm input[data-direct="c1"]').uncheck()
    assert gravity()==skill
    heads=page.locator('#aBf .abfg h4').all_inner_texts();ci=[i for i,h in enumerate(heads) if h.startswith('命ノ星座')]
    assert heads[ci[0]].startswith('命ノ星座 月反応ダメージ向上'),heads
    assert page.locator('#aBf .abfg').nth(ci[0]+(1 if heads[0].startswith('勲功') else 0)).locator('.abf').count()==6 or page.locator('#aBf .abfg').filter(has_text='月反応ダメージ向上').first.locator('.abf').count()==6
    cst=lambda:page.evaluate("()=>{const x=AS.s[0];return [627,632,633,635,636,638].map(i=>x.b[bId(bRows(x).find(r=>r[7].id===i))]?1:0).join('')}")
    cbox=lambda i:page.locator('#aBf [data-bc="'+page.evaluate("i=>bId(bRows(AS.s[0]).find(r=>r[7].id===i))",i)+'"]')
    cbox(635).check();page.wait_for_timeout(150);assert cst()=='111100',cst()
    cbox(638).check();page.wait_for_timeout(150);assert cst()=='111111',cst()
    # 適用先・数値は1つにまとめる（2026-12-21 ユーザー指定）
    cg=page.locator('#aBf .abfg').filter(has_text='月反応ダメージ向上').first
    assert cg.locator('.bopts').count()==1 and cg.locator('.bvals').inner_text().count('+20%')==3,cg.locator('.bvals').inner_text()
    cg.locator('[data-bto]').nth(1).click();page.wait_for_timeout(150)
    assert page.evaluate("()=>{const x=AS.s[0];return [...new Set([627,632,633,635,636,638].map(i=>x.b[bId(bRows(x).find(r=>r[7].id===i))][2].recipient))]}")==[1]
    cbox(632).uncheck();page.wait_for_timeout(150);assert cst()=='100000',cst()
    # コロンビーナ6凸の会心ダメージは反応を選ぶまで水にも配らない（2026-12-21 ユーザー指定）
    cbox(637).check();page.wait_for_timeout(150)
    c6=lambda:sorted(page.evaluate("()=>bAct(AS.s[0]).filter(a=>a[3]===637).map(a=>a[0])"))
    assert c6()==[],c6()
    page.locator('#aBf [data-br][data-el="草"]').click();page.wait_for_timeout(150)
    assert c6()==['cd'],c6()
    data=page.evaluate("""()=>{
      const saved=structuredClone(AS.s);
      try{
        const [g,x,y,z]=AS.s;
        AS.s=[x,g,y,z];
        for(const [slot,c] of [[x,'行秋'],[y,'ナヒーダ'],[z,'フィッシュル']])Object.assign(slot,{c,w:null,b:{},inf:{},direct:{},rx:''});
        const row=bRows(g).find(r=>r[7].id===637),o=g.b[bId(row)][2];
        const buffs=()=>AS.s.map(s=>aCalc(s).byId(637,'cd'));
        function crit(choice){
          o.choice=choice;aDmg();
          return hits().slice(0,2).map(p=>Math.round(100*(p.r[0][3]/p.r[0][2]-1)));
        }
        const bloom=buffs(),base=crit([]),on=crit(['草','雷']);
        return [bloom,buffs(),on.map((v,i)=>v-base[i])];
      }finally{AS.s=saved;aRender()}
    }""")
    assert data==[[80,80,80,0],[80,80,80,80],[80,80]],data
    # ムアラニ：ウェーブチャージ3層でビッグウェーブ分を自動加算。敵の数1〜3体で特殊乗算100%・86%・72%（2026-12-21 ユーザー指定）
    page.evaluate("""()=>{const x=AS.s[0];x.c='ムアラニ';x.cn=0;x.b={};x.tl=[10,10,10];AS.i=0;for(const g of AS.s.slice(1)){g.c=null;g.b={}}aRender()}""");page.wait_for_timeout(200)
    assert page.evaluate("()=>bRows(AS.s[0]).some(r=>r[7].id===640)")==False
    mbox=lambda i:page.locator('#aBf [data-bc="'+page.evaluate("i=>bId(bRows(AS.s[0]).find(r=>r[7].id===i))",i)+'"]')
    mval=lambda i:sum(a[1] for a in page.evaluate("i=>bAct(AS.s[0]).filter(a=>a[3]===i)",i))
    mhp=page.evaluate("()=>{const R=aCalc(AS.s[0]);return R.hp.base+R.hp.add}")
    mbox(639).check();page.wait_for_timeout(150)
    wsl=page.locator('#aBf input[data-bn^="元素スキル|サメサメウェーブブレイカー|1"]')
    wsl.fill('2');page.wait_for_timeout(150);assert abs(mval(639)-mhp*0.0781*2)<1,(mval(639),mhp)
    wsl.fill('3');page.wait_for_timeout(150);assert abs(mval(639)-mhp*(0.0781*3+0.3906))<1,(mval(639),mhp)
    mbox(641).check();page.wait_for_timeout(150)
    esl=page.locator('#aBf input[data-bn^="元素スキル|サメサメウェーブブレイカー|3"]')
    assert esl.get_attribute('min')=='1' and esl.get_attribute('max')=='3'
    for n,v in [('1',0),('2',-14),('3',-28)]:
        esl.fill(n);page.wait_for_timeout(150);assert mval(641)==v,(n,mval(641))
    # 加算は天賦のHP倍率への加算として扱い、敵の数の特殊乗算も掛かる（2026-12-21 ユーザー指定）
    mdm=lambda:page.evaluate("()=>hits().filter(p=>p.g===1).flatMap(p=>p.r)[0][2]")
    esl.fill('3');page.wait_for_timeout(150);d3=mdm();esl.fill('1');page.wait_for_timeout(150);d1=mdm()
    assert abs(d3/d1-0.72)<1e-6,(d1,d3)
    assert any('HP78.11%' in t for t in page.locator('#aDm .admr').all_inner_texts())
    # シグウィン：突破1（647）・1凸（648）の加算はオンフィールドでは表示・計算しない。突破1オフで1凸もオフ（2026-12-21 ユーザー指定）
    page.evaluate("""()=>{const [x,y]=AS.s;x.c='シグウィン';x.cn=6;x.b={};y.c='フリーナ';y.b={};for(const g of AS.s.slice(2)){g.c=null;g.b={}}AS.i=0;aRender()}""");page.wait_for_timeout(200)
    assert 'HP上限30,000' not in page.locator('#aBf').inner_text()
    page.evaluate("""()=>{const x=AS.s[0];for(const r of bRows(x))if([647,648].includes(r[7].id))x.b[bId(r)]=bDefault(r);aRender()}""");page.wait_for_timeout(150)
    assert page.evaluate("()=>AS.s.flatMap(y=>y.c?bAct(y):[]).filter(a=>[647,648].includes(a[3])).length")==0
    page.evaluate("""()=>{const [x,y]=AS.s;AS.s[0]=y;AS.s[1]=x;x.b={};AS.i=1;aRender()}""");page.wait_for_timeout(200)
    assert page.locator('#aBf').inner_text().count('HP上限30,000')==2
    sbox=lambda i:page.locator('#aBf [data-bc="'+page.evaluate("i=>bId(bRows(AS.s[1]).find(r=>r[7].id===i))",i)+'"]')
    sst=lambda:page.evaluate("()=>{const x=AS.s[1];return [647,648].map(i=>x.b[bId(bRows(x).find(r=>r[7].id===i))]?1:0)}")
    sbox(647).check();sbox(648).check();page.wait_for_timeout(150);assert sst()==[1,1]
    sbox(647).uncheck();page.wait_for_timeout(150);assert sst()==[0,0],sst()
    page.evaluate("()=>{const [y,x]=AS.s;AS.s[0]=x;AS.s[1]=y;x.b={};for(const g of AS.s.slice(1)){g.c=null;g.b={};g.inf={}}AS.i=0;aRender()}")
    # ChatGPT点検の指摘（2026-12-21）
    def setc(c,cn=0,ids=(),js=''):
        return page.evaluate("""([c,cn,ids,js])=>{const x=AS.s[0];x.c=c;x.cn=cn;x.b={};x.tl=[10,10,10];x.cl=13;for(const g of AS.s.slice(1)){g.c=null;g.b={}}AS.i=0;
          for(const v of ids){const [i,n]=String(v).split(':'),r=bRows(x).find(r=>r[7].id===+i);const d=bDefault(r);if(n)d[2].n=+n;x.b[bId(r)]=d}eval(js);aRender();
          return Object.fromEntries(hits().flatMap(p=>p.r.map(r=>[p.g+'|'+r[0],[r[5],r[2]]])))}""",[c,cn,[str(i) for i in ids],js])
    acts=lambda:page.evaluate("()=>bAct(AS.s[0]).map(a=>a[3])")
    # 同一参照の加算は表示と計算で一度だけ。上限・複合参照・独立追撃は維持
    def rates():
        return page.locator('#aDm .admn small').all_text_contents()
    for c,i,label in [('キィニチ',116,'攻撃力1557.4%'),('雷電将軍',220,'攻撃力728%'),
                      ('アルベド',417,'防御力480%'),('ムアラニ',642,'HP120.2%'),
                      ('兹白',381,'防御力313.7%'),('リンネア',376,'防御力1470%'),
                      ('コロンビーナ',634,'HP20.97%')]:
        setc(c,6,[i])
        assert any(label in t for t in rates()),(c,rates())
    for c,i in [('クロリンデ',195),('セトス',249),('ヴァレサ',190)]:
        base=setc(c,6);before=rates()
        assert setc(c,6,[i])!=base and before==rates(),c
    for c,i in [('スカーク',490),('旅人・雷',598),('旅人・風',601),('旅人・草',609)]:
        base=setc(c,6);after=setc(c,6,[i])
        assert base!=after and all(base[k]==v for k,v in after.items() if k.startswith('3|')),c
    # 戦意200の倍率は2凸の基礎攻撃力や外部攻撃力バフに依存しない
    for ids,pct in [(['293:200'],1625.2),(['293:200',297,299],1745.2),(['293:100',297,299],1405.2)]:
        setc('マーヴィカ',3,ids,"x.tl[2]=13;x.direct={mavBurst:'on'}")
        assert str(pct)+'%' in ' '.join(page.locator('.adm').all_text_contents()),pct
    # ニコの連動と完凸時の控え・同元素重複
    setc('ニコ',6,[],"AS.s[1].c='モナ';AS.s[2].c='刻晴';AS.s[3].c='ベネット'")
    def nico_toggle(i):
        return page.evaluate('''i=>{const x=AS.s[0],key=i=>bId(bRows(x).find(r=>r[7].id===i));
          Array.from(document.querySelectorAll('#aBf [data-bc]')).find(t=>t.dataset.bc===key(i)).click();
          return [275,276,278,279,280,281].filter(i=>x.b[key(i)])}''',i)
    assert page.locator('#aBf [data-bc^="命ノ星座 第2重|"]').count()==1
    assert nico_toggle(278)==[275,278,279]
    assert 278 in acts() and 279 in acts()
    assert nico_toggle(278)==[275]
    assert 278 not in acts() and 279 not in acts()
    assert nico_toggle(278)==[275,278,279]
    assert nico_toggle(275)==[]
    assert nico_toggle(276)==[275,276]
    assert 275 in acts() and 276 in acts()
    assert nico_toggle(275)==[]
    assert nico_toggle(281)==[275,276,278,279,281]
    assert page.evaluate('''()=>AS.s.every(x=>{const a=bAct(x);
      return [275,276,278,281].every(i=>a.some(r=>r[3]===i))&&a.filter(r=>r[3]===279).length===3})''')
    assert nico_toggle(275)==[]
    setc('ニコ',0,[276])
    assert 275 in acts() and 276 in acts()
    setc('ニコ',6,[279])
    assert all(i in acts() for i in [275,278,279])
    setc('モナ',4,[684,689],"AS.s[1].c='ベネット'")
    for n in (1,4):
        assert page.locator(f'#aBf [data-bc^="命ノ星座 第{n}重|"]').count()==1
    assert all(i in acts() for i in [682,683,684,685,686,688,689]),acts()
    assert page.evaluate("()=>{const a=bAct(AS.s[1]);return a.some(r=>r[3]===688)&&!a.some(r=>r[3]===689)&&a.some(r=>r[3]===684&&r[1]===24)}")
    page.locator('#aBf [data-bc^="命ノ星座 第1重|"]').uncheck()
    assert 688 in acts() and not set(acts()).intersection(range(682,687))
    page.locator('#aBf [data-bc^="命ノ星座 第4重|"]').uncheck()
    assert 688 not in acts() and 689 not in acts()
    for ids in ([],['585:1000']):
        setc('旅人・水',0,ids,"x.b['固有天賦（突破4）|澄明の浄水|2']=['auto',0,{n:2000}]")
        clear=page.locator('#aBf [data-bc*="澄明の浄水"]')
        assert clear.count()==1 and clear.is_checked()
        assert page.locator('#aBf [data-bn*="澄明の浄水"]').count()==1
        assert page.evaluate("()=>aCalc(AS.s[0]).byId(585)")==900
        clear.uncheck()
        assert 585 not in acts() and 586 not in acts()
    # モナの星異は旧2件目のみ、両方オンでも1回分
    for ids in ([],[1100]):
        setc('モナ',0,ids,"x.b['元素爆発|星命定軌|2']=bDefault(bRows(x).find(r=>r[7].id===1100))")
        omen=page.locator('#aBf [data-bc^="元素爆発|星命定軌|"]')
        assert omen.count()==1 and omen.is_checked() and acts().count(1100)==1 and 1101 not in acts()
        omen.uncheck()
        assert 1100 not in acts()
    # 心海の突破4は保存済みの単独チェックを無視して爆発に連動
    for lv,ids,active in [(7,[676],False),(8,[676],True),(13,[677],False),(13,[676,677],True)]:
        setc('珊瑚宮心海',0,ids,f'x.cl={lv}')
        assert acts().count(677)==(2 if active else 0),acts()
        assert ('真珠の御唄' in page.locator('#aBf').inner_text())==(lv>=8)
    assert page.locator(".adm .critWarn").count()>0 and page.locator(".dkPg .critWarn").count()>0
    assert page.evaluate("()=>!critWarning([0,5,99]) && critWarning([-1,1]).includes('※') && ADP[0].r[0][3]>0")
    # 雷電将軍：願力は一太刀に1つ目、一心の攻撃に2つ目の係数
    r0,r1=setc('雷電将軍'),setc('雷電将軍',0,['220:60'])
    atk=page.evaluate("()=>{const R=aCalc(AS.s[0]);return R.atk.base+R.atk.add}")
    k1=r1['2|1段ダメージ'][1]/r0['2|1段ダメージ'][1];kt=r1['2|夢想の一太刀基礎ダメージ'][1]/r0['2|夢想の一太刀基礎ダメージ'][1]
    m1,mt=79.8,721.0 # Lv10の一心1段・一太刀の倍率
    assert abs(k1-(m1+78.6)/m1)<1e-3 and abs(kt-(mt+420)/mt)<1e-3,(k1,kt)
    # 八重神子・ヴァレサ・ファルカ：表に強化済みの行があるので倍率アップの欄は出さない
    for c,i in [('八重神子',210),('ヴァレサ',185),('ファルカ',8),('ファルカ',9)]:
        setc(c);assert page.evaluate("i=>!bRows(AS.s[0]).some(r=>r[7].id===i)",i),(c,i)
    # セノ：裁定は冥祭だけ
    a0,a1=setc('セノ',6),setc('セノ',6,[202])
    assert a1['1|冥祭ダメージ'][1]>a0['1|冥祭ダメージ'][1]*1.2 and a1['1|スキルダメージ']==a0['1|スキルダメージ'] and a1['3|6凸 渡荒の雷']==a0['3|6凸 渡荒の雷']
    # ヴァレサ：着地加算は最大の1つだけ（通常行：1凸180%、猛烈パッション行：180%）
    v0,v1,v2=setc('ヴァレサ',1),setc('ヴァレサ',1,[186]),setc('ヴァレサ',1,[186,187,189])
    low='0|低空/高空落下攻撃ダメージ（低空）';ps=[k for k in v0 if k.startswith('0|猛烈パッション状態・低空')][0]
    assert v1[ps]==v0[ps] and abs((v2[low][1]-v0[low][1])/(v1[low][1]-v0[low][1])-3.6)<1e-6
    assert abs((v2[ps][1]-v0[ps][1])/(v1[low][1]-v0[low][1])-3.6)<1e-6
    # キィニチ：狩人の心得は2層まで、6凸跳弾にも突破4・2凸
    k0,k1=setc('キィニチ',6),setc('キィニチ',6,['116:2',119])
    assert page.evaluate("()=>{const r=bRows(AS.s[0]).find(r=>r[7].id===116);return document.querySelector(`#aBf [data-bn=\"${CSS.escape(bId(r))}\"]`)?.max}")=='2'
    assert k1['3|6凸 廻狩貫鱗砲・跳弾'][1]>k0['3|6凸 廻狩貫鱗砲・跳弾'][1]*2
    # ファルカ：疾風怒涛の1〜5段は通常攻撃、重撃と蒼牙は重撃。突破1の特殊乗算は疾風怒涛中だけ
    f0,f1=setc('ファルカ'),setc('ファルカ',0,[12])
    assert f1['1|疾風怒涛・1段ダメージ'][0]=='na' and f1['1|疾風怒涛・重撃ダメージ'][0]=='ca' and f1['1|蒼牙ダメージ'][0]=='ca'
    assert f1['0|1段ダメージ']==f0['0|1段ダメージ'] and abs(f1['1|疾風怒涛・1段ダメージ'][1]/f0['1|疾風怒涛・1段ダメージ'][1]-1.4)<1e-6
    # 平蔵：正論は変格4層のときだけ。正論をオンで変格4層、変格を下げると正論オフ
    setc('鹿野院平蔵',6,[83,86]);assert not {83,86}&set(acts())
    hb=lambda i:page.locator('#aBf [data-bc="'+page.evaluate("i=>bId(bRows(AS.s[0]).find(r=>r[7].id===i))",i)+'"]')
    setc('鹿野院平蔵',6);hb(83).check();page.wait_for_timeout(150);assert {82,83}<=set(acts()) and page.evaluate("()=>{const x=AS.s[0];return x.b[bId(bRows(x).find(r=>r[7].id===82))][2].n}")==4
    sl=page.locator('#aBf input[data-bn="'+page.evaluate("()=>bId(bRows(AS.s[0]).find(r=>r[7].id===82))")+'"]')
    sl.fill('3');sl.dispatch_event('change');page.wait_for_timeout(150);assert 83 not in acts() and not hb(83).is_checked()
    # 雲菫：突破4は飛雲旗陣と連動
    setc('雲菫',0,[451]);assert 451 not in acts()
    setc('雲菫');hb(451).check();page.wait_for_timeout(150);assert {450,451}<=set(acts())
    hb(450).uncheck();page.wait_for_timeout(150);assert not {450,451}&set(acts())
    # シロネン：突破1はブレードハントだけ、元素変化した音源2つ以上なら無効
    x0,x1=setc('シロネン'),setc('シロネン',0,[392])
    assert x1['0|1段ダメージ']==x0['0|1段ダメージ'] and x1['0|ブレードハントダメージ(防御力)・1段'][1]>x0['0|ブレードハントダメージ(防御力)・1段'][1]
    x2=setc('シロネン',0,[392],"AS.s[1].c='ベネット';AS.s[2].c='行秋'");assert x2['0|ブレードハントダメージ(防御力)・1段']==x0['0|ブレードハントダメージ(防御力)・1段'],x2
    # 固有天賦の追撃は突破前は出さない（魔導秘儀・異邦の共鳴は突破不要）
    lo,hi=setc('フィッシュル',0,[],'x.cl=0'),setc('フィッシュル',0,[],'x.cl=13')
    assert not any('固有' in k for k in lo) and {'3|固有 聖裁の雷','3|固有 断罪の雷影'}<=set(hi)
    assert '3|固有 魔導秘儀・落雷' not in setc('レザー',0,[],'x.cl=0')
    assert '3|固有 魔導秘儀・落雷' in setc('レザー',0,[],"x.cl=0;AS.s[1].c='モナ'")
    page.evaluate("()=>{const x=AS.s[0];x.cl=13;x.b={};for(const g of AS.s.slice(1)){g.c=null;g.b={};g.inf={}}aRender()}")
    # ヌヴィレット：突破1（658）と2凸（660）の層数は共有（2026-12-21 ユーザー指定）
    setc('ヌヴィレット',2)
    nb=lambda i:page.locator('#aBf [data-bc="'+page.evaluate("i=>bId(bRows(AS.s[0]).find(r=>r[7].id===i))",i)+'"]')
    ns=lambda i:page.locator('#aBf input[data-bn="'+page.evaluate("i=>bId(bRows(AS.s[0]).find(r=>r[7].id===i))",i)+'"]')
    nn=lambda:page.evaluate("()=>{const x=AS.s[0];return [658,660].map(i=>x.b[bId(bRows(x).find(r=>r[7].id===i))]?.[2].n)}")
    nb(658).check();page.wait_for_timeout(150);ns(658).fill('3');page.wait_for_timeout(100)
    nb(660).check();page.wait_for_timeout(150);assert nn()==[3,3],nn()
    ns(660).fill('2');page.wait_for_timeout(100);assert nn()==[2,2] and ns(658).input_value()=='2',nn()
    ns(658).fill('1');page.wait_for_timeout(100);assert nn()==[1,1] and ns(660).input_value()=='1',nn()
    # ニィロウ：金盃の豊穣の効果は水と草だけの編成のときだけ。2凸・6凸は1つのチェック（2026-12-21 ユーザー指定）
    page.evaluate("""()=>{const [x,y,z,w]=AS.s;x.c='ニィロウ';x.cn=6;x.b={};y.c='ナヒーダ';y.b={};z.c=null;w.c=null;AS.i=0;aRender()}""");page.wait_for_timeout(200)
    nb=lambda i:page.locator('#aBf [data-bc="'+page.evaluate("i=>bId(bRows(AS.s[0]).find(r=>r[7].id===i))",i)+'"]')
    assert nb(665).count()==0 and nb(668).count()==0
    for i in (661,664,667):nb(i).check();page.wait_for_timeout(120)
    assert sorted(acts())==[661,664,665,667,668],acts()
    page.evaluate("()=>{AS.s[2].c='ベネット';AS.s[2].b={};aRender()}");page.wait_for_timeout(150)
    assert sorted(acts())==[667,668] and '星天の花雨' not in page.locator('#aBf').inner_text()
    nb(667).uncheck();page.wait_for_timeout(120);assert acts()==[]
    page.evaluate("()=>{const x=AS.s[0];x.b={};for(const g of AS.s.slice(1)){g.c=null;g.b={}}aRender()}")
    # 夜蘭6凸・打破の矢＝打破の矢×特殊乗算1.56（2026-12-21 ユーザー指定）
    y=setc('夜蘭',6)
    assert y['3|6凸・打破の矢'][0]=='ca' and abs(y['3|6凸・打破の矢'][1]/y['0|打破の矢ダメージ(HP上限)'][1]-1.56)<1e-9,y
    # 流浪楽章：選択中のテーマ曲を本文で強調（2026-12-21 ユーザー指定）
    page.evaluate("()=>{const x=AS.s[0];x.c='モナ';x.w='流浪楽章';x.wr=1;x.we={'テーマ曲':3};x.b={};for(const g of AS.s.slice(1)){g.c=null;g.b={}}AS.i=0;aRender()}");page.wait_for_timeout(200)
    assert page.evaluate("()=>[...document.querySelectorAll('.weTxt .weName')].map(e=>e.textContent+(e.classList.contains('on')?'*':'')).join()")=='叙唱,詠唱,間奏曲*'
    page.evaluate("()=>{const x=AS.s[0];x.w=null;x.we={};aRender()}")
    # 天賦Lvスライダーの下に攻撃倍率の表。初期は閉じ、Lvに合わせて更新、再描画でも開閉を保持（2026-12-20 ユーザー指定）
    page.evaluate("""()=>{const x=AS.s[0];x.c='胡桃';x.b={};x.tl=[10,10,10];AS.i=0;aRender()}""");page.wait_for_timeout(200)
    at=page.locator('.atlT')
    assert at.count()==3 and all(d.get_attribute('open') is None for d in at.all())
    at.nth(1).locator('summary').click();page.wait_for_timeout(100)
    assert '血梅香ダメージ' in at.nth(1).inner_text() and '115.0%' in at.nth(1).inner_text(),at.nth(1).inner_text()
    page.locator('.atlv[data-g="1"]').fill('1');page.wait_for_timeout(150)
    assert 'Lv.1の攻撃倍率' in at.nth(1).inner_text() and '64.0%' in at.nth(1).inner_text()
    page.evaluate("()=>aRender()");page.wait_for_timeout(150)
    assert page.locator('.atlT').nth(1).get_attribute('open') is not None and page.evaluate('document.documentElement.scrollWidth')==375
    page.locator('.atlT').nth(1).locator('summary').click();page.evaluate("()=>{AS.s[0].tl=[10,10,10];aRender()}")
    # ヴォジャニーツァ：悠久の歌は爆発のHP倍率に加算、突破4は1つ、6凸は1つのチェック、4凸は0〜3層（2026-12-20 ユーザー指定）
    page.evaluate("""()=>{const x=AS.s[0];x.c='ヴォジャニーツァ';x.cn=6;x.b={};AS.i=0;aRender()}""");page.wait_for_timeout(200)
    vbox=lambda i:page.locator('#aBf [data-bc="'+page.evaluate("i=>bId(bRows(AS.s[0]).find(r=>r[7].id===i))",i)+'"]')
    vb=lambda:page.evaluate("()=>hits().filter(p=>p.g===2).flatMap(p=>p.r)[0][2]")
    hp=page.evaluate("()=>aCalc(AS.s[0]).hp.base+aCalc(AS.s[0]).hp.add");b0=vb()
    vbox(613).check();page.wait_for_timeout(200)
    t=page.evaluate("()=>[...document.querySelectorAll('#aDm .admr')].map(e=>e.innerText).find(s=>s.includes('HP168.6%'))")
    assert t and 'HP168.6%' in t and abs(vb()/b0-168.6/82.2)<1e-6,(t,b0,vb())
    assert page.evaluate("()=>bRows(AS.s[0]).filter(r=>r[7].id>=615&&r[7].id<=617).length")==1
    assert page.locator('#aBf').inner_text().count('十二弦の涙唄')==1
    vbox(623).check();page.wait_for_timeout(200)
    assert page.locator('#aBf [data-bc]').evaluate_all("e=>e.filter(x=>x.dataset.bc.startsWith('命ノ星座 第6重')).length")==1
    assert page.evaluate("()=>bAct(AS.s[0]).filter(a=>a[3]===622||a[3]===623).map(a=>a[0]).sort()")==['d水','d氷','星拡散ダメージ向上']
    vbox(623).uncheck();page.wait_for_timeout(200)
    assert page.evaluate("()=>bAct(AS.s[0]).filter(a=>a[3]===622||a[3]===623).length")==0
    vbox(621).check();page.wait_for_timeout(200)
    sl=page.locator('#aBf input[data-bn^="命ノ星座 第4重"]');assert sl.get_attribute('min')=='0' and sl.get_attribute('max')=='3'
    for n,v in [(0,0),(3,60)]:
        sl.fill(str(n));page.wait_for_timeout(150)
        assert sum(a[1] for a in page.evaluate("()=>bAct(AS.s[0]).filter(a=>a[3]===621)"))==v
    # ベネット：爆発の攻撃力（バフ欄）と6凸（自己強化欄）は別。6凸・1凸オン→爆発オン、爆発オフ→6凸・1凸オフ（2026-12-20 ユーザー指定）
    page.evaluate("""()=>{AS.s[0].c='ディルック';AS.s[0].b={};const y=AS.s[1];y.c='ベネット';y.cn=6;y.b={};y.inf={};AS.i=1;aRender()}""");page.wait_for_timeout(200)
    bst=lambda:page.evaluate("()=>{const x=AS.s[1],on=i=>!!x.b[bId(bRows(x).find(r=>r[7].id===i))];return [!!x.inf.on,on(359),on(1090),bAct(AS.s[0]).filter(a=>[359,1090,360].includes(a[3])).map(a=>a[3]).sort((a,b)=>a-b)]}")
    bbox=lambda i:page.locator('#aBf [data-bc="'+page.evaluate("i=>bId(bRows(AS.s[1]).find(r=>r[7].id===i))",i)+'"]')
    assert '攻撃力' not in page.locator('#enhance').inner_text() and bst()==[False,False,False,[]],bst()
    page.locator('#enhance input[data-inf="on"]').check();page.wait_for_timeout(200)
    assert bst()==[True,True,False,[359,360]],bst()
    bbox(1090).check();page.wait_for_timeout(200)
    assert bst()==[True,True,True,[359,360,1090]],bst()
    bbox(359).uncheck();page.wait_for_timeout(200)
    assert bst()==[False,False,False,[]] and not page.locator('#enhance input[data-inf="on"]').is_checked(),bst()
    bbox(1090).check();page.wait_for_timeout(200)
    assert bst()==[False,True,True,[359,1090]],bst()
    page.evaluate("()=>{AS.i=0;for(const g of AS.s.slice(1)){g.c=null;g.b={};g.inf={}}aRender()}")
    # 辛炎の元素爆発の初撃は物理、継続ダメージは炎。物理バフは初撃だけに乗る（2026-12-20 ユーザー指定）
    page.evaluate("""()=>{const x=AS.s[0];x.c='辛炎';x.cn=6;x.b={};aRender()}""");page.wait_for_timeout(200)
    xb=lambda:page.evaluate("()=>hits().filter(p=>p.g===2).flatMap(p=>p.r).map(r=>[r[0],r[4],r[2]])")
    b0=xb();assert [(n,e) for n,e,_ in b0]==[('スキルダメージ','物理'),('継続炎元素ダメージ','炎')],b0
    page.evaluate("""()=>{const x=AS.s[0];for(const r of bRows(x))if(r[7].id===355)x.b[bId(r)]=bDefault(r);aRender()}""");page.wait_for_timeout(200)
    b1=xb();assert b1[0][2]>b0[0][2] and abs(b1[1][2]-b0[1][2])<1e-6,(b0,b1)
    # 煙緋の重撃は基礎倍率の1行だけで、丹火の印は封蝋の印のバフで加える（二重加算しない。2026-12-20 ユーザー指定）
    page.evaluate("""()=>{const x=AS.s[0];x.c='煙緋';x.b={};aRender()}""");page.wait_for_timeout(200)
    ca=lambda:page.evaluate("()=>hits().filter(p=>p.g===0).flatMap(p=>p.r).filter(r=>r[0].startsWith('重撃')).map(r=>[r[0],r[2]])")
    base=ca();assert [n for n,_ in base]==['重撃ダメージ'],base
    page.evaluate("""()=>{const x=AS.s[0],r=bRows(x).find(r=>r[7].id===351);x.b[bId(r)]=['auto',0,{n:4}];aRender()}""");page.wait_for_timeout(200)
    four=ca();assert len(four)==1 and abs(four[0][1]/base[0][1]-273/160)<0.01,(base,four)
    # シュヴルーズ6凸の炎・雷元素ダメージは1つのチェックに統合（2026-12-20 ユーザー指定）
    page.evaluate("""()=>{const x=AS.s[0];x.c='シュヴルーズ';x.cn=6;x.b={};aRender()}""");page.wait_for_timeout(200)
    assert page.evaluate("()=>bRows(AS.s[0]).some(r=>r[7].id===348)")==False
    page.locator('#aBf [data-bc="'+page.evaluate("()=>bId(bRows(AS.s[0]).find(r=>r[7].id===347))")+'"]').check();page.wait_for_timeout(200)
    assert page.evaluate("()=>bAct(AS.s[0]).filter(a=>a[3]===347).map(a=>a[0]+a[1]).sort()")==['d炎20','d雷20']
    # 旅人・炎の「グーシィ・トース」戦限定の命ノ星座効果と6凸の流火はダメージ計算に出さない（2026-12-20 ユーザー指定）
    page.evaluate("""()=>{const x=AS.s[0];x.c='旅人・炎';x.cn=6;x.b={};aRender()}""");page.wait_for_timeout(200)
    assert page.evaluate("()=>bRows(AS.s[0]).map(r=>r[7]?.id).filter(i=>[576,579,580,582,583].includes(i)).length")==0
    assert page.evaluate("()=>bRows(AS.s[0]).some(r=>r[7].id===577)")
    assert '流火・源焔' not in page.locator('#aBf').inner_text()+page.content()
    # 上部の別枠は切替のみ。表示中の枠からキャラ選択・変更。
    page.evaluate("()=>{AS.i=0;AS.s[0].c='胡桃';AS.s[1].c=null;aRender()}")
    picker=page.locator('#aPk')
    page.locator('#at1').tap()
    assert picker.is_hidden() and page.evaluate('AS.i===1')
    page.locator('#at1').tap()
    assert picker.is_visible()
    page.locator('#aPkG .apki[data-n="ディシア"]').tap()
    assert picker.is_hidden() and page.evaluate("AS.s[1].c==='ディシア'&&AS.s[0].c==='胡桃'")
    page.locator('#at0 .aic').tap()
    assert picker.is_hidden() and page.evaluate('AS.i===0')
    page.locator('#at0 .aic').tap()
    assert picker.is_visible()
    page.locator('#aPkX').tap()
    assert picker.is_hidden() and page.evaluate("document.activeElement.id==='at0'")
    # 天賦リンクの中の強調を押してもページ先頭へ飛ばない。リンク自体は移動できる（2026-12-20 ユーザー報告）
    assert page.locator('.vtabs .vtab:visible').all_inner_texts()==['ダメージ計算','聖遺物登録','キャラ武器検索']
    page.click('#vt-search')
    page.click('#vt-wpn')
    page.click('#vt-art')
    assert page.locator('#searchTabs').is_hidden()
    page.click('#vt-search')
    assert page.locator('#s-wpn').is_visible()
    page.click('#vt-main')
    page.fill('#q','ディシア');page.locator('#sug li').filter(has_text='ディシア').first.click();page.wait_for_timeout(300)
    el=page.locator('#tal .bf .tlink, #tal .tlink .bf').first
    el.scroll_into_view_if_needed();y0=page.evaluate('scrollY');el.click();page.wait_for_timeout(300)
    assert page.evaluate('scrollY')>y0-200 and page.locator('#pop').is_visible(),(y0,page.evaluate('scrollY'))
    page.keyboard.press('Escape')
    # 天賦倍率表を裏返した状態は、キャラを切り替えると表に戻る（2026-12-21 ユーザー指定）
    page.evaluate("document.querySelector('#tal .flb').click()");page.wait_for_timeout(500)
    assert page.locator('#tal .flb[aria-pressed="true"]').count()==1
    page.fill('#q','胡桃');page.locator('#sug li').filter(has_text='胡桃').first.click();page.wait_for_timeout(300)
    assert page.locator('#tal .flb').count()>0 and page.locator('#tal .flb[aria-pressed="true"]').count()==0
    # 別タブへ移って戻ると元のスクロール位置のまま。初めて開くタブは先頭（2026-12-20 ユーザー指定）
    page.wait_for_timeout(1200);page.evaluate('scrollTo({top:600,behavior:"instant"})');page.wait_for_timeout(300);y0=page.evaluate('scrollY');assert y0==600,y0
    # Playwright の click は固定タブを見える位置へスクロールしてしまうので、JS でクリックする
    page.evaluate("document.getElementById('vt-wpn').click()");page.wait_for_timeout(100);assert page.evaluate('scrollY')==0
    page.evaluate("document.getElementById('vt-main').click()");page.wait_for_timeout(100);assert abs(page.evaluate('scrollY')-y0)<2,(y0,page.evaluate('scrollY'))
    # 風キャラの元素変化（2026-12-28 ユーザー指定）：風ではなく炎水雷氷の4行で、対応元素の耐性・バフを使う
    bk=page.evaluate("JSON.stringify(AS.s)")
    for c,k,w,n in [('ウェンティ',2,'付加元素',1),('楓原万葉',2,'付加元素',1),('スクロース',2,'付加元素',1),('旅人・風',2,'付加元素',1),('リネット',2,'リボンバレット',1),('鹿野院平蔵',2,'廻風真眼',1),('イファ',2,'鎮静マーク',1),('早柚',1,'追加元素',2),('プルーネ',1,'カンカン',1),('ヤフォダ',1,'ニャンコボール',1),('ヤフォダ',2,'家庭用肉球',1)]:
        page.evaluate("c=>{AS.s.forEach(g=>g.c=null);Object.assign(AS.s[0],{c,cl:13,tl:[10,10,10],b:{},we:{},w:null});AS.i=0;aRender()}",c);page.wait_for_function("()=>aCalc(AS.s[0])!=='load'")
        page.evaluate('aDmg0()')
        r=page.evaluate("([k,w])=>ADP.find(p=>p.g===k).r.filter(r=>r[0].includes(w)).map(r=>[r[4],r[0].slice(-1)])",[k,w])
        assert r==[[e,e] for e in '炎水雷氷']*n,(c,r)
    page.evaluate("s=>{AS.s=JSON.parse(s);AS.i=0;aRender()}",bk)
    # シトラリ1凸（501）は味方・変換系を含む最終的な元素熟知の200%（2026-12-22 ユーザー指定）
    page.evaluate("""()=>{const set=(i,c,w)=>{const x=AS.s[i];x.c=c;x.cl=13;x.tl=[10,10,10];x.b={};x.we={};x.w=w||null;x.wl=13;x.wr=1};
      set(0,'フィッシュル');set(1,'シトラリ','聖顕の鍵');set(2,'スクロース');AS.s[3].c=null;AS.s[3].b={};AS.i=0;aRender()}""")
    page.wait_for_function("()=>AS.s.slice(0,3).every(x=>aCalc(x)!=='load')")
    c1=page.evaluate("""()=>{const on=(g,id,f)=>{const r=bRows(g).find(r=>r[7].id===id);const d=bDefault(r);if(f)f(d);g.b[bId(r)]=d};
      on(AS.s[1],501);on(AS.s[2],90,d=>d[2].choice=['氷']);AS.s[1].we={'壮大な詩篇':3,'3層到達後の全員強化':true};aRender();
      return [bAct(AS.s[0]).find(a=>a[3]===501&&a[0]==='fna')[1],aCalc(AS.s[1]).sum('em')]}""")
    assert abs(c1[0]-c1[1]*2)<1e-6 and c1[1]>300,c1
    # ダメージ計算(自動)の項目タブ（2026-12-22 ユーザー指定）：1つの欄だけを表示し、選択は再読み込み後も保持
    page.evaluate("document.getElementById('allsec').remove();document.getElementById('vt-auto').click()");page.wait_for_timeout(300)
    names=page.locator('#aSubs button').all_inner_texts()
    assert names==['キャラ','装備','敵','追加バフ','ダメージ'],names
    want={'stat':['aSt','aBf','resoPanel'],'wpn':['wePanel','aePanel'],'enemy':['aEn'],'add':[],'dmg':['aDm']}
    page.click('#aSubs [data-sec=stat]')
    touch=page.context.new_cdp_session(page)
    def swipe(dx,dy=0,y=310):
        for i in range(7):
            touch.send('Input.dispatchTouchEvent',{'type':'touchStart' if not i else 'touchMove','touchPoints':[{'x':188+dx*i/6,'y':y+dy*i/6}]})
        touch.send('Input.dispatchTouchEvent',{'type':'touchEnd','touchPoints':[]})
        page.wait_for_timeout(200)
    sec=lambda:page.locator('#aPan').get_attribute('data-sec')
    page.evaluate("window.scrollTo(0,0)")
    swipe(110)
    assert sec()=='stat'
    for key in list(want)[1:]:
        swipe(-110)
        assert sec()==key,(sec(),key)
    swipe(-110)
    assert sec()=='dmg'
    swipe(110)
    assert sec()=='add'
    swipe(-25)
    assert sec()=='add'
    swipe(-110)
    assert sec()=='dmg'
    for k,ids in want.items():
        page.evaluate(f"document.querySelector('#aSubs [data-sec={k}]').click()");page.wait_for_timeout(150)
        vis=page.evaluate("[...document.querySelectorAll('#aPan .asec')].filter(e=>e.offsetParent).map(e=>e.dataset.sec)")
        assert vis and set(vis)=={k},(k,vis)
        assert page.locator('.scoreDock').is_visible()==(k!='dmg'),k
        for i in ids:assert page.evaluate(f"(()=>{{const e=document.getElementById('{i}');return !!e&&e.closest('.asec').dataset.sec}})()")==k,(k,i)
    assert page.evaluate("document.querySelector('#aSubs [data-sec=dmg]').getAttribute('aria-pressed')")=='true'
    page.reload(wait_until='networkidle');page.evaluate("document.getElementById('allsec')?.remove();document.getElementById('vt-auto').click()");page.wait_for_timeout(300)
    assert page.evaluate("document.getElementById('aPan').dataset.sec")=='dmg'
    # 料理・薬剤（2026-12-22 ユーザー指定）：3種類を各1つまで、チーム全員に掛かる。手入力は枠ごと
    page.evaluate("""()=>{const x=AS.s[0];x.c='フィッシュル';x.cl=13;x.b={};x.man={};AS.food={};AS.oil='';AS.s[1].c='ベネット';AS.s[1].man={};AS.i=0;aRender()}""")
    page.wait_for_function("()=>aCalc(AS.s[0])!=='load'&&aCalc(AS.s[1])!=='load'")
    q="[0,1].flatMap(i=>{const R=aCalc(AS.s[i]);return [R.sum('atkF'),R.sum('cr'),R.sum('d雷'),R.sum('rxAgg'),R.sum('rd雷')]})"
    f0=page.evaluate(q)
    page.evaluate("document.querySelector('#aSubs [data-sec=add]').click()");page.wait_for_timeout(150)
    page.locator('.afcb[data-fdg=atk]').click();page.locator('#fPkG [data-fdv="仙跳牆"]').click()
    page.locator('.afcb[data-fdg=atk]').click();page.locator('#fPkG [data-fdv="モンドの過去"]').click()
    page.locator('.afcb[data-fdg=oil]').click();page.locator('#fPkG [data-fdv="雷"]').click()
    assert page.locator('#fPk').is_hidden() and page.locator('.afcb').count()==3
    # 防御・耐性を下げる欄はプラスの数値で入力（説明を表示し、プラスでダメージが増える）
    assert 'プラスの数値' in page.locator('#manSign').inner_text() and page.evaluate('document.documentElement.scrollWidth')==375
    page.locator('#manSign').scroll_into_view_if_needed();page.screenshot(path='/tmp/claude-0/s/064940210307/scratchpad/man.png')
    dm=lambda:page.evaluate("+document.querySelector('.dkDm').innerText.replace(/,/g,'').match(/\\d{3,}/)[0]")
    d0=dm()
    for k in ('ign','defdn','res'):
        page.fill(f'[data-man={k}]','20');page.wait_for_timeout(100);assert dm()>d0,(k,d0,dm());page.fill(f'[data-man={k}]','')
    page.wait_for_timeout(100)
    page.fill('[data-man=agg]','15');page.fill('[data-man=res]','10');page.wait_for_timeout(200)
    f1=page.evaluate(q)
    d=[round(b-a,6) for a,b in zip(f0,f1)]
    assert d==[0,20,25,15,10, 0,20,25,0,10],(f0,f1,d)
    # オフフィールドの枠を表示中でもダメージタブには1人目のダメージ（2026-12-22 ユーザー指定）
    page.evaluate("AS.s[0].rx='';AS.i=1;aRender();document.querySelector('#aSubs [data-sec=dmg]').click()");page.wait_for_timeout(300)
    t=page.locator('#aDm').inner_text()
    assert 'オンフィールド：フィッシュルのダメージ' in t and page.locator('#aDm .admr').count()>3,t[:200]
    page.evaluate("document.querySelector('#aSubs [data-sec=stat]').click()");page.wait_for_timeout(200)
    assert 'オンフィールド：フィッシュル' in page.locator('#talTop').inner_text() and page.locator('#talTop [data-direct=polar]').count()==14
    assert page.locator('#aDm [data-rx],#aDm [data-direct=polar]').count()==0
    rx=page.locator('#talTop [data-rx]').first
    if rx.count():
        rx.click();page.wait_for_timeout(200);assert page.evaluate("AS.s[1].rx||''")=='' 
    # 普通敵の基準耐性スライダー（2026-12-22 ユーザー指定）：−200〜400%、既定10%
    page.evaluate("document.querySelector('#aSubs [data-sec=enemy]').click()");page.wait_for_timeout(150)
    page.locator('[data-en=normal]').click();sl=page.locator('.aenr')
    assert sl.get_attribute('min')=='-200' and sl.get_attribute('max')=='400' and sl.input_value()=='10'
    g=lambda:page.evaluate("enR(AS.e)['雷']")
    sl.fill('-50');page.wait_for_timeout(150);assert g()==-50 and page.locator('#aEnRO').inner_text()=='-50%'
    page.locator('.aenrb[data-d="5"]').click();assert g()==-45
    page.locator('[data-en=ichi]').click();assert page.locator('.aenr').count()==0 and page.evaluate("enR(AS.e)['雷']")==10
    page.reload(wait_until='networkidle');page.wait_for_function("()=>typeof AS!=='undefined'")
    assert page.evaluate("AS.e.r")==-45
    page.evaluate("AS.e.k='normal';AS.e.r=10;asv()")
    page.evaluate("document.getElementById('allsec')?.remove();AS.i=1;AS.s[1].c='胡桃';aRender()")
    page.click('#aSubs [data-sec=stat]')
    page.emulate_media(reduced_motion='reduce')
    for key,name in zip('nsb',['通常攻撃','元素スキル','元素爆発']):
        btn=page.locator(f'.atlJump[data-talent="{key}"]')
        btn.click()
        assert '胡桃の「'+name+'」' in page.locator('.siteCfm').inner_text()
        page.click('[data-cfm=no]')
        assert btn.is_visible()
        btn.click()
        page.click('[data-cfm=ok]')
        page.wait_for_selector('#ta-'+key+':focus')
        assert page.input_value('#q')=='胡桃'
        assert abs(page.locator('#ta-'+key).bounding_box()['y']-page.locator('#pageTabs').bounding_box()['height']-10)<5
        page.click('#vt-auto')
    assert not errors,errors
    print(result)
