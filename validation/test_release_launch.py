from pathlib import Path
from playwright.sync_api import sync_playwright
import json,threading
from http.server import ThreadingHTTPServer,SimpleHTTPRequestHandler
p=Path(__file__).parent/'Ephys_Synaptic_Plasticity_SP_A09_9.html';res={}
server=ThreadingHTTPServer(('127.0.0.1',0),SimpleHTTPRequestHandler);threading.Thread(target=server.serve_forever,daemon=True).start()
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path='/usr/bin/chromium',headless=True,args=['--no-sandbox','--disable-dev-shm-usage'])
 for mode,u in [('file',p.as_uri()),('http',f'http://127.0.0.1:{server.server_port}/{p.name}')]:
  pg=b.new_page()
  try:
   pg.goto(u,timeout=4000);pg.wait_for_function('window.labState && labState.time_ms>100',timeout=4000);res[mode]={'pass':True}
  except Exception as e:res[mode]={'pass':False,'message':str(e)[:500]}
  pg.close();print(mode,res[mode],flush=True)
 pg=b.new_page(viewport={'width':1500,'height':1000});pg.on('dialog',lambda d:d.accept());errors=[];pg.on('pageerror',lambda e:errors.append(str(e)));pg.set_content(p.read_text());pg.wait_for_function('window.labState && labState.time_ms>100',timeout=10000)
 for model in ['Clopath','fixed']:
  pg.select_option('#model',model);pg.click('#apply');pg.wait_for_function(f"window.labState && active.kind==='{model}' && labState.time_ms>50 && labState.measurements.length===0",timeout=5000);pg.click('#stimA');pg.wait_for_function('window.labState && labState.measurements.length>0',timeout=8000);q=pg.evaluate('labState.measurements.at(-1)');res[model]={'valid':q['valid'],'EPSP_mV':q['EPSP_mV'],'EPSP_percent':q['EPSP_percent']};assert q['valid'];print(model,res[model],flush=True)
 res['page_errors']=errors;b.close()
server.shutdown();(p.parent/'release_launch_tests.json').write_text(json.dumps(res,indent=2));print(json.dumps(res,indent=2))
