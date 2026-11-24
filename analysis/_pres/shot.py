# Screenshots chosen slides of the web deck: python shot.py 15 17
import sys
from playwright.sync_api import sync_playwright
want = [int(a) for a in sys.argv[1:]]
errs = []
with sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page(viewport={'width': 1920, 'height': 1080})
    pg.on('pageerror', lambda e: errs.append(str(e))); pg.on('console', lambda m: errs.append(m.text) if m.type == 'error' else None)
    pg.goto('file:///C:/Projects/Sales_Platform/analysis/_deliverables_Nov2026/JPS_2027_Sales_Outlook_Presentation.html'); pg.wait_for_timeout(1200)
    n = pg.evaluate('SL.length')
    for i in range(1, n):
        pg.keyboard.press('ArrowRight'); pg.wait_for_timeout(300)
        if (i + 1) in want:
            pg.wait_for_timeout(4500)
            pg.screenshot(path='C:/Projects/Sales_Platform/analysis/_pres/ppqa/w%d.png' % (i + 1))
    print('slides', n, 'errors', errs[:5])
    b.close()
