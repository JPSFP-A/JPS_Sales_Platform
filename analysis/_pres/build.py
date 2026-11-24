# -*- coding: utf-8 -*-
import os
H = r'C:\Projects\Sales_Platform\analysis\_pres'
rd = lambda f: open(os.path.join(H, f), encoding='utf-8').read()
D = rd('pres_data_aop.json'); M = rd('map.json'); LOGO = rd('logo.b64')
html = f'''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>2027 Sales Outlook</title><style>{rd('pres.css')}</style></head><body>
<div id="stage"><canvas id="rain" width="1920" height="1080"></canvas><div id="slides"></div><div id="flash"></div>
<div id="chrome"><img id="logo" alt="JPS" src="data:image/png;base64,{LOGO}">
<div class="tools"><div class="tm" id="tm">00:00 / 20:00</div><div class="btn" id="nts">Notes</div><div class="btn" id="snd">Sound off</div><div class="btn" id="fsb">Full screen</div></div>
<div id="nav-l" style="position:absolute;left:0;top:90px;bottom:120px;width:70px;cursor:pointer;z-index:4"></div><div id="nav-r" style="position:absolute;right:0;top:90px;bottom:120px;width:70px;cursor:pointer;z-index:4"></div>
<div id="prog"></div><div id="foot"><span id="fnum" style="font-weight:700">1</span>Jamaica Public Service | 2027 Sales Outlook</div><div id="conf">CONFIDENTIAL</div></div>
<div id="notes"></div></div><div id="tip"></div>
<script>const D={D};const MAP={M};</script>
<script>{rd('core.js')}
{rd('slides1.js')}
{rd('slides2.js')}
{rd('slides3.js')}
{rd('slides3b.js')}
{rd('slides4.js')}
{rd('slides5.js')}
{rd('slides6.js')}
{rd('slides7.js')}
{rd('slides8.js')}
{rd('order.js')}
initDeck();</script></body></html>'''
out = r'C:\Projects\Sales_Platform\analysis\_deliverables_Nov2026\JPS_2027_Sales_Outlook_Presentation.html'
open(out, 'w', encoding='utf-8').write(html); print('written', len(html) // 1024, 'KB')
