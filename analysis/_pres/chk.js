const fs=require('fs');const h=fs.readFileSync('C:/Projects/Sales_Platform/analysis/_deliverables_Nov2026/JPS_2027_Sales_Outlook_Presentation.html','utf8');
const m=[...h.matchAll(/<script>([\s\S]*?)<\/script>/g)].map(x=>x[1]);
try{new Function(m[1]);console.log('syntax ok',m.length)}catch(e){console.log('SYNTAX',e.message)}
