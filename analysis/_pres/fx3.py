import re
s=open('slides1.js',encoding='utf-8').read()
pat=r"steps.push({ l: n.replace(' ', '\n'), v: q[1], sub: 'Current minus AOP for this line' });"
new=r"steps.push({ l: n === 'Other commercial change' ? 'Other\ncommercial\nchange' : n.replace(' ', '\n'), v: q[1], sub: 'Current minus AOP for this line' });"
print(pat in s)
s=s.replace(pat,new)
open('slides1.js','w',encoding='utf-8').write(s)
