t = open('slides2.js', encoding='utf-8').read()
a = "is modelled recovery; the rest is the run rate"
assert "${f1(drv('Hotel recovery'))} is modelled recovery" in t
t = t.replace("${f1(drv('Hotel recovery'))} is modelled recovery", "${f1(D.drvtot['Hotel recovery'])} is modelled recovery")
open('slides2.js', 'w', encoding='utf-8').write(t)
