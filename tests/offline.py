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
        for i in range(12):
            page.select_option('#preset', str(i))
            preview=page.frame_locator('iframe')
            preview.get_by_text(page.evaluate('config().project'), exact=True).wait_for(timeout=4000)
            assert page.frames[-1].evaluate('document.documentElement.scrollWidth<=innerWidth')
    assert page.evaluate('choices.map(x=>x.length)') == [20,15,30,100,51]
    assert page.evaluate('choices.every(xs=>new Set(xs.map(x=>x[0])).size===xs.length)')
    page.click('#reset')
    for step in range(5):
        page.evaluate('i=>go(i)',step)
        assert page.locator('#options button').count() == [8,6,10,8,6][step]
        assert page.evaluate('''() => {
            const found=new Set()
            while(true){
                for(const id of shortlist()){if(found.has(id))return false;found.add(id)}
                if($('more').disabled)break
                $('more').click()
            }
            return found.size===choices[page].length
        }''')
        page.click('#all')
        assert page.locator('#options button').count()==page.evaluate('choices[page].length')
    page.evaluate('go(3)')
    page.fill('#query','스파크')
    page.click('#options button')
    assert '스파크라인' in page.evaluate('config().parts')
    for step,choice in [(2,6),(0,2)]:
        page.evaluate('i=>go(i)',step)
        page.click('#all')
        page.click(f'#options button[data-id="{choice}"]')
    assert page.evaluate('config().palette')=='P07'
    page.evaluate('go(2)')
    page.click('#auto')
    assert page.evaluate('config().palette')=='P19'
    page.click('#skip')
    page.select_option('#preset','3')
    assert page.evaluate('config().parts.includes("스파크라인")')
    page.click('#undo')
    assert page.evaluate('project===0')
    assert page.evaluate('''()=>{frame.srcdoc='';const blocked=!audit(true);draw();return blocked&&audit(true)}''')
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
    assert page.evaluate('document.getAnimations().length')==0
    assert not errors, errors
    browser.close()
    print('Offline studio, exports, breakpoints, interactions and reduced motion passed')
