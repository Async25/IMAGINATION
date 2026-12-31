const C=eda.pcb_PrimitiveComponent,D=eda.pcb_Document,L=eda.pcb_PrimitiveLine,V=eda.pcb_PrimitiveVia,S=eda.pcb_PrimitiveString,P=eda.pcb_PrimitivePour,A=eda.pcb_PrimitiveAttribute;
for(let l of [1,2]){
let poly=eda.pcb_MathPolygon.createComplexPolygon([[15,292,'L',292,292,292,15,2070,15,2070,292,2347,292,2347,1362,2070,1362,2070,1639,292,1639,292,1362,15,1362,15,292]]);
await P.create('GND',l,poly,'solid',false,'GND_'+l,1,8,false)}
return [(await P.rebuildAllCopperRegions()).length,await D.save(),await eda.pcb_Drc.checkDetailed(),await D.getRatlines()]
