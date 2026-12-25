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
    page.on("pageerror",lambda e:errors.append(str(e)))
    page.set_default_timeout(4000)
    item={'flat':{'equipType':'EQUIP_BRACER','rankLevel':5,'setNameTextMapHash':'83115355',
      'reliquaryMainstat':{'mainPropId':'FIGHT_PROP_HP'},
      'reliquarySubstats':[{'appendPropId':'FIGHT_PROP_'+k,'statValue':v} for k,v in [
      ('CRITICAL',7.0),('CRITICAL_HURT',7.8),('ATTACK',14),('ELEMENT_MASTERY',23)]]},
      'reliquary':{'level':5,'appendPropIdList':[501202,501204,501224,501051,501244]}}
    page.route('https://genshin-enka.kadohiroto6.workers.dev/api/uid/**',lambda r:r.fulfill(headers={'Access-Control-Allow-Origin':'*'},
        json={'avatarInfoList':[{'avatarId':10000002,'equipList':[item]}]}))
    page.goto('http://127.0.0.1:'+str(server.server_port),wait_until='networkidle')
    page.click('#vt-art')
    page.click('#gaManual')
    def select(id,label):
        page.click('#'+id+' + .ddb')
        page.locator('.ddl:not(.gaPriL):not([hidden]) button').get_by_text(label,exact=True).click()
    # 手入力はダメ計の部位ポップアップと同じUI。サブステ数がレア度・Lvに合わないと保存できない（2026-12-19 ユーザー指定）
    assert page.is_visible('#gaPdM') and page.is_disabled('#gaPdSave')
    for r,k in enumerate(['会心率','会心ダメージ','攻撃力%']):
        page.click('#gaPd .asel[data-r="%d"] + .ddb'%r)
        page.locator('.ddl:not(.gaPriL):not([hidden]) button').get_by_text(k,exact=True).click()
    assert '現在3個' in page.inner_text('#gaPdW') and page.is_disabled('#gaPdSave')
    page.click('#gaPd .asel[data-r="3"] + .ddb')
    page.locator('.ddl:not(.gaPriL):not([hidden]) button').get_by_text('元素熟知',exact=True).click()
    assert page.inner_text('#gaPdW')=='' and not page.is_disabled('#gaPdSave')
    assert page.evaluate('document.documentElement.scrollWidth')==375
    page.click('#gaPdSave')
    assert not page.is_visible('#gaPdM')
    def saved():
        return page.evaluate("JSON.parse(localStorage.gart).p")
    assert [z[0] for z in saved()[0]['s']]==['会心率','会心ダメージ','攻撃力%','元素熟知'] and all(z[1]>0 for z in saved()[0]['s'])
    for _ in range(2):
        assert page.is_visible('#gaUid')
        page.fill('#gaUid','800000000')
        if _: page.press('#gaUid','Enter')
        else: page.click('#gaFetch')
        page.click('#gaResults button')
        if not _:
            page.click('#gaBack')
            assert len(saved())==1
            page.click('#gaResults button')
        page.click('#gaOnlyPieces' if not _ else '#gaWithPr')
    pr=page.evaluate("JSON.parse(localStorage.gart).pr")
    assert len(pr)==1 and pr[0]['c']==['神里綾華'] and pr[0]['p']==[saved()[1]['id']]+[None]*4
    page.click('#gaFetch')
    page.click('#gaResults button')
    page.click('#gaWithPr')
    assert page.evaluate("JSON.parse(localStorage.gart).pr")==pr
    page.click('[data-gat="preset"]')
    page.click('[data-gadpr]')
    page.click('dialog.siteCfm [data-cfm="ok"]')
    import json
    page.click('#gaAlt summary')
    page.fill('#gaJson',json.dumps({'avatarInfoList':[{'avatarId':i,'equipList':[item]} for i in (10000002,10000003)]}))
    page.click('#gaRead')
    page.click('#gaResults button')
    page.locator('#gaConfirmPr input').first.uncheck()
    page.click('#gaWithPr')
    pr=page.evaluate("JSON.parse(localStorage.gart).pr")
    assert len(pr)==1 and pr[0]['c']==['ジン'] and pr[0]['n']=='ジン'
    page.click('[data-gadpr]')
    page.click('dialog.siteCfm [data-cfm="ok"]')
    page.click('[data-gat="list"]')
    assert len(saved())==2 and saved()[1]['meta']['会心率']==[2,False]
    # 自動の名前は「セット・部位」でメインステ名を含めない（2026-12-19 ユーザー指定）
    assert all(q['n'].split(' ')[0].endswith('生の花') for q in saved()),[q['n'] for q in saved()]
    assert saved()[1]['s'][2]==['攻撃力',13.62]
    page.click('[data-gaf="1"]')
    assert not page.locator('[data-card]').count()
    page.click('[data-gaf="0"]')
    page.locator('[data-card]').first.click()
    assert '●' in page.inner_text('#gaDetail .gads')
    detail=page.inner_text('#gaDetail .gads')
    assert all(v in detail for v in ['7.00%','7.77%','13.62','23.31']),detail
    # 同じカードをもう一度タップすると閉じる（2026-12-19 ユーザー指定）
    page.locator('[data-card]').first.click()
    assert page.inner_text('#gaDetail').strip()=='' and page.locator('[data-card]').first.get_attribute('aria-pressed')=='false'
    page.locator('[data-card]').first.click()
    assert '●' in page.inner_text('#gaDetail .gads')
    # 詳細でセットを変更すると保存・カード表示に反映（2026-12-19 ユーザー指定）
    card=page.locator('[data-card]').first.get_attribute('data-card')
    select('gaSetEdit','剣闘士のフィナーレ')
    assert saved()[int(card)]['set']=='剣闘士のフィナーレ'
    icon=page.locator('[data-card="'+card+'"] .gacimg')
    icon.evaluate('img=>img.decode()')
    assert icon.get_attribute('src')==page.locator('#gaDetail .gadimg').get_attribute('src')
    assert '剣闘士のフィナーレ' in page.locator('[data-card="'+card+'"]').inner_text()
    assert page.evaluate('document.documentElement.scrollWidth')==375
    # 絞り込みの表示名（2026-12-19 ユーザー指定）
    assert page.inner_text('#gaFilter + .ddb')=='セット選択' and page.inner_text('#gaMainF + .ddb')=='メインステ選択'
    assert page.inner_text('#gaPriB')=='サブステの優先度'
    # 保存タブの復元後にセット情報が届いても画像を補う
    delayed=[]
    page.route('**/artifacts.json*',lambda route:delayed.append(route),times=1)
    page.reload(wait_until="domcontentloaded")
    page.wait_for_selector('[data-card] [data-art-wait]',state='attached')
    delayed[0].continue_()
    icon.evaluate('img=>img.decode()')
    assert icon.evaluate('img=>img.naturalWidth')==800
    page.reload(wait_until="networkidle")
    page.click("#vt-art")
    assert page.locator("[data-card]").count()==2
    # メインオプションで絞り込み（2026-12-19 ユーザー指定）
    select('gaMainF','HP')
    assert page.locator("[data-card]").count()==2
    page.click('[data-gaf="2"]')
    assert page.locator("[data-card]").count()==0 and page.input_value('#gaMainF')==''
    page.click('[data-gaf="-1"]')
    # 旧形式の自動名（メインステ名入り）は読み込み時に外す。手で付けた名前は維持
    page.evaluate("const g=JSON.parse(localStorage.gart);g.p[0].n=(g.p[0].set?g.p[0].set+'・':'')+'生の花・HP 2';g.p[1].n='お気に入り';localStorage.gart=JSON.stringify(g)")
    page.reload(wait_until="networkidle")
    page.click("#vt-art")
    titles=[]
    for k in range(2):
        page.locator('[data-card]').nth(k).click()
        titles.append(page.inner_text('#gaDetail .gadt'))
    assert 'お気に入り' in titles and not any('・HP' in t for t in titles),titles
    # 旧保存のハッシュ・キャラ番号を補完し、変更済みの名前を維持
    page.evaluate("""()=>{const d=JSON.parse(localStorage.gart);
        Object.assign(d.p[0],{set:'セットID 3890291955',owner:'キャラ 10000131',n:'自分の花'});
        localStorage.gart=JSON.stringify(d)}""")
    page.reload(wait_until="networkidle")
    page.click('#vt-art')
    page.click('[data-card="0"]')
    # 装備者は表示しない（2026-12-19 ユーザー指定）。キャラ番号の補完はデータ側で確認
    assert '教官' in page.inner_text('#gaDetail') and 'ニコ' not in page.inner_text('#gaDetail')
    assert page.input_value('#gaDetail .gan')=='自分の花'
    page.fill('#gaDetail .gan','自分の花2')
    page.dispatch_event('#gaDetail .gan','change')
    assert saved()[0]['owner']=='ニコ' and saved()[0]['n']=='自分の花2'
    page.evaluate("""()=>{const g=JSON.parse(localStorage.gart);
      g.p=[[20,0],[7,7],[5,20],[7,8]].map(([r,d],i)=>({...g.p[0],id:'s'+i,
        s:[['会心率',r],['会心ダメージ',d],[null,0],[null,0]],meta:{}}));
      localStorage.gart=JSON.stringify(g)}""")
    page.reload(wait_until="networkidle")
    page.click('#vt-art')
    def order():
        return page.locator('[data-card]').evaluate_all('cards=>cards.map(c=>+c.dataset.card)')
    # サブステの優先度：プルダウン内で4つまで選択、選んだ順で並べ替え。未選択は登録順（2026-12-19 ユーザー指定）
    assert order()==[3,2,1,0]
    page.click('#gaPriB')
    page.set_viewport_size({'width':375,'height':620})
    page.evaluate("""()=>{const l=document.querySelector('.gaPriL');l.scrollIntoView({block:'center'});l.scrollTop=l.scrollHeight}""")
    def menu_position():
        return page.locator('.gaPriL').evaluate('l=>[l.scrollTop,l.getBoundingClientRect().top]')
    before=menu_position()
    assert before[0]>0
    page.tap('[data-effective="会心率"]')
    page.wait_for_timeout(150)
    assert menu_position()==before,(before,menu_position())
    page.click('[data-effective="会心ダメージ"]')
    assert page.is_visible('.gaPriL') and order()==[3,1,2,0],order()
    page.click('[data-effective="会心率"]')
    page.click('[data-effective="会心率"]')
    assert order()==[2,3,1,0]
    for k in ['攻撃力%','防御力']:
        page.click('[data-effective="'+k+'"]')
    assert page.locator('[data-effective]:disabled').count()==6
    assert page.inner_text('#gaPriB').startswith('1 会心ダメ　2 会心率')
    assert page.evaluate('document.documentElement.scrollWidth')==375
    page.click('.gah')
    assert not page.is_visible('.gaPriL')
    page.click('#gaPriB')
    page.click('#gaClear')
    assert order()==[3,2,1,0] and page.inner_text('#gaPriB')=='サブステの優先度'
    page.keyboard.press('Escape')
    page.evaluate("""()=>{window.positions=[];window.addEventListener('scroll',()=>positions.push(scrollY))}""")
    page.locator('[data-card]').first.tap()
    page.wait_for_timeout(800)
    assert page.evaluate('new Set(positions).size')>2,page.evaluate('positions')
    # プリセット（2026-12-19 ユーザー指定）：タブ→新規作成→詳細から追加（残り枠が減る）→キャラ複数選択→作成→一覧に表示
    page.click('[data-gat="preset"]')
    assert page.is_visible('#gaPrNew') and not page.locator('[data-card]').count()
    page.click('#gaPrNew')
    assert page.is_disabled('#gaPrMake') and '残り 5 枠' in page.inner_text('.gaPrC')
    assert page.is_visible('#gaPriB') and page.locator('[data-card]').count()==4
    page.locator('[data-card]').first.click()
    assert '残り 5 枠' in page.inner_text('.gaPrAdd')
    page.click('.gaPrAdd')
    assert '残り 4 枠' in page.inner_text('.gaPrC') and '残り 4 枠' in page.inner_text('.gaPrAdd') and not page.is_disabled('#gaPrMake')
    page.locator('[data-card]').nth(1).click()
    assert '入れ替え' in page.inner_text('.gaPrAdd')
    page.click('#gaPrCB')
    for n in ['フィッシュル','ベネット']:
        page.locator('.gaPrCL [data-gapc="'+n+'"]').click()
    assert page.inner_text('#gaPrCB')=='装備キャラ：フィッシュル・ベネット'
    assert page.evaluate('document.documentElement.scrollWidth')==375
    page.click('.gaPrC .gach b')
    page.click('#gaPrMake')
    pr=page.evaluate("JSON.parse(localStorage.gart).pr")
    assert len(pr)==1 and pr[0]['c']==['フィッシュル','ベネット'] and sum(1 for v in pr[0]['p'] if v)==1 and pr[0]['n']=='プリセット'
    assert '作成済みプリセット1件' in page.inner_text('#gaPan').replace('\n','') and 'フィッシュル・ベネット' in page.inner_text('#gaPan')
    # 装備なしでも作成できる
    page.click('#gaPrNew')
    page.locator('[data-card]').first.click()
    page.click('.gaPrAdd')
    page.click('#gaPrMake')
    assert page.evaluate("JSON.parse(localStorage.gart).pr[1].c")==[]
    # ダメ計の「プリセットを選択」でプリセットを装備（2026-12-19 ユーザー指定）
    page.evaluate("localStorage.gauto=JSON.stringify({s:[{c:'フィッシュル',p:[{l:20,m:'HP'},{l:20,m:'攻撃力'},{l:20,m:null},{l:20,m:null},{l:20,m:null}]}]})")
    page.reload(wait_until='networkidle')
    page.click('#vt-auto')
    assert page.inner_text('.gakl')=='プリセットを選択（2）'
    page.click('.gakl')
    assert page.locator('[data-gapr]').count()==2 and 'フィッシュル' in page.locator('[data-gapr]').first.inner_text()
    pr=page.evaluate("JSON.parse(localStorage.gart)")
    r=pr['pr'][0];j=next(i for i,v in enumerate(r['p']) if v);q=next(y for y in pr['p'] if y['id']==r['p'][j])
    page.locator('[data-gapr="%s"]'%r['id']).click()
    x=page.evaluate("JSON.parse(localStorage.gauto).s[0]")
    assert x['p'][j]['m']==q['m'] and [z[0] for z in x['p'][j]['s']]==[z[0] for z in q['s']],x['p'][j]
    assert 'を装備しました' in page.inner_text('.gakb+.gamsg')
    # 保存の確認もサイト共通のダイアログ（2026-12-21 ユーザー指定）
    nk=lambda:len(page.evaluate("JSON.parse(localStorage.gart).k"))
    page.evaluate("localStorage.gauto=JSON.stringify({s:[{c:'フィッシュル',p:[{l:20,off:true},{l:20,off:true},{l:20,off:true},{l:20,off:true},{l:20,off:true}]}]})")
    page.reload(wait_until='networkidle');page.click('#vt-auto')
    k0=nk();page.click('.gaks');assert '聖遺物一式を保存しますか' in page.inner_text('dialog.siteCfm')
    page.click('dialog.siteCfm [data-cfm="no"]');page.wait_for_timeout(150);assert nk()==k0 and '保存をやめました' in page.inner_text('.gakb+.gamsg')
    page.click('.gaks');page.click('dialog.siteCfm [data-cfm="ok"]');page.wait_for_timeout(150);assert nk()==k0+1
    # 詳細非表示とキャラ未設定はそれぞれの案内を出す（2026-12-21 ユーザー指定）
    page.click('#vt-art');page.wait_for_timeout(200)
    if not page.is_visible('#gaJson'):page.click('#gaAlt summary')
    for data,want in [({'playerInfo':{'showAvatarInfoList':[{'avatarId':10000002}]*12},'uid':'800000000'},'キャラ詳細が非表示です（ラインナップ12人）'),
                      ({'playerInfo':{'nickname':'x'},'uid':'800000000'},'ラインナップにキャラが設定されていません'),
                      ({'avatarInfoList':[],'shown':3},'キャラ詳細が非表示です（ラインナップ3人）')]:
        page.fill('#gaJson',json.dumps(data));page.click('#gaRead');page.wait_for_timeout(150)
        assert want in page.inner_text('#gaErr'),page.inner_text('#gaErr')
    assert page.evaluate('document.documentElement.scrollWidth')==375
    assert not errors,errors
    print('artifact box OK')
    browser.close()
