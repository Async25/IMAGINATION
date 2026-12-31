const C=eda.pcb_PrimitiveComponent,D=eda.pcb_Document,L=eda.pcb_PrimitiveLine,V=eda.pcb_PrimitiveVia,S=eda.pcb_PrimitiveString,P=eda.pcb_PrimitivePour,A=eda.pcb_PrimitiveAttribute;
let old=await S.getAll();if(old.length)await S.delete(old.map(o=>o.getState_PrimitiveId()))
let ts=[];function t(x,y,s,h=38,r=0,l=3){ts.push([l,x,y,s,'default',h,Math.max(6,Math.round(h*.14)),5,r,false,0,false,false])}
function b(x,y,s,h=38,r=0){t(x,y,s,h,r,4)}
for(let [i,x] of [1000,1850].entries()){
let j=i+1,k=i*3+1,axis=i?'PITCH':'YAW'
t(x,951,axis,92);t(x,859,'U'+j+'   /   TMC2209',47);
for(let [row,str]of ['EN M1 M2 PD - CK ST DI','VM G A2 A1 B1 B2 IO G'].entries())
for(let [m,a]of str.split(' ').entries())t(x-350+m*100,row?1100:777,a,36)
t(x-250,616,'1',28);t(x-150,616,'2',28);
t(x-32,501,axis,38,90);t(x-390,566,'R'+(3+i),34)
t(x-i*15,1540,'J'+(4+i)+'   '+axis,49)
for(let [m,a]of ['A2','A1','B1','B2'].entries())t(x-i*15-150+m*100,1285,a,34)
t(x-415,1330,'C'+k,36)
b(x-300,1000,'C'+(k+1),34);b(x+300,1000,'C'+(k+2),34)
b(x,900,axis+'    /    TMC2209',54)
for(let [m,a]of 'EN MS1 MS2 PDN NC CLK STP DIR'.split(' ').entries())b(x-350+m*100,775,a,32)
for(let [m,a]of 'VM G A2 A1 B1 B2 VIO G'.split(' ').entries())b(x-350+m*100,1280,a,32)
b(x-250,605,'1',34);b(x-150,605,'2',34)
}
t(360,1490,'4S',60);t(221,1100,'J1  IN',45,90);t(82,550,'J2  OUT',42,90);
for(let [x,y,a] of [[490,925,'+'],[490,1110,'-'],[293,735,'+'],[293,370,'-']])t(x,y,a,52)
t(480,740,'D1',36);t(1070,427,'R1',33);t(1050,545,'R2',33)
t(486,226,'DUAL AXIS',42);t(486,149,'REV A',38)
t(1710,190,'CTRL',40)
t(1100,140,'1',42)
t(1900,420,'JP2',35)
t(680,325,'JP1',37);t(977,190,'J3',41)
b(223,1100,'4S  IN',44,90);b(185,550,'4S   OUT',45,90)
for(let [x,y,a] of [[487,910,'+'],[487,1300,'-'],[293,735,'+'],[290,346,'-']])b(x,y,a,60)
for(let [m,a]of ['3V3','TX','YEN','YST','PDI'].entries())b(1180+m*100,66,a,36)
for(let [m,a]of ['G','RX','YDI','PEN','PST'].entries())b(1180+m*100,315,a,36)
b(560,190,'J3   /   MCU',46);b(1900,155,'REV A',46)
b(1200,462,'OPEN = 0',42)
for(let a of ts)await S.create(...a);
return [ts.length,await D.save(),await D.zoomToBoardOutline(),await eda.pcb_Drc.checkDetailed()]


