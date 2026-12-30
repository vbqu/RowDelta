"""RowDelta integration test by vbqu."""
import csv
import os
from pathlib import Path
from playwright.sync_api import sync_playwright


def run():
    with sync_playwright() as pw:
        browser = pw.chromium.launch(executable_path=os.getenv('CHROMIUM'))
        page = browser.new_page(viewport={'width':1360,'height':845})
        page.set_default_timeout(5000)
        errors = []
        page.on('pageerror', lambda e: errors.append(str(e)))
        page.goto(Path(__file__).with_name('index.html').resolve().as_uri())
        page.context.set_offline(True)
        assert page.locator('#body tr').count() == 5
        page.screenshot(path='preview.png',full_page=True)

        def load(side, data):
            with page.expect_file_chooser() as picker:
                page.click('#'+side)
            picker.value.set_files({'name':side+'.csv','mimeType':'text/csv','buffer':data.encode()})
            page.wait_for_function("name => document.body.innerText.includes(name)",arg=side+'.csv')

        load('before','\ufeffid,city,note\r\n01,Praha,"a, b"\r\n02,Brno,"two\nlines"\r\n03,Zlín,"he said ""hi"""')
        load('after','city;id;note\nBrno;02;"two\nlines"\nPraha;01;=1+1\nOlomouc;04;new')
        assert page.locator('#body tr').count() == 3
        assert 'Unchanged 1' in page.inner_text('#tabs')
        page.fill('input[type=search]','Praha')
        with page.expect_download() as save:
            page.click('#save')
        with save.value.path().open(encoding='utf-8-sig',newline='') as exported:
            result = list(csv.DictReader(exported))
        assert len(result)==1
        assert result[0]['before']=='a, b' and result[0]['after']=="'=1+1"
        assert result[0]['key']=='01'
        load('after','id,city\n01,A\n01,B')
        page.wait_for_selector('#info.error')
        assert page.is_disabled('#save')
        page.click('#demo')
        page.set_viewport_size({'width':375,'height':812})
        assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
        assert not errors, errors
        browser.close()


if __name__ == '__main__':
    run()
    print('RowDelta tests passed.')
