"""Run from genshin-buff: python3 tools/test-substats.py"""
import csv
import json
from decimal import Decimal
from itertools import combinations_with_replacement
import shutil
from pathlib import Path
from playwright.sync_api import sync_playwright

# 全行を1回分から独立に再計算。CSVの合計と回数の両方を検証する。
tables = {}
with open('tools/artifact-substats.csv', encoding='utf-8-sig') as f:
    for row in csv.DictReader(f):
        table = tables.setdefault(row['レア度'], {}).setdefault(row['サブオプ'], {})
        value = int(Decimal(row['合計'])*100)
        assert value not in table
        table[value] = [int(n) for n in row['回数'].split('・')]
for stats in tables.values():
    for table in stats.values():
        steps = [v for v, counts in table.items() if counts == [1]]
        sums = {}
        for n in range(1, 7):
            for v in sorted({sum(t) for t in combinations_with_replacement(steps, n)}):
                sums.setdefault(v, []).append(n)
        assert table == sums

with sync_playwright() as pw:
    browser = pw.chromium.launch(executable_path=shutil.which('chromium') or '/opt/pw-browsers/chromium-1243/chrome-linux64/chrome')
    page = browser.new_page(viewport={'width':375,'height':812},has_touch=True)
    # 項目タブで隠れた欄も操作できるよう、既存の検証では全欄を表示する（項目タブ自体は test-kqm.py で確認）
    page.add_init_script("addEventListener('DOMContentLoaded',()=>{const s=document.createElement('style');s.id='allsec';s.textContent='#aPan[data-sec] .asec{display:block!important}';document.head.append(s)})")
    errors = []
    page.on('pageerror',lambda e: errors.append(str(e)))
    html = Path('index.html').read_text().replace('function sRowH(','''
    Object.assign(window,{minPos,sliderEnd,sliderValue,sliderPos,fitPart,maxLevel,rolls,cost,spent,allowed,totalCap});
    function sRowH(''')
    def local(route):
        path = route.request.url.split('?')[0]
        if path == 'http://localhost/':
            return route.fulfill(content_type='text/html',body=html)
        if path.startswith('http://localhost/') and path.endswith('.json'):
            return route.fulfill(path=Path(path.split('/')[-1]))
        route.abort()
    page.route('**/*', local)
    page.goto('http://localhost/', wait_until='networkidle')
    count=page.evaluate("""tables=>{
      let count=0;
      for(let rank=1;rank<=5;rank++)for(let l=0;l<=maxLevel(rank);l++){
        for(const [key,values] of Object.entries(tables[rank])){
          const p={rank,l,s:[[key,.01]]};
          for(let n=0;n<=rolls(rank,l);n++){
            const list=[0,...Object.keys(values).map(Number).filter(v=>values[v][0]<=n)];
            if(sliderEnd(key,p,n)!==list.length-1)throw Error(key+' max');
            for(const [pos,v] of list.entries()){
              const val=sliderValue(key,p,pos,n);
              if(val!==v/100||sliderPos(key,p,val,n)!==pos||cost([key,val],p)!==(v?values[v][0]:0))
                throw Error([key,rank,l,n,pos,val].join(' '));
            }
          }
          fitPart(p);
          const min=Number(Object.keys(values)[0])/100;
          if(p.s[0][1]!==(rolls(rank,l)?min:0))throw Error(key+' restore');
          count++;
        }
      }
      // 10.88%は4回、10.89%は3回。3回までなら10.89%だけ選べる（★5の合計上限は9回。2026-12-15）。
      const p={rank:5,l:20,s:[['会心ダメージ',15.54],['会心率',10.89],['攻撃力%',4.08],['防御力%',15.3]]};
      fitPart(p);
      if(spent(p)!==9||allowed(p,1)!==3||p.s[1][1]!==10.89||sliderPos('会心率',p,10.88,3)!==-1)
        throw Error('overlap');
      // 4つすべてが0より大きくなるまで、どの行も1回分まで（2026-12-15）。
      const q={rank:5,l:20,s:[['会心ダメージ',40.42],['攻撃力',0],['防御力',0],[null,0]]};
      fitPart(q);
      if(q.s[0][1]!==7.77||q.s[1][1]!==13.62||allowed(q,0)!==1||allowed(q,3)!==6)throw Error('one roll');
      // ★5はLv4、★4はLv8、★3はLv12から0を選べない。★2以下は対象外。
      const mp=(rank,l)=>minPos({rank,l,s:[[null,0],[null,0],[null,0],[null,0]]},0);
      if([mp(5,3),mp(5,4),mp(4,4),mp(4,8),mp(3,8),mp(3,12),mp(2,4),mp(1,4)].join()!=='0,1,0,1,0,1,0,0')throw Error('need4');
      // 合計上限はLvが4下がるごとに1回減る（全レア度共通。2026-12-15）。
      const tc=(rank,l)=>totalCap({rank,l});
      if([tc(5,20),tc(5,19),tc(5,16),tc(5,4),tc(5,0),tc(4,16),tc(4,0),tc(3,12),tc(3,0),tc(2,4),tc(2,0),tc(1,4),tc(1,0)].join()!=='9,8,8,5,4,7,3,5,2,2,1,1,0')throw Error('level cap');
      // Lvを下げると合計が上限に収まるよう補正される。
      const lp={rank:5,l:20,s:[['会心ダメージ',46.62],['会心率',3.89],['攻撃力%',5.83],['防御力%',7.29]]};fitPart(lp);lp.l=8;fitPart(lp);
      if(spent(lp)>tc(5,8))throw Error('level fit '+spent(lp));
      return count
    }""",json.loads(json.dumps(tables)))
    assert count==610,count
    saved={'s':[{'c':'胡桃','p':[{'r':5,'l':20,'s':[['会心ダメージ',7.63],['元素熟知',0],['攻撃力%',0],[None,0]]}]}]}
    page.evaluate('s=>localStorage.gauto=s',json.dumps(saved))
    page.reload(wait_until='networkidle')
    page.click('#vt-auto')
    # 部位の設定はポップアップ（2026-12-15）。花を開く
    page.click('.apt5[data-pj="0"]')
    def value(slider):
        return slider.get_attribute('aria-valuetext')
    warn=lambda: page.locator('.rollWarn').inner_text()
    a,b,c=page.locator('.asr').all()
    # Lv20なので0の行は1回最低値に補正される。
    assert [value(a),value(b),value(c)]==['7.77%','16.32','4.08%']
    a.press('ArrowRight')
    assert value(a)=='7.77%' and 'すべてのサブオプ' in warn()
    a.press('Home')
    assert value(a)=='5.44%' and '0にできません' in warn()
    page.evaluate('''()=>{const s=document.querySelector('.asel[data-r="3"]');s.value='防御力%';s.dispatchEvent(new Event('change',{bubbles:true}))}''')
    a,b,c,d=page.locator('.asr').all()
    assert value(d)=='5.1%'
    a.press('ArrowRight')
    assert value(a)=='6.22%'
    a.press('End')
    b.press('End')
    assert value(a)=='46.62%' and value(b)=='23.31'
    assert '超えます' in warn()
    assert page.evaluate("JSON.parse(localStorage.gauto).s[0].p[0].s[1][1]")==23.31
    page.reload(wait_until='networkidle')
    page.click('.apt5[data-pj="0"]')
    a,b,c,d=page.locator('.asr').all()
    assert value(a)=='46.62%' and value(b)=='23.31'
    # －／＋ボタンは1段階ずつ動き、上限を超える＋は警告して止まる（2026-12-15）。
    pos=lambda r:int(r.input_value())
    rowA=page.locator('.asub').nth(0)
    p0=pos(a)
    rowA.locator('.asb[data-d="-1"]').click()
    assert pos(a)==p0-1 and value(a)!='46.62%'
    rowA.locator('.asb[data-d="1"]').click()
    assert pos(a)==p0 and value(a)=='46.62%'
    # ★5の合計上限は9回（2026-12-15）。aは1本の上限6回、合計9回に達しているのでbの＋は警告して止まる。
    page.locator('.asub').nth(1).locator('.asb[data-d="1"]').click()
    assert value(a)=='46.62%' and value(b)=='23.31' and '超えます' in warn()
    assert rowA.locator('.asb').first.bounding_box()['width']>=28
    page.locator('.alr').press('Home')
    assert value(a)=='7.77%' and value(b)=='23.31'
    c.press('Home')
    assert value(c)=='0%'
    assert a.bounding_box()['width']>200
    assert page.evaluate('document.documentElement.scrollWidth')==375
    assert not errors,errors
    print('OK',count,'cases, 375px, restore, steps and shared cap')
    browser.close()
