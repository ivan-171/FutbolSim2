import os
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ.get('CHROMIUM_PATH'),args=['--no-sandbox'])
 c=b.new_context(viewport={'width':393,'height':852},has_touch=True,is_mobile=True)
 a=c.new_page();a.set_default_timeout(10000);errors=[];a.on('pageerror',lambda e: errors.append(str(e)))
 a.goto('http://127.0.0.1:8765/');a.locator('#quickStart').click()
 a.evaluate("FutbolSim2.go('market')");assert a.locator('#generateOffers').is_disabled()
 a.evaluate("""()=>{const v=LeagueForge;v.setLeagueTab('d1');v.simLeagueAll();v.setLeagueTab('d2');v.simLeagueAll();while(!v.world.season.cup.finished)v.simCupRound();}""")
 a.evaluate("FutbolSim2.go('market')");assert a.locator('#generateOffers').is_enabled()
 assert a.locator('#offerList .transfer:visible').count()>0
 a.locator('#fs2-offer-search').fill('zzzzzz');assert a.locator('#offerList .transfer:visible').count()==0
 a.locator('#fs2-offer-search').fill('');assert a.locator('#offerList .transfer:visible').count()>0
 a.locator('[data-fs2-market=manual]').click();assert a.locator('#sellerSelect').is_visible()
 seller=a.locator('#sellerSelect option').nth(3).get_attribute('value')
 a.locator('#sellerSelect').select_option(seller)
 a.locator('#generateOffers').click();assert a.locator('#sellerSelect').input_value()==seller
 a.locator('[data-fs2-market=offers]').click();a.locator('#autoMarket').click()
 a.locator('[data-fs2-market=log]').click();assert a.locator('#transferLog').is_visible()
 a.locator('#closeMarket').click();assert a.evaluate('LeagueForge.world.season.no')==2
 assert not errors,errors
 print('PASS: closed market, opening, search, manual selection persistence, auto market, log and T2')
 b.close()
