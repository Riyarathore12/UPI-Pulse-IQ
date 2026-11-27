from playwright.sync_api import sync_playwright
from pathlib import Path
Path('screenshots').mkdir(exist_ok=True)
with sync_playwright() as p:
 b=p.chromium.launch(args=['--no-sandbox']); page=b.new_page(viewport={'width':1440,'height':1000},device_scale_factor=1); page.goto('http://127.0.0.1:8501'); page.get_by_text('Digital payments intelligence',exact=True).wait_for(timeout=120000)
 for i,name in enumerate(['Overview','Regional intelligence','Forecast','SQL lab','Data explorer']):
  page.get_by_role('tab',name=name,exact=True).click(); page.wait_for_timeout(2000); page.screenshot(path=f'screenshots/{i+1}.png',full_page=True)
 b.close()
