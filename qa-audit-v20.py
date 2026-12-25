import os,json
from playwright.sync_api import sync_playwright
VIEWS=['dashboard','league','tables','cup','teams','players','stats','market','history','records','hof','setup']
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ.get('CHROMIUM_PATH'),args=['--no-sandbox'])
 for w,h in [(320,568),(393,852),(430,932),(844,390),(1280,900)]:
  c=b.new_context(viewport={'width':w,'height':h},has_touch=True,is_mobile=w<1000)
  a=c.new_page();a.set_default_timeout(10000);errors=[];a.on('pageerror',lambda e: errors.append(str(e)))
  a.goto('http://127.0.0.1:8765/');a.locator('#quickStart').click()
  a.evaluate("""()=>{const v=LeagueForge;v.setLeagueTab('d1');v.simLeagueAll();v.setLeagueTab('d2');v.simLeagueAll();while(!v.world.season.cup.finished)v.simCupRound();}""")
  for view in VIEWS:
   a.evaluate('(v)=>FutbolSim2.go(v)',view);a.wait_for_timeout(160)
   assert a.locator('.view.active').get_attribute('id')==view
   assert a.evaluate("getComputedStyle(document.body).fontFamily.includes('Arial')")
   assert a.evaluate('document.documentElement.scrollWidth <= innerWidth+2'),(w,view,a.evaluate('document.documentElement.scrollWidth'))
   bar=a.locator('.vm-tabbar').bounding_box();assert bar['x']>=-1 and bar['x']+bar['width']<=w+1,(w,view,bar)
  if w==393:
   a.evaluate("FutbolSim2.go('market')");a.locator('#autoMarket').click();a.locator('#closeMarket').click()
   assert a.evaluate('LeagueForge.world.season.no')==2
   old=a.evaluate('JSON.stringify({world:LeagueForge.world})')
   a.evaluate("FutbolSim2.go('history')");a.locator('#importFile').set_input_files({'name':'bad.json','mimeType':'application/json','buffer':b'{"world":{}}'})
   a.wait_for_timeout(300);assert a.evaluate('LeagueForge.world.season.no')==2
   valid=json.loads(old);valid['world']['name']='Copia de pruebas';buf=json.dumps(valid).encode()
   a.on('dialog',lambda d:d.accept())
   a.locator('#importFile').set_input_files({'name':'test.json','mimeType':'application/json','buffer':buf})
   a.wait_for_function("LeagueForge.world.name==='Copia de pruebas'")
   a.evaluate("FutbolSim2.go('history')");a.locator('#fs2-undo-import').click()
   a.wait_for_function("LeagueForge.world.name!=='Copia de pruebas'")
   a.wait_for_timeout(1000);a.reload();a.wait_for_function("LeagueForge.world && LeagueForge.world.season.no===2")
   assert a.evaluate("LeagueForge.world.name!=='Copia de pruebas'")
   stress=a.evaluate('LeagueForgeVM.stress13(30,17117)');open('qa-stress-v19.json','w').write(json.dumps(stress,indent=2,ensure_ascii=False));print('STRESS',stress['archived'],'seasons, violations',len(stress['violations']))
   assert stress['archived']==30 and not stress['violations']
  assert not errors,errors
  c.close()
  print('PASS 12 views',w,h)
 b.close()
