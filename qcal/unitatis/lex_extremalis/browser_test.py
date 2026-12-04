"""Offline end-to-end checks for the HTML artifact. Requires Playwright/Chromium."""
from pathlib import Path
from playwright.sync_api import sync_playwright

with sync_playwright() as pw:
    browser=pw.chromium.launch(executable_path='/usr/bin/chromium',headless=True,args=['--no-sandbox'])
    p=browser.new_page(viewport={'width':1280,'height':1000})
    errors=[]
    p.on('pageerror',lambda e: errors.append(str(e)))
    p.set_content((Path(__file__).parent/'Certificator_Participationis.html').read_text())
    assert p.locator('#kfrac').inner_text()=='8/245'
    assert p.locator('#nefrac').inner_text()=='35/13'
    assert p.locator('#certificate').inner_text().startswith('Garantía')
    p.screenshot(path='/tmp/lex-desktop.png',full_page=True)
    p.get_by_role('button',name='Triángulo',exact=True).click()
    assert p.locator('#kfrac').inner_text()=='4/147'
    p.get_by_role('button',name='Ciclo uniforme').click()
    assert p.locator('#kfrac').inner_text()=='0'
    p.locator('#e0').fill('2')
    assert 'no es horizontal' in p.locator('#balance').inner_text()
    p.get_by_role('button',name='Extremizador').click()
    p.locator('#radius').fill('0.184597')
    assert p.locator('#certificate').inner_text().startswith('Garantía')
    p.locator('#radius').fill('0.184598')
    assert p.locator('#certificate').inner_text().startswith('Objetivo no certificado')
    p.locator('#radius').fill('0.18')
    # Compare exact browser fraction with standard-library oracle.
    from extremalis import radius_bound
    assert p.locator('#ufrac').text_content()==str(radius_bound('0.18'))
    with p.expect_download() as dl:
        p.get_by_role('button',name='Exportar registro JSON').click()
    assert dl.value.suggested_filename=='QCAL_Participationis_record.json'
    p.set_viewport_size({'width':390,'height':844})
    assert p.evaluate('document.documentElement.scrollWidth <= innerWidth')
    p.screenshot(path='/tmp/lex-mobile.png',full_page=True)
    assert not errors,errors
    browser.close()
print('PASS: extremizer, triangle, uniform cycle, invalid balance, radius boundary, exact rational cross-check, JSON export, mobile layout, no page errors.')
