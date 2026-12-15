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
    errors = []
    page.on('pageerror',lambda e: errors.append(str(e)))
    html = Path('index.html').read_text().replace('function sRowH(','''
    Object.assign(window,{sliderEnd,sliderValue,sliderPos,fitPart,maxLevel,rolls,cost,spent,allowed});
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
      // 10.88%は4回、10.89%は3回。3回までなら10.89%だけ選べる。
      const p={rank:5,l:20,s:[['会心ダメージ',15.54],['会心率',10.89],['攻撃力%',4.08],['防御力%',5.1]]};
      fitPart(p);
      if(spent(p)!==7||allowed(p,1)!==3||p.s[1][1]!==10.89||sliderPos('会心率',p,10.88,3)!==-1)
        throw Error('overlap');
      // 4つすべてが0より大きくなるまで、どの行も1回分まで（2026-12-15）。
      const q={rank:5,l:20,s:[['会心ダメージ',40.42],['攻撃力',0],['防御力',0],['元素チャージ効率',0]]};
      fitPart(q);
      if(q.s[0][1]!==7.77||allowed(q,0)!==1||allowed(q,1)!==1)throw Error('one roll');
      return count
    }""",json.loads(json.dumps(tables)))
    assert count==610,count
    saved={'s':[{'c':'胡桃','p':[{'r':5,'l':20,'s':[['会心ダメージ',7.63],['元素熟知',0],['攻撃力%',0],['防御力%',0]]}]}]}
    page.evaluate('s=>localStorage.gauto=s',json.dumps(saved))
    page.reload(wait_until='networkidle')
    page.click('#vt-auto')
    a,b,c,d=page.locator('.asr').all()
    def value(slider):
        return slider.get_attribute('aria-valuetext')
    warn=lambda: page.locator('.rollWarn').inner_text()
    assert value(a)=='7.77%'
    a.press('ArrowRight')
    assert value(a)=='7.77%' and 'すべてのサブオプ' in warn()
    a.press('Home')
    assert value(a)=='0%'
    for value1 in ['5.44%', '6.22%', '6.99%', '7.77%']:
        a.press('ArrowRight')
        assert value(a)==value1
    for slider,v in [(b,'16.32'),(c,'4.08%'),(d,'5.1%')]:
        slider.press('ArrowRight')
        assert value(slider)==v
    a.press('ArrowRight')
    assert value(a)=='10.88%'
    a.press('End')
    b.press('End')
    assert value(a)=='31.08%' and value(b)=='23.31'
    assert '超えます' in warn()
    c.press('Home')
    assert value(c)=='4.08%' and 'すべてのサブオプ' in warn()
    assert page.evaluate("JSON.parse(localStorage.gauto).s[0].p[0].s[1][1]")==23.31
    page.reload(wait_until='networkidle')
    a,b,c,d=page.locator('.asr').all()
    assert value(a)=='31.08%' and value(b)=='23.31'
    page.locator('.alr').press('Home')
    assert value(a)=='7.77%' and value(b)=='23.31'
    assert a.bounding_box()['width']>200
    assert page.evaluate('document.documentElement.scrollWidth')==375
    assert not errors,errors
    print('OK',count,'cases, 375px, restore, steps and shared cap')
    browser.close()
