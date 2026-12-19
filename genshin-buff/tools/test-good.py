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
    page.on("pageerror",lambda e:errors.append(str(e)))
    page.set_default_timeout(4000)
    import json
    page.goto('http://127.0.0.1:'+str(server.server_port),wait_until='networkidle')
    page.click('#vt-art')
    page.click('#gaGood summary')
    items=[dict(setKey='EmblemOfSeveredFate',slotKey=k,rarity=5,level=0,location='HuTao',lock=True,
                mainStatKey=m,substats=[dict(key=s,value=v) for s,v in [('critRate_',3.9),('critDMG_',7.8),('eleMas',23),('',0)]])
           for k,m in zip(['flower','plume','sands','goblet','circlet'],['hp','atk','enerRech_','pyro_dmg_','heal_'])]
    def payload(v):
        return json.dumps(dict(format='GOOD',version=v,source='test',artifacts=items+[items[0],{}]))
    page.set_input_files('#gaGoodFile',dict(name='GOOD.json',mimeType='application/json',buffer=payload(3).encode()))
    print(page.inner_text('#gaGoodStatus'),errors)
    assert '追加 5件' in page.inner_text('#gaGoodStatus')
    assert not page.evaluate('localStorage.gart')
    page.click('#gaGoodSave')
    page.reload(wait_until='networkidle')
    page.click('#vt-art')
    pieces=page.evaluate('JSON.parse(localStorage.gart).p')
    assert len(pieces)==5 and pieces[0]['owner']=='胡桃' and pieces[0]['set']=='絶縁の旗印'
    assert pieces[0]['s'][0]==['会心率',3.89]
    page.click('[data-gaio=text]')
    page.fill('#gaTx',payload(1))
    page.click('[data-gaio=in]')
    assert '重複 6件' in page.inner_text('#gaGoodStatus')
    assert page.evaluate('document.documentElement.scrollWidth')==375
    assert not errors,errors
    browser.close()
