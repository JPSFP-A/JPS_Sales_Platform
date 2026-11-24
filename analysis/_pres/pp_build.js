const L = require('./pp_lib.js');
const parts = process.argv.slice(2).length ? process.argv.slice(2) : ['a'];
parts.forEach(p => require('./pp_' + p + '.js')(L));
const out = 'C:/Projects/Sales_Platform/analysis/_pres/pp_raw.pptx';
L.pres.writeFile({ fileName: out }).then(f => console.log('wrote', f));
