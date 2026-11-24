// Runs the deck scripts in a stubbed context and exports the slide titles, notes and shared data for the PowerPoint build.
const fs = require('fs'), vm = require('vm');
const html = fs.readFileSync('C:/Projects/Sales_Platform/analysis/_deliverables_Nov2026/JPS_2027_Sales_Outlook_Presentation.html', 'utf8');
const scripts = [...html.matchAll(/<script[^>]*>([\s\S]*?)<\/script>/g)].map(m => m[1]);
const mk = () => { const f = function () { }; return new Proxy(f, { get: (t, k) => (k === Symbol.toPrimitive ? () => '' : k === 'length' ? 0 : k === 'then' ? undefined : mk()), apply: () => mk(), construct: () => mk(), set: () => true }); };
const ctx = { console, setTimeout: () => 0, clearTimeout() { }, setInterval: () => 0, clearInterval() { }, requestAnimationFrame: () => 0, cancelAnimationFrame() { }, Math, JSON, Date, Array, Object, String, Number, parseFloat, parseInt, isNaN, Set, Map, Promise, RegExp, Error, Infinity, NaN };
ctx.window = ctx; ctx.document = mk(); ctx.location = { search: '', hash: '' }; ctx.navigator = mk(); ctx.localStorage = mk(); ctx.AudioContext = function () { return mk(); }; ctx.addEventListener = () => { }; ctx.innerWidth = 1920; ctx.innerHeight = 1080; ctx.getComputedStyle = () => mk();
vm.createContext(ctx);
let i = 0;
for (const s of scripts) { i++; try { vm.runInContext(s, ctx, { filename: 'script' + i }); } catch (e) { console.error('script', i, 'stopped:', e.message.slice(0, 120)); } }
const out = vm.runInContext(`(() => { const o = { slides: SL.map((d, i) => ({ n: i + 1, kick: d.kick, title: typeof d.title === 'function' ? d.title() : d.title, notes: d.notes, min: d.min })) }; return JSON.stringify(o); })()`, ctx);
fs.writeFileSync('C:/Projects/Sales_Platform/analysis/_pres/deck_export.json', out);
console.log('slides', JSON.parse(out).slides.length);
