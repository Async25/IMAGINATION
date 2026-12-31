const C=eda.pcb_PrimitiveComponent,D=eda.pcb_Document,L=eda.pcb_PrimitiveLine,V=eda.pcb_PrimitiveVia,S=eda.pcb_PrimitiveString,P=eda.pcb_PrimitivePour,A=eda.pcb_PrimitiveAttribute;
let pos={J1:[290,1105,270],J2:[195,550,270],J3:[1380,190,0],D1:[427,550,270],R1:[1230,425,0],R2:[1230,545,0]};
for(let [i,x]of [1000,1850].entries()){
pos['U'+(i+1)]=[x,940,270];pos['J'+(4+i)]=[x-15*i,1370,0];pos['JP'+(i+1)]=[x-200,495,0];
pos['C'+(1+i*3)]=[x-415,1505,0];pos['C'+(2+i*3)]=[x-300,1075,0];pos['C'+(3+i*3)]=[x+300,1075,0];
pos['R'+(3+i)]=[x-405,495,180]}
let W=60/.0254,H=42/.0254;
for(let c of await C.getAll()){let [x,y,rotation]=pos[c.getState_Designator()];await C.modify(c.getState_PrimitiveId(),{x,y,rotation,...(/^C[2356]$/.test(c.getState_Designator())?{layer:2}:{})})}
for(let a of await A.getAll())if(a.getState_Key()==='Designator')await A.modify(a.getState_PrimitiveId(),{valueVisible:false})
if(!(await eda.pcb_PrimitivePolyline.getAll()).some(a=>a.getState_Layer()==11)){
let poly=eda.pcb_MathPolygon.createPolygon([0,0,'L',W,0,W,H,0,H,0,0]);await eda.pcb_PrimitivePolyline.create('',11,poly,4,false);
for(let x of [3.5,56.5])for(let y of [3.5,38.5])await eda.pcb_PrimitivePad.create(12,'',x/.0254,y/.0254,0,['ELLIPSE',126,126],'',['ROUND',126],0,0,0,false,0)}
return [await D.save(),await D.zoomToBoardOutline(),await eda.pcb_Drc.checkDetailed(),await eda.pcb_Net.getAllNetsName()]



