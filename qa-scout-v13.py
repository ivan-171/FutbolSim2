import os
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ.get('CHROMIUM_PATH'),args=['--no-sandbox'])
 c=b.new_context(viewport={'width':393,'height':852},has_touch=True,is_mobile=True)
 a=c.new_page();a.set_default_timeout(10000);errors=[];a.on('pageerror',lambda e: errors.append(str(e)))
 a.goto('http://127.0.0.1:8765/');a.locator('#quickStart').click()
 a.evaluate("FutbolSim2.go('teams')");a.locator('#fs2-club-div').select_option('Primera')
 assert a.locator('#clubPicker .clubTile:visible').count()==8
 a.locator('#fs2-club-search').fill('zzzzz');assert a.locator('#clubPicker .clubTile:visible').count()==0
 a.locator('#fs2-club-search').fill('');a.locator('#clubPicker .clubTile:visible').nth(2).click()
 name=a.locator('#clubProfile .clubIdentity h2').inner_text()
 a.locator('.fs2-club-profile-squad').click()
 assert a.locator('#playerTeamSelect option:checked').inner_text()==name
 assert a.locator('#playerList .fs2-readonly').count()==18
 a.locator('#playerPosFilter').select_option('POR');assert a.locator('#playerList .fs2-readonly').count()==2
 a.locator('#fs2-reset-filters').click();assert a.locator('#playerList .fs2-readonly').count()==18
 a.locator('#fs2-edit-squad').click();assert a.locator('#playerList .fs2-readonly').count()==0
 old=a.locator('#playerList .po').first.input_value()
 a.locator('#playerList .po').first.fill('85');a.locator('#playerList .po').first.press('Tab')
 a.locator('#fs2-edit-squad').click();assert a.locator('#playerList .fs2-readonly').count()==18
 assert '85' in a.locator('#playerList .fs2-player-rating').all_inner_texts()
 a.screenshot(path='qa-squad.png')
 assert not errors,errors
 print('PASS: division, search, direct club→squad, position filter, reset, edit toggle, actual edit')
 b.close()
