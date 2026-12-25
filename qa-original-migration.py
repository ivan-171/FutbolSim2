import os,json
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ.get('CHROMIUM_PATH'),args=['--no-sandbox'])
 c=b.new_context(viewport={'width':393,'height':852},has_touch=True,is_mobile=True)
 a=c.new_page();a.set_default_timeout(10000);a.goto('http://127.0.0.1:8765/original-fixture/');a.locator('#quickStart').click()
 a.evaluate("""()=>{const v=LeagueForge;v.setLeagueTab('d1');v.simLeagueAll();v.setLeagueTab('d2');v.simLeagueAll();while(!v.world.season.cup.finished)v.simCupRound();v.startNextSeason()}""")
 # Synthetic save from the original code, not any user save.
 payload=a.evaluate("JSON.stringify({version:'5.5',world:LeagueForge.world})").encode()
 c.close()
 c=b.new_context(viewport={'width':393,'height':852},has_touch=True,is_mobile=True);a=c.new_page();a.goto('http://127.0.0.1:8765/');a.wait_for_timeout(500);a.evaluate("FutbolSim2.go('history')");a.locator('#importFile').set_input_files({'name':'original-VM-1.5.2.json','mimeType':'application/json','buffer':payload})
 a.wait_for_function("LeagueForge.world && LeagueForge.world.season.no===2")
 assert a.evaluate("LeagueForge.world.history.length===1")
 print('PASS: original code synthetic T2 migrated to independent FS2, prior history retained')
 b.close()
