import os
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ.get('CHROMIUM_PATH'),args=['--no-sandbox'])
 for viewport in [{'width':320,'height':568},{'width':393,'height':852}]:
  c=b.new_context(viewport=viewport,has_touch=True,is_mobile=True)
  a=c.new_page();a.set_default_timeout(10000);errors=[];a.on('pageerror',lambda e: errors.append(str(e)))
  a.goto('http://127.0.0.1:8765/');a.locator('#quickStart').click()
  a.evaluate("FutbolSim2.go('league')")
  assert a.locator('#fs2-league-clock button').count()==3
  a.locator('#leagueFixtures .simFixture').first.click()
  assert a.locator('#leagueReveal').is_visible()
  assert a.locator('#leagueFixtures .resultWin').count()==1
  a.locator('#fs2-league-clock button').nth(1).click()
  assert a.locator('[data-div=d2]').get_attribute('class')=='tab active'
  assert a.locator('#leagueFixtures .resultWin').count()==0
  a.locator('#fs2-league-clock button').nth(2).click()
  assert a.locator('.view.active').get_attribute('id')=='cup'
  a.locator('#cupView .simCupFixture').first.click()
  assert a.locator('#cupReveal').is_visible()
  a.screenshot(path='qa-cup-'+str(viewport['width'])+'.png')
  assert a.evaluate('document.documentElement.scrollWidth<=innerWidth+2')
  assert not errors,errors
  c.close()
 print('PASS: league match and result, independent division navigation, cup match and result, two mobile sizes')
 b.close()
