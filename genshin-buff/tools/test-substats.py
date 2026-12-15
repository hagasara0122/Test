"""Run from genshin-buff: python3 tools/test-substats.py"""
import csv
import json
import shutil
from pathlib import Path
from playwright.sync_api import sync_playwright

bounds = {}
with open('tools/artifact-substats.csv', encoding='utf-8-sig') as f:
    for row in csv.DictReader(f):
        if row['回数'] == '1':
            bounds.setdefault(row['レア度'], {}).setdefault(row['サブオプ'], []).append(round(float(row['合計'])*100))

with sync_playwright() as pw:
    browser = pw.chromium.launch(executable_path=shutil.which('chromium'))
    page = browser.new_page(viewport={'width':375,'height':812},has_touch=True)
    errors = []
    page.on('pageerror',lambda e: errors.append(str(e)))
    html = Path('index.html').read_text().replace('function sRowH(','''
    Object.assign(window,{sliderEnd,sliderValue,sliderPos,fitPart,maxLevel,rolls});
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
    count=page.evaluate("""bounds=>{
      let count=0;
      for(let rank=1;rank<=5;rank++)for(let l=0;l<=maxLevel(rank);l++){
        for(const [key,values] of Object.entries(bounds[rank])){
          const p={rank,l,s:[[key,.01]]},min=Math.min(...values),max=Math.max(...values)*rolls(rank,l);
          const end=sliderEnd(key,p);
          if(end!==(max?max-min+1:0))throw Error(key+' max');
          for(const pos of new Set([0,Math.min(1,end),Math.min(2,end),end])){
            const v=sliderValue(key,p,pos);
            if(v!==(pos?(min+pos-1)/100:0)||sliderPos(key,p,v)!==pos)throw Error(key+' step');
          }
          fitPart(p);
          if(p.s[0][1]!==(max?min/100:0))throw Error(key+' restore');
          count++;
        }
      }
      return count
    }""",bounds)
    assert count==610,count
    saved={'s':[{'c':'胡桃','p':[{'r':5,'l':20,'s':[['会心率',.01],['元素熟知',0]]}]}]}
    page.evaluate('s=>localStorage.gauto=s',json.dumps(saved))
    page.reload(wait_until='networkidle')
    page.click('#vt-auto')
    a,b=page.locator('.asr').all()
    def value(slider):
        return slider.get_attribute('aria-valuetext')
    assert value(a)=='2.72%'
    a.press('ArrowLeft')
    assert value(a)=='0%'
    a.press('ArrowRight')
    a.press('ArrowRight')
    assert value(a)=='2.73%'
    b.press('ArrowRight')
    assert value(b)=='16.32'
    a.press('End')
    b.press('End')
    assert value(a)=='23.34%' and value(b)=='23.31'
    assert '超えます' in page.locator('.rollWarn').inner_text()
    assert page.evaluate("JSON.parse(localStorage.gauto).s[0].p[0].s[1][1]")==23.31
    assert not errors,errors
    print('OK',count,'cases, 375px, restore, steps and shared cap')
    browser.close()
