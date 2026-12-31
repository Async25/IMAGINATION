import json
open('wire.js','w').write(open('head').read()+'let ps='+json.dumps(json.load(open('parts')))+',pins='+json.dumps(json.load(open('place.out'))[0])+""",r=[];
for(let [d,gs]of Object.entries(pins))for(let {x,y,pinId,pinNumber,side}of gs){
 let net=ps[d][3][+pinNumber-1],line=side=='top'?[x,y,x,y+25,x+(pinNumber=='1'?-60:60),y+25]:[x,y,x+(side=='left'?-1:1)*(d.startsWith('U')||d=='J3'?90:60),y];
 let a=net=='-'?await eda.sch_SourcePin.setNoConnect({...ctx,primitiveId:pinId.split('-')[0],pinId,noConnect:true}):await eda.sch_SourcePrimitiveWire.add({...ctx,line,net});if(!a.ok)return [d,pinNumber,a,r.length];r.push([d,pinNumber,net,line])}
return [await eda.sch_SourceDocument.waitForPersistReady({projectId:p.uuid}),r]""")
