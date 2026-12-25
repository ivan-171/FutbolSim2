import os
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ.get('CHROMIUM_PATH'),args=['--no-sandbox'])
 c=b.new_context(viewport={'width':393,'height':852},has_touch=True,is_mobile=True)
 a=c.new_page();a.set_default_timeout(10000);errors=[];a.on('pageerror',lambda e: errors.append(str(e)))
 a.goto('http://127.0.0.1:8765/');a.locator('#quickStart').click()
 # 12 complete seasons through the existing game engine, then inspect actual team chart.
 a.evaluate("""()=>{const v=LeagueForge;for(let i=0;i<12;i++){v.setLeagueTab('d1');v.simLeagueAll();v.setLeagueTab('d2');v.simLeagueAll();for(let j=0;j<20&&!v.world.season.cup.finished;j++)v.simCupRound();if(v.world.phase!=='market')throw Error('phase');v.startNextSeason()}}""")
 a.evaluate("FutbolSim2.go('teams')");winner=a.evaluate('LeagueForge.world.history.at(-1).cupWinnerId');a.locator('#clubProfileSelect').select_option(str(winner));r=a.locator('.vm152SeasonChart');assert r.locator('.vm152SeasonCol:visible').count()==10
 r.locator('[data-fs2-range=all]').click();assert r.locator('.vm152SeasonCol:visible').count()==12
 assert r.locator('[data-vm152-jump=first]').is_enabled()
 r.locator('[data-vm152-jump=first]').click();assert 'T1' in r.locator('.vm152Picked').inner_text()
 r.locator('[data-fs2-range="10"]').click();assert r.locator('.vm152SeasonCol:visible').count()==10
 assert r.locator('[data-vm152-jump=first]').is_disabled()
 # independent cup heights on same chart baseline
 heights=r.locator('.vm152CupHalf:visible').evaluate_all("(xs)=>xs.map(x=>Math.round(x.getBoundingClientRect().height))")
 assert set(heights)<= {5,44,70} and 70 in heights,heights
 assert not errors,errors
 r.screenshot(path='qa-history-real.png')
 print('PASS 12 actual seasons, 10/all range, first/last detail, independent cup heights',heights)
 b.close()
