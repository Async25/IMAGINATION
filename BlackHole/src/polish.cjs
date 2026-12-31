const fs=require('fs');
const path='BlackHole3D.html';
let s=fs.readFileSync('src/v1.html','utf8');
for(let [a,b] of [
['0.68*pow(R/max(R,b),2.35)','0.25*pow(R/max(R,b),3.8)'],
['.17+k*.83','.13+k*.82'],['.41+random()*.58+k*1.25','.4+random()*.51+k*.67'],
['.005+.47*pow(neb,5.)','.001+.57*pow(neb,5.)'],
['.14*time*pow(7./r,1.4)+1.8*log(r)','.21*time*pow(7./r,1.4)+3.6*log(r)'],
['float q=r*21.+l*1.7;', 'float q=r*18.+l*2.1+sin(phi*5.+r*.5)*.74;'],
['float wave=.018*sin(9.*a+time*.8)+.009*sin(17.*a-time*1.24);','float wave=.032*sin(9.*a+time*.8)+.024*sin(17.*a-time*1.24)+.085*(gas(n.xy*13.+time*.14)-.5);'],
['float veil=exp(-abs(u)*5.3)*.165;', 'float veil=exp(-abs(u)*5.3)*.165;\n   float wisps=gas(vec2(cos(a),sin(a))*4.+vec2(b*16.-wave*6.,time*.26));\n   arch+=pow(wisps,5.)*.73*exp(-abs(u-1.05)*1.95)*smoothstep(.12,.55,u);'],
['float fres=.088+.32*pow','float fres=.143+.37*pow'],
['slope*=.076','slope*=.117'],
['return base+fres*light*(.76+caustic*.37)', 'return base+fres*light*(.96+caustic*.37)'],
['float rim=exp(-max(0.,d-5.97)*2.4);','float rim=exp(-max(0.,d-5.97)*4.);'],
['vec3(.78,.85,.94)*(.12+caustic*.7)','vec3(.78,.85,.94)*(.17+caustic*.7)'],
['.09,1.,smoothstep(.01,1.7,abs(ro.y))','.04,1.,smoothstep(.01,1.95,abs(ro.y))'],
['col=disk(ro,rd,t,col);','col=disk(ro,rd,t,col);\n   if(t>48.)col=mix(col,space(eye,rd,1e5),smoothstep(48.,130.,t));'],
['else col=space(eye,rd,t);','else col=space(eye,rd,t);'],
['.52,13.55','.44,13.55']
])s=s.replace(a,b);
fs.writeFileSync(path,s);
