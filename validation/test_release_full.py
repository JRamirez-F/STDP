import json,pathlib
from playwright.sync_api import sync_playwright
p=pathlib.Path(__file__).parent
errors=[];out={}
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path='/usr/bin/chromium',headless=True,args=['--no-sandbox','--disable-dev-shm-usage']);pg=b.new_page(viewport={'width':1500,'height':1000});pg.on('pageerror',lambda e:errors.append(str(e)));pg.on('dialog',lambda d:d.accept());pg.set_content((p/'Ephys_Synaptic_Plasticity_SP_A09_9.html').read_text());pg.wait_for_function('window.labState && labState.time_ms>100',timeout=20000);pg.click('#pause');pg.evaluate("document.getElementById('mapSection').open=true")
 pg.select_option('#mapProfile',['hippocampal_cultures','cortical_slices']);pg.select_option('#mapSeedPolicy','fixed');pg.fill('#mapLags','10');pg.click('#mapRun');pg.wait_for_function('mapRows.length===2 && !mapWorker',timeout=180000)
 rows=pg.evaluate('mapRows');assert all(r['valid'] for r in rows);out['classical']=rows;assert abs(rows[1]['responses']['A']['EPSP_percent']-102.84327240227343)<1e-8,rows[1]['responses'];assert abs(rows[1]['responses']['B']['EPSP_percent']-99.80163643772148)<1e-8
 print('Full cortical and cultures pass',[(r['config']['profile'],r['responses']['A']['EPSP_percent']) for r in rows],flush=True)
 pg.select_option('#speed','0');pg.locator('button[data-replay="1"]').click();pg.wait_for_function('window.replayResult',timeout=180000);out['cortical_replay']=pg.evaluate('window.replayResult.result');assert out['cortical_replay']['pass'];print('Full cortical replay pass',flush=True)
 pg.click('#mapBurst');pg.fill('#mapLags','10');pg.select_option('#mapSeedPolicy','fixed');pg.click('#mapRun');pg.wait_for_function('mapRows.length===4 && !mapWorker',timeout=180000)
 rows=pg.evaluate('mapRows.slice(2)');assert all(r['valid'] for r in rows);assert all(r['timing']['matched']==200 for r in rows);out['burst']=rows;assert rows[0]['responses']['A']['EPSP_percent']<100 and rows[1]['responses']['A']['EPSP_percent']>100
 print('Full burst pass',[(r['options']['pattern'],r['responses']['A']['EPSP_percent']) for r in rows],flush=True)
 pg.locator('button[data-replay="3"]').click();pg.wait_for_function('window.replayResult && window.replayResult.actual.options.pattern===2',timeout=180000);out['doublet_replay']=pg.evaluate('window.replayResult.result');assert out['doublet_replay']['pass'];print('Full doublet replay pass',flush=True)
 pg.click('#freshRun');pg.wait_for_function('window.referenceResult && window.referenceResult.options.pattern===2',timeout=180000);out['fresh_reference_compare']=pg.evaluate('compareReplay(mapRows[3],window.referenceResult)');assert out['fresh_reference_compare']['pass'];print('Fresh reference pass',flush=True)
 pg.evaluate("document.getElementById('conditioning').click()")
 pg.wait_for_timeout(300);pg.evaluate("setHistory(5100,100)");pg.wait_for_timeout(300);pg.locator('#scope').scroll_into_view_if_needed();pg.screenshot(path=str(p/'calcium_preview.png'))
 pg.locator('#mapSection').scroll_into_view_if_needed();pg.screenshot(path=str(p/'full_mapping_preview.png'))
 out['page_errors']=errors;assert not errors,errors;(p/'test_release_full_results.json').write_text(json.dumps(out,indent=2));b.close();print('PASS',flush=True)
