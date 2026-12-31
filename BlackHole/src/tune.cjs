const fs=require('fs');
const path='BlackHole3D.html';
let s=fs.readFileSync(path,'utf8');
for(let [a,b] of [
['.52,13]', '.52,13.55]'],['1.37*pow','0.68*pow'],['along<last+1.&&b>4.8','b>4.35'],['exp(-abs(u)*3.7)*.24','exp(-abs(u)*5.3)*.165'],['*smoothstep(0.,2.,along)','*smoothstep(-1.65,-.8,x)*smoothstep(0.,2.,along)'],['arch*3.75','arch*2.35'],['u)*2.6','u)*3.85'],['(.11+1.9*f*f+.81*h*h+.52*fine*fine)*(.28+2.9*l*l)','(.044+2.35*f*f*f+.68*h*h+.52*fine*fine)*(.14+2.8*l*l)'],['(.12+e*1.75)','(.085+e*1.04)'],['float e=exp','fade*=mix(.09,1.,smoothstep(.01,1.7,abs(ro.y)));\n float e=exp'],['.17+.43*pow','.088+.32*pow'],['.013,.017,.024','.008,.009,.011'],['.24+caustic','.12+caustic*.7'],['.62,.75,.94','.78,.85,.94'],['.105/(1.', '.076/(1.'],['*1.24);','*1.1);'],['.28+2.9','.28+2.9'],['.105*glow','.024*glow'],['5.5).rgb*.28','5.5).rgb*.18'],['7.).rgb*.21','6.5).rgb*.10'],['vec3(.003,.004,.006)','vec3(.0007,.0009,.0013)'],['.008*dust+band*(.021+.36*pow(neb,4.))','.002*dust+band*(.005+.47*pow(neb,5.))'],['j<46500','j<64000']
])s=s.replace(a,b);
fs.writeFileSync(path,s);
