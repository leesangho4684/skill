"""Developer regression only. No runtime dependency for the studio."""
from pathlib import Path
from tempfile import TemporaryDirectory
import json, csv, shutil
from playwright.sync_api import sync_playwright

root=Path(__file__).resolve().parents[1]/'ui-design'
with TemporaryDirectory() as d, sync_playwright() as pw:
    path=Path(d)/'studio.html'
    shutil.copy(root/'assets/studio.html',path)
    browser=pw.chromium.launch()
    page=browser.new_page(offline=True)
    errors=[]
    page.on('pageerror',lambda x:errors.append(str(x)))
    page.on('request',lambda x: errors.append(x.url) if x.url.startswith('http') else None)
    page.goto(path.as_uri())
    assert page.evaluate('colors')==list(csv.reader((root/'references/palettes.tsv').open(encoding='utf8'),delimiter='\t'))[1:]
    for width in [1440,390,320]:
        page.set_viewport_size(dict(width=width,height=900))
        assert page.evaluate('document.documentElement.scrollWidth<=innerWidth')
        for i in range(3):
            page.evaluate('i=>{state=[i,i];draw()}',i)
            page.frame_locator('iframe').locator('#tasks button').first.wait_for()
            page.frames[-1].wait_for_load_state()
            assert page.frames[-1].evaluate('document.documentElement.scrollWidth<=innerWidth')
    page.click('#reset')
    for i in [0,2,6,1,0]:
        page.locator('#options button').nth(i).click()
        page.click('#next')
    page.locator('#options button').nth(2).click()
    assert page.evaluate('config().palette')=='P07'
    page.click('#auto')
    assert page.evaluate('config().palette')=='P19'
    page.click('#skip')
    for key,ext in [('json','json'),('save','html')]:
        with page.expect_download() as download:
            page.click('#'+key)
        download.value.save_as(Path(d)/('out.'+ext))
    page.goto((Path(d)/'out.html').as_uri())
    assert json.loads((Path(d)/'out.json').read_text())==page.evaluate('JSON.parse(document.querySelector("#design").textContent)')
    page.click('nav button:nth-child(2)')
    assert page.inner_text('#count')=='5'
    page.locator('#tasks button').first.click()
    assert page.inner_text('#count')=='4'
    page.emulate_media(reduced_motion='reduce')
    page.click('nav button')
    assert page.evaluate('getComputedStyle(document.querySelector("section")).animationName')=='none'
    assert not errors, errors
    browser.close()
    print('Offline studio, exports, breakpoints, interactions and reduced motion passed')
