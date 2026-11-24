# -*- coding: utf-8 -*-
# Artifact version: page content only (no doctype, html, head or body tags). Title and style first, then the deck.
import os, re
H = r'C:\Projects\Sales_Platform\analysis\_pres'
rd = lambda f: open(os.path.join(H, f), encoding='utf-8').read()
D = rd('pres_data_aop.json'); M = rd('map.json'); LOGO = rd('logo.b64')
css = rd('pres.css')
# explicit ground colour token for the letterbox, same in both themes (the deck is a single JPS-template look)
css = css.replace('html,body{height:100%;background:#E9EEF4;overflow:hidden;', 'html,body{height:100%;background:var(--ground);overflow:hidden;margin:0;padding:0;')
css = css.replace(':root{--bg:#FFFFFF;', ':root{--ground:#E9EEF4;--bg:#FFFFFF;')
css += '\n@media (prefers-color-scheme:dark){:root:not([data-theme="light"]){--ground:#0B1424}}\n:root[data-theme="dark"]{--ground:#0B1424}\n:root{padding-top:0!important;padding-bottom:0!important}\n'
body = f'''<title>JPS 2027 Sales Outlook</title>
<style>{css}</style>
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
{rd('order.js')}
initDeck();</script>'''
# guards for sandboxed frames: fullscreen and roundRect may be refused or missing
body = body.replace("function fs() { if (!document.fullscreenElement) document.documentElement.requestFullscreen && document.documentElement.requestFullscreen(); else document.exitFullscreen(); }", "function fs() { try { if (!document.fullscreenElement) { const p = document.documentElement.requestFullscreen && document.documentElement.requestFullscreen(); if (p && p.catch) p.catch(() => {}); } else document.exitFullscreen(); } catch (e) {} }")
body = body.replace("g.beginPath(); g.roundRect(reg[0], reg[1], reg[2], reg[3], 22); g.clip();", "g.beginPath(); if (g.roundRect) g.roundRect(reg[0], reg[1], reg[2], reg[3], 22); else g.rect(reg[0], reg[1], reg[2], reg[3]); g.clip();")
body = body.replace("location.hash = i + 1;", "try { location.hash = i + 1; } catch (e) {}")
assert '<!doctype' not in body.lower() and '<html' not in body.lower()
out = os.path.join(H, 'artifact_page.html'); open(out, 'w', encoding='utf-8').write(body); print('artifact page', len(body) // 1024, 'KB')
