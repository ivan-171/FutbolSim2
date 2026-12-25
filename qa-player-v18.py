import os
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ.get('CHROMIUM_PATH'),args=['--no-sandbox'])
 for w,h in [(320,568),(393,852)]:
  c=b.new_context(viewport={'width':w,'height':h},has_touch=True,is_mobile=True)
  a=c.new_page();a.set_default_timeout(10000);errors=[];a.on('pageerror',lambda e: errors.append(str(e)))
  a.goto('http://127.0.0.1:8765/');a.locator('#quickStart').click()
  a.evaluate("LeagueForge.setLeagueTab('d1');LeagueForge.simLeagueRound();FutbolSim2.go('players')")
  row=a.locator('#playerList .playerrow').first;pid=int(row.get_attribute('data-player-id'));name=row.locator('.pn').input_value()
  row.locator('.fs2-player-dossier').click()
  assert a.locator('#fs2-player-file').is_visible()
  assert a.locator('#fs2-file-title').inner_text().lower()==name.lower()
  assert a.locator('.fs2-file-kpis b').count()==6
  assert a.locator('.fs2-file-clubs').count()>=2
  a.screenshot(path='qa-player-'+str(w)+'.png')
  a.locator('#fs2-file-close').click()
  assert not a.locator('#fs2-player-file').is_visible()
  a.locator('#playerPosFilter').select_option('POR');assert a.locator('#playerList .fs2-player-dossier:visible').count()==2
  a.locator('#fs2-edit-squad').click();assert a.locator('#playerList .fs2-player-dossier:visible').count()==0
  assert not errors,errors
  c.close()
 print('PASS: player dossier, historical fields, close, filter, edit mode in two mobile sizes')
 b.close()
