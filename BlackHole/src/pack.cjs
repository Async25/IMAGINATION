const { chromium } = require('playwright-core');
const fs=require('node:fs');
const data=name=>'data:image/png;base64,'+fs.readFileSync(name+'.png').toString('base64');
(async()=>{
 const browser=await chromium.launch({channel:'chrome',args:['--enable-unsafe-swiftshader']});
 try{
 const page=await browser.newPage();
 // Isolate only the lake texture regions used by the renderer.
 const parts=await page.evaluate(async src=>{
   const im=new Image();im.src=src;await im.decode();
   const cut=(x,y,w,h)=>{
    const c=document.createElement('canvas');c.width=w;c.height=h;
    c.getContext('2d').drawImage(im,x,y,w,h,0,0,w,h);return c.toDataURL();
   };
   return {horizon:cut(0,1200,3840,380),west:cut(0,1430,1620,730),east:cut(2540,1430,1300,730)};
 },data('lake'));
 fs.writeFileSync('textures.json',JSON.stringify({...parts,sky:data('sky'),mask:data('mask'),normal:data('normal')}));
 console.log(await page.evaluate(()=>!!document.createElement('canvas').getContext('webgl2')));
 }finally{await browser.close()}
})();
