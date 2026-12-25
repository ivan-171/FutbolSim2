import os
from playwright.sync_api import sync_playwright
import json
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ.get('CHROMIUM_PATH'),args=['--no-sandbox'])
 for w,h in [(320,568),(393,852),(430,932),(844,390)]:
  c=b.new_context(viewport={'width':w,'height':h},has_touch=True,is_mobile=True)
  page=c.new_page();page.set_default_timeout(5000);errors=[];page.on('pageerror',lambda e: errors.append(str(e)))
  page.goto('http://127.0.0.1:8765/');page.wait_for_timeout(300)
  assert page.locator('#fs2-location').inner_text().lower().startswith('inicio')
  page.locator('#fs2-next').click(); assert page.locator('.view.active').get_attribute('id')=='league'
  # Native CDP touch gestures over the navigation label; no button involved.
  sess=c.new_cdp_session(page)
  box=page.locator('#fs2-location').bounding_box(); y=box['y']+box['height']/2
  sess.send('Input.dispatchTouchEvent',{'type':'touchStart','touchPoints':[{'x':w*.7,'y':y}]})
  for x in [w*.6,w*.5,w*.4,w*.3]:sess.send('Input.dispatchTouchEvent',{'type':'touchMove','touchPoints':[{'x':x,'y':y}]})
  sess.send('Input.dispatchTouchEvent',{'type':'touchEnd','touchPoints':[]})
  page.wait_for_timeout(80); assert page.locator('.view.active').get_attribute('id')=='tables',(w,page.locator('.view.active').get_attribute('id'))
  page.locator('#fs2-prev').click();assert page.locator('.view.active').get_attribute('id')=='league'
  page.evaluate("FutbolSim2.go('dashboard')")
  assert page.locator('[data-vm-view=dashboard]').get_attribute('aria-current')=='page'
  assert page.evaluate('document.documentElement.scrollWidth<=innerWidth+2')
  bar=page.locator('.vm-tabbar').bounding_box(); assert bar['x']>=-1 and bar['x']+bar['width']<=w+1,(w,bar)
  assert not errors,errors
  if w==393:
   page.screenshot(path='qa-home.png')
   result=page.evaluate("""()=>{const v=window.LeagueForgeVM;const keys=['coreTest','balanceTest','draftTest','balance13Test','autosaveTest','vm14Test','vm141Test','vm142Test','vm15Test','vm151Test','vm152Test'];return keys.map(k=>[k,v[k]()])}""")
   open('qa-results.json','w').write(json.dumps(result,ensure_ascii=False,indent=2))
   assert all(x['ok'] for _,v in result for x in v),result
   print('suites',[(k,type(val).__name__,len(val) if isinstance(val,list) else val.keys() if isinstance(val,dict) else val) for k,val in result])
   # original storage sentinel never touched; new cache cannot delete sibling game cache.
   page.evaluate("""async()=>{localStorage.setItem('leagueforge-universe-autosave-v5','original-sentinel');await caches.open('other-game-sentinel');await navigator.serviceWorker.ready}""")
   page.reload();page.wait_for_timeout(250)
   assert page.evaluate("localStorage.getItem('leagueforge-universe-autosave-v5')")=='original-sentinel'
   assert page.evaluate("caches.has('other-game-sentinel')")
   assert page.evaluate("FutbolSim2.storageKeys().db==='futbolsim2-db' && FutbolSim2.storageKeys().auto==='futbolsim2-universe-autosave-v5'")
   chart=page.evaluate("""()=>FutbolSim2.chart(1,[{season:1,div:'d1',pos:1,total:8,pts:42,champion:true,cupWinner:true},{season:2,div:'d2',pos:3,total:8,pts:28,cupFinalist:true},{season:3,div:'d1',pos:2,total:8,pts:30}])""")
   page.evaluate("(chart)=>{const a=document.createElement('div');a.id='qa-chart';a.innerHTML=chart;document.querySelector('.view.active').prepend(a)}",chart)
   assert page.locator('#qa-chart .vm152LeagueHalf').count()==3
   assert page.locator('#qa-chart .vm152CupHalf').count()==3
   for el in page.locator('#qa-chart .vm152Bar').all():
    l=el.locator('.vm152LeagueHalf').bounding_box();r=el.locator('.vm152CupHalf').bounding_box()
    assert abs(l['width']-r['width'])<.1 and l['x']+l['width']<r['x']
   page.locator('#qa-chart').screenshot(path='qa-chart.png')
  print('PASS',w,h)
  c.close()
 b.close()
