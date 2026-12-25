import os
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ.get('CHROMIUM_PATH'),args=['--no-sandbox'])
 for w,h in [(320,568),(393,852),(430,932),(844,390)]:
  c=b.new_context(viewport={'width':w,'height':h},has_touch=True,is_mobile=True)
  a=c.new_page();a.set_default_timeout(10000);errors=[];a.on('pageerror',lambda e: errors.append(str(e)))
  a.goto('http://127.0.0.1:8765/');a.locator('#quickStart').click()
  a.evaluate("document.fonts.ready");assert a.evaluate("document.fonts.check('700 26px FS-Display') && document.fonts.check('400 14px FS-Text')")
  assert a.evaluate("Array.from(document.fonts).filter(f=>f.status==='loaded').length>=2")
  assert a.locator('#fs2-season-masthead').is_visible()
  assert a.locator('#fs2-issue-num').inner_text()=='01'
  assert a.locator('#dashboard .hero').is_hidden()
  assert a.evaluate('document.documentElement.scrollWidth<=innerWidth+2')
  a.evaluate("navigator.serviceWorker.ready");a.wait_for_timeout(500)
  assert a.evaluate("""async()=>{const cache=await caches.open('ivan171-futbolsim2-1.6');return !!(await cache.match('./BarlowCondensed-Bold.woff'))&&!!(await cache.match('./IBM-Plex-Sans.woff'))}""")
  a.screenshot(path='qa-font-'+str(w)+'.png')
  if w==393:
   c.set_offline(True);a.reload();a.wait_for_function("LeagueForge.world && LeagueForge.world.season.no===1")
   a.evaluate("document.fonts.ready");assert a.evaluate("document.fonts.check('700 26px FS-Display')")
  assert not errors,errors
  c.close()
 print('PASS: programme layout 4 sizes, local fonts loaded, cached and offline save/restore')
 b.close()
