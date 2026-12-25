import os
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ.get('CHROMIUM_PATH'),args=['--no-sandbox'])
 c=b.new_context(viewport={'width':393,'height':852},has_touch=True,is_mobile=True)
 a=c.new_page();a.set_default_timeout(10000);errors=[];a.on('pageerror',lambda e: errors.append(str(e)))
 a.goto('http://127.0.0.1:8765/');a.wait_for_timeout(300)
 a.locator('#quickStart').click()
 assert a.evaluate("LeagueForge.world.season.no")==1
 a.evaluate("FutbolSim2.go('league')"); a.locator('#simLeagueAll').click()
 a.locator('[data-div=d2]').click();a.locator('#simLeagueAll').click()
 a.evaluate("FutbolSim2.go('cup')");a.locator('#simCupAll').click()
 assert a.evaluate("LeagueForge.world.phase")== 'market'
 a.evaluate("FutbolSim2.go('market')");a.locator('#autoMarket').click();a.locator('#closeMarket').click()
 assert a.evaluate("LeagueForge.world.season.no")==2
 a.evaluate("FutbolSim2.go('teams')");a.wait_for_timeout(250)
 assert a.locator('.vm152SeasonChart').count()>0
 a.locator('.vm152SeasonChart').scroll_into_view_if_needed();a.locator('.vm152SeasonChart').screenshot(path='qa-real-chart.png')
 a.evaluate("FutbolSim2.go('dashboard')");a.wait_for_timeout(250);a.screenshot(path='qa-live-season.png')
 assert a.locator('#fs2-brand-season').inner_text().startswith('T2')
 a.wait_for_timeout(1500);a.reload();a.wait_for_function("LeagueForge.world && LeagueForge.world.season.no===2", timeout=10000)
 assert a.locator('#quickStart').is_hidden()
 assert a.locator('#fs2-return').inner_text().startswith('Temporada 2')
 a.evaluate("FutbolSim2.go('setup')")
 dialogs=[];a.on('dialog',lambda d:(dialogs.append(d.message),d.dismiss()))
 a.locator('#createWorld').click()
 assert len(dialogs)==1 and a.evaluate("LeagueForge.world.season.no")==2
 assert not errors,errors
 print('PASS: new universe → both leagues → Copa → market → season 2 → club chart → reload')
 b.close()
