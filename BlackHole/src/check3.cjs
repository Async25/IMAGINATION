const {chromium}=require('playwright-core');
const url=require('node:url').pathToFileURL(require('node:path').resolve('BlackHole3D.html')).href;
(async()=>{
 const browser=await chromium.launch({channel:'chrome',args:['--enable-unsafe-swiftshader']});
 try{
 const page=await browser.newPage({viewport:{width:1200,height:675},offline:true});
 page.on('console',m=>console.log(m.text().slice(0,280)));page.on('pageerror',e=>console.error(e.message));
 await page.goto(url);await page.evaluate(()=>{paused=true;draw()});
 const snap=async name=>{await page.evaluate(()=>{draw();console.log(gl.getError(),eye.join(','))});await page.screenshot({path:name+'.png'});};
 await snap('start3');
 await page.evaluate(()=>{radius=18;elev=.75;angle=.8;orbit()});await snap('high3');
 await page.evaluate(()=>{radius=10;elev=.26;angle=3;orbit()});await snap('near3');
 }finally{await browser.close()}
})();
