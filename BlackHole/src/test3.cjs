const {chromium}=require('playwright-core'),assert=require('node:assert/strict');
const url=require('node:url').pathToFileURL(require('node:path').resolve('BlackHole3D.html')).href;
(async()=>{
 const browser=await chromium.launch({channel:process.argv[2]||'chrome',args:['--enable-unsafe-swiftshader']});
 try{
 const page=await browser.newPage({viewport:{width:800,height:450},offline:true});
 const errors=[];
 page.on('pageerror',e=>errors.push(e.message));
 page.on('request',r=>assert.ok(r.url().startsWith('file:')));
 await page.goto(url);
 const wait=()=>page.evaluate(()=>new Promise(res=>requestAnimationFrame(()=>requestAnimationFrame(()=>res()))));
 const key=k=>page.keyboard.press(k);
 const state=()=>page.evaluate(()=>({eye,mode,time,paused,angle,elev,radius,flySpeed,pitch,yaw,err:gl.getError(),full:!!document.fullscreenElement}));
 await wait();
 const a=await state();await wait();assert((await state()).time>a.time);
 await key('p');await wait();const p=await state();await wait();assert.equal((await state()).time,p.time);
 await page.keyboard.down('w');await wait();await page.keyboard.up('w');
 assert((await state()).eye[2]<13.55);
 await page.keyboard.down('Space');await page.waitForTimeout(180);await wait();await page.keyboard.up('Space');
 assert((await state()).eye[1]>.62);
 await page.mouse.move(160,210);await page.mouse.down();await page.mouse.move(310,135);await page.mouse.up();
 assert((await state()).yaw>.4);
 await page.mouse.wheel(0,-160);await wait();assert((await state()).flySpeed>1);
 await key('r');assert.deepEqual((await state()).eye,a.eye);
 await page.click('#mode');await page.click('#menu button:nth-child(2)');assert.equal((await state()).mode,1);
 await page.mouse.move(300,50);await page.mouse.down();await page.mouse.move(190,300);await page.mouse.up();
 assert((await state()).elev>.8);
 await page.mouse.wheel(0,200);await wait();assert((await state()).radius>14);
 await page.click('#mode');await page.click('#menu button:nth-child(3)');await wait();
 const o=await state();assert.equal(o.mode,2);await wait();assert((await state()).angle>o.angle);
 await key('f');await wait();assert((await state()).full);await key('f');await wait();
 await key('r');await key('p');await page.click('#help');await wait();await page.screenshot({path:'src/help3.png'});
 await page.setViewportSize({width:390,height:800});await page.click('#close');await wait();await page.screenshot({path:'src/mobile3.png'});
 await page.evaluate(()=>{setMode(1);angle=Math.PI;radius=23;elev=1.37;orbit();dirty=true;});
 await wait();assert.equal((await state()).err,0);assert.deepEqual(errors,[]);
 const pass=await page.evaluate(()=>{
   home();held.add('KeyW');for(let i=0;i<10;i++)move(.085);held.clear();
   const below=eye.slice();held.add('Space');move(.1);held.clear();
   const above=eye.slice();held.add('KeyW');for(let i=0;i<60;i++)move(.1);held.clear();
   const barrier=Math.hypot(eye[0],eye[1]-.62,eye[2]);
   return {below,above,barrier};
 });
 console.log(pass);
 assert(pass.below[1]<.62 && pass.above[1]>.62 && pass.below[2]<12 && pass.below[2]>7 && pass.barrier>6.23);
 await key('r');assert.deepEqual((await state()).eye,a.eye); console.log('All browser checks passed',process.argv[2]||'chrome');
 }finally{await browser.close()}
})();



