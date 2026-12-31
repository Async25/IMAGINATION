const fs=require('node:fs');
fs.writeFileSync('../BlackHole.html',fs.readFileSync('template.html','utf8').replace('__TEXTURES__',()=>fs.readFileSync('textures.json','utf8')));
