const {chromium}=require('playwright-core');
const url=require('node:url').pathToFileURL(require('node:path').resolve('../BlackHole.html')).href;
(async()=>{
 const browser=await chromium.launch({channel:'chrome',args:['--enable-unsafe-swiftshader']});
 try{
 const page=await browser.newPage({viewport:{width:1280,height:720},offline:true});
 page.on('console',m=>console.log(m.text().slice(0,220)));page.on('pageerror',e=>console.error(e.message));
 await page.goto(url);await page.waitForTimeout(1250);
 await page.keyboard.press('Space');await page.waitForTimeout(200);
 const a=await page.screenshot({path:'preview.png'});
 await page.waitForTimeout(300);console.log('paused',a.equals(await page.screenshot()));
 await page.keyboard.press('Space');await page.waitForTimeout(750);
 console.log('motion',!a.equals(await page.screenshot({path:'later.png'})));
 await page.keyboard.press('f');await page.waitForTimeout(200);console.log('fullscreen',await page.evaluate(()=>!!document.fullscreenElement));
 await page.keyboard.press('f');
 await page.setViewportSize({width:390,height:780});await page.waitForTimeout(300);
 await page.screenshot({path:'phone.png'});
 await page.setViewportSize({width:1024,height:576});
 await page.addInitScript(()=>{const get=HTMLCanvasElement.prototype.getContext;HTMLCanvasElement.prototype.getContext=function(type,...rest){return type==='webgl2'?null:get.call(this,type,...rest)}});
 await page.reload();await page.waitForTimeout(850);await page.screenshot({path:'fallback.png'});
 }finally{await browser.close()}
})();
