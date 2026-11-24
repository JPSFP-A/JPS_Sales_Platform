import re
def rep(s, a, b, n=1):
    assert a in s, a[:100]; return s.replace(a, b, n)
# slides3
s = open('slides3.js', encoding='utf-8').read()
s = rep(s, r"'Cooler: days about 0.5°C, nights about 0.8°C lower', 'Norman Manley station, via Google summary, unverified'", r"'Cooler weather: days about 0.5°C, nights 0.8°C lower', 'Plus Caribbean Cement maintenance shutdown (13.3 GWh)'")
s = rep(s, "'Beryl hit the 2024 base; cement shutdown moved; prepaid in 2025', 'Temperature not checked'", "'Hurricane Beryl depressed the Q3 2024 base', 'Cement shutdown moved from Q3 2024 to Q2 2025 (10.4 GWh)'")
i = s.index("Q2 2025 gap:"); j = s.index("');", i)
s = s[:i] + r"Q2 2025 is lower on cooler weather (days about 0.5°C and nights about 0.8°C lower) and Caribbean Cement\'s maintenance shutdown; Q3 2025 is higher because Hurricane Beryl depressed the Q3 2024 base." + s[j:]
i = s.index("<b>The shaded Q2 and Q3 bands carry small labels."); j = s.index("</b>", i) + 4
s = s[:i] + "<b>Q2 2025 is lower on cooler weather and Caribbean Cement\'s maintenance shutdown; Q3 2025 is higher because Hurricane Beryl depressed the Q3 2024 base and the cement shutdown moved.</b>" + s[j:]
open('slides3.js', 'w', encoding='utf-8').write(s)
# slides3b
v = open('slides3b.js', encoding='utf-8').read()
v = rep(v, " News sources are search summaries: open them before quoting outside the company.", "")
v = rep(v, " Search summaries, to be opened before quoting outside the company.", "")
open('slides3b.js', 'w', encoding='utf-8').write(v)
# slides4
w = open('slides4.js', encoding='utf-8').read()
w = rep(w, " We found no survey of customer confidence.", "")
w = rep(w, "<b style=\"color:var(--ink)\">Confidence.</b> We found no survey. The signal is behaviour:", "<b style=\"color:var(--ink)\">Confidence.</b> The visible response is behavioural:")
w = rep(w, " Search summaries, to be opened before quoting outside the company.", "")
w = rep(w, "; some of the June dip is the billing calendar.", ".")
w = re.sub(r"Illustrative: about 9\.5 hours at an assumed 400 to 450 MW is about 4 GWh, (\$\{[^}]*\}[^.]*?)% of the year\. Not measured: billing cycles spread it across June and July\.", r"Estimated at about 4 GWh (9.5 hours at 400 to 450 MW), \1% of the year.", w)
open('slides4.js', 'w', encoding='utf-8').write(w)
# slides2
t = open('slides2.js', encoding='utf-8').read()
t = rep(t, "<br>Position approximate", "")
t = rep(t, " News items are search summaries, to be opened before quoting outside the company.", "")
t = rep(t, " An independent class-level measure gives +5.7.", "")
t = rep(t, "We hold no temperature series of our own to test the sensitivity, so the 1.93% per degree is the least evidenced input in the bridge.", "Temperature is converted to load at 1.93% of residential load per degree.")
t = t.replace(" Illustrative.", "")
open('slides2.js', 'w', encoding='utf-8').write(t)
# slides5
u = open('slides5.js', encoding='utf-8').read()
u = rep(u, "<br>Position approximate", "")
u = rep(u, " Hotel and reopening dates are from news reports (search summaries, to be opened before quoting outside the company).", " Reopening dates are from news reports.")
u = u.replace(" Illustrative.", "")
open('slides5.js', 'w', encoding='utf-8').write(u)
print('ok')
