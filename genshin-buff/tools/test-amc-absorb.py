"""風旅人の付加元素ダメージ: 375pxの実際の画面と計算（保存データは隔離）。"""
from pathlib import Path
import http.server
import math
import shutil
import threading
from playwright.sync_api import sync_playwright


class Site(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *args):
        pass


with http.server.ThreadingHTTPServer(('127.0.0.1', 0), Site) as server, sync_playwright() as pw:
    threading.Thread(target=server.serve_forever, daemon=True).start()
    browser = pw.chromium.launch(executable_path=shutil.which('chromium') or '/opt/pw-browsers/chromium-1243/chrome-linux64/chrome')
    page = browser.new_page(has_touch=True, viewport={'width': 375, 'height': 812})
    errors = []
    page.on('pageerror', lambda exc: errors.append(str(exc)))
    html = Path('index.html').read_text().replace('function bAct(x,', 'Object.assign(window,{AS,aCalc,aDmg,aDmg0,hits:()=>ADP});function bAct(x,')
    page.route('**/', lambda route: route.fulfill(content_type='text/html', body=html))
    page.goto('http://127.0.0.1:' + str(server.server_port), wait_until='networkidle')
    page.click('#vt-auto')
    page.click('.apick[data-p="c"]')
    page.locator('#aPkG .apki[data-n="旅人・風"]').tap()
    page.wait_for_function("()=>hits()?.find(p=>p.g===1)?.r.length===20")
    page.click('#aSubs [data-sec=dmg]')
    assert page.locator('#aDm').is_visible()
    assert page.locator('#aDm .admr').filter(has_text='付加元素・最大爆風ダメージ').count() == 4
    assert '推定値' in page.locator('#aDm').inner_text()
    assert page.evaluate('document.documentElement.scrollWidth') <= 375

    def rows(group=1):
        return page.evaluate('g=>hits().find(p=>p.g===g).r', group)

    names = ['初期切裂ダメージ', '最大切裂ダメージ', '初期爆風ダメージ', '最大爆風ダメージ']
    four = '炎水雷氷'
    def close(a, b):
        assert math.isclose(a, b, rel_tol=1e-8, abs_tol=1e-8), (a, b)

    def verify(level, rates):
        page.click('#aSubs [data-sec=stat]')
        page.locator('.atlv[data-g="1"]').fill(str(level))
        page.click('#aSubs [data-sec=dmg]')
        all_rows = rows()
        assert [(r[0], r[4], r[5]) for r in all_rows[:4]] == [(n, '風', 'sk') for n in names]
        assert [(r[0], r[4], r[5]) for r in all_rows[4:]] == [('付加元素・'+n+'・'+e, e, 'sk') for n in names for e in four]
        # 装備も追加バフもない同レベルの普通敵（耐性10%）とし、各ヒットを独立検算。
        atk = page.evaluate('()=>{const r=aCalc(AS.s[0]);return r.atk.base+r.atk.add}')
        for k, rate in enumerate(rates):
            for j in range(4):
                r = all_rows[4+4*k+j]
                assert r[1] == 1
                close(r[2], atk*rate/100*.5*.9)
        return all_rows

    verify(1, [3, 4.2, 44, 48])
    verify(13, [6.375, 8.925, 93.5, 102])
    baseline = verify(10, [5.4, 7.56, 79.2, 86.4])
    burst = rows(2)
    assert [r[4] for r in burst] == ['風', *four]
    # ダメージ詳細も86.4%の攻撃力参照として出る。最適化の単一ヒット再計算も一致。
    fx = page.locator('#aDm .admr').filter(has_text='付加元素・最大爆風ダメージ・炎')
    fx.click()
    assert '86.4%' in page.locator('#aFx').inner_text()
    page.click('#aFxX')
    probe = page.evaluate('()=>aDmg0({g:1,index:16})')
    close(probe['normal'], baseline[16][2])
    assert probe['element'] == '炎' and probe['type'] == 'sk'
    # 薬剤で炎ダメージのみ+25%。風・他元素は変わらない。
    page.click('#aSubs [data-sec=add]')
    page.click('[data-fdg="oil"]')
    page.locator('#fPkG [data-fdv="炎"]').tap()
    page.click('#aSubs [data-sec=dmg]')
    buffed = rows()
    for before, after in zip(baseline, buffed):
        close(after[2], before[2]*(1.25 if before[4]=='炎' else 1))
    # 雷のみ異なる耐性の敵で、当該元素の耐性が使用されることを確認。
    page.click('#aSubs [data-sec=enemy]')
    page.locator('[data-en="scara"]').tap()
    page.click('#aSubs [data-sec=dmg]')
    resisted = rows()
    for before, after in zip(buffed, resisted):
        close(after[2], before[2]*(1.4 if before[4]=='雷' else 1.7)/.9)
    assert not errors, errors
    browser.close()
    print('OK: 16 absorbed skill rows, exact Lv1/10/13, element-specific bonus/resistance, detail and optimizer probe')
