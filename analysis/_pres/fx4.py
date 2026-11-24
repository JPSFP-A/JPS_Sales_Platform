c=open('pres.css',encoding='utf-8').read()
c=c.replace(".hm .h{background:none;",".hm .h,.hm .r{opacity:1;transform:none}\n.hm .h{background:none;")
open('pres.css','w',encoding='utf-8').write(c)
t=open('slides2.js',encoding='utf-8').read()
i=t.index("    const bw = h('div', { style: 'margin-top:20px' }, tw);"); j=t.index("    const ins = h('div', { class: 'row abs'")
t=t[:i]+t[j:]
open('slides2.js','w',encoding='utf-8').write(t)
