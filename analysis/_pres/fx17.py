def rep(s, a, b, n=1):
    assert a in s, a[:90]; return s.replace(a, b, n)
s = open('slides5.js', encoding='utf-8').read()
s = rep(s, "title: () => `+${nf(aopMove)} GWh to <em>${f1(AOP.end)}</em>: normalisation does the work, defections take back ${nf(-AOP.def, 0)}`", "title: () => `+${nf(aopMove)} GWh to <em>${f1(AOP.end)}</em>: normalisation does the work`")
s = rep(s, "title: () => `Nine drivers make up the <em>six lines</em>; bucket migration and normalisation are the big two`", "title: () => `Nine drivers sit inside the <em>six AOP lines</em>`")
s = rep(s, r"['Commercial load\nadjustment', AOP.oth]", r"['Commercial\nload adj.', AOP.oth]")
s = rep(s, "'<table class=\"t\" style=\"font-size:17px\"><tr><th>Line</th><th>GWh</th></tr>'", "'<table class=\"t tight\" style=\"font-size:16px\"><tr><th>Line</th><th>GWh</th></tr>'")
s = rep(s, "['Prepaid', 'Zero consumption', 'Net billers', 'Total connected'].map(pick)", "['Prepaid', 'Zero consumption', 'Net billers', 'Total connected'].map(n => AD.bands.find(b => b.b.startsWith(n)))")
s = rep(s, "left:0;top:420px;width:1080px' }, bd);\n    [['RT70 industrial'", "left:0;top:530px;width:1080px' }, bd);\n    [['RT70 industrial'")
open('slides5.js', 'w', encoding='utf-8').write(s)
c = open('pres.css', encoding='utf-8').read()
if 'table.t.tight' not in c: c += "\ntable.t.tight td{padding:5px 12px}table.t.tight th{padding:6px 12px}\n"
open('pres.css', 'w', encoding='utf-8').write(c)
print('ok')
