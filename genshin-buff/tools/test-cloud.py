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
    sdk={
      'app':"export const initializeApp=o=>o",
      'auth':"""export const getAuth=()=>({}),GoogleAuthProvider=class{};
      let cb; export function onAuthStateChanged(a,c){cb=c;c(null)}
      export async function signInWithPopup(a){await cb({uid:'test',email:'test@example.org'})}
      export async function signOut(){await cb(null)}""",
      'firestore-lite':"""export const getFirestore=()=>({}),doc=(db,c,id)=>c+'/'+id,serverTimestamp=()=>1;
      export async function getDoc(path){if(path!=='saves/test')throw Error('path');
      return {exists:()=>!!window.cloud,data:()=>window.cloud}}
      export async function runTransaction(db,f){return f({get:getDoc,set:(p,v)=>window.cloud=v})}"""
    }
    page.route('https://www.gstatic.com/firebasejs/**',lambda r:r.fulfill(
        content_type='text/javascript',headers={'Access-Control-Allow-Origin':'*'},
        body=sdk[r.request.url.split('firebase-')[-1][:-3]]))
    page.set_default_timeout(6000)
    page.goto('http://127.0.0.1:'+str(server.server_port),wait_until='networkidle')
    def login():
        page.click('#sync summary')
        page.get_by_text('Googleでログイン').click()
    login()
    page.get_by_text('自動保存を開始').click()
    page.wait_for_function('!!window.cloud')
    page.click('#vt-auto')
    page.wait_for_function("JSON.parse(cloud.payload)[5]==='auto'")
    assert page.evaluate('document.documentElement.scrollWidth')==375
    page.evaluate("""()=>{const a=JSON.parse(cloud.payload);a[5]='wpn';a.length=6;cloud.payload=JSON.stringify(a)}""")
    # 手動・育成のタブは非表示（2026-12-18）。聖遺物保存タブで変更を起こす。クラウド側は gart 追加前の6項目形式で復元を確認
    page.click('#vt-art')
    page.get_by_text('クラウドから復元').wait_for()
    assert page.evaluate("JSON.parse(cloud.payload)[5]")== 'wpn'
    page.get_by_text('クラウドから復元').click()
    assert '復元しますか' in page.inner_text('dialog.siteCfm')
    page.click('dialog.siteCfm [data-cfm="ok"]')
    page.wait_for_function("localStorage.gview==='wpn'")
    page.wait_for_function("document.body.classList.contains('vwpn')")
    assert not errors,errors
    print('OK login, save, conflict, restore (old 6-key payload), 375px')
    browser.close()
