import json
names=json.load(open("names"))
parts={}
def add(ref,k,x,y,ns):
 parts[ref]=[names[k],x,y,ns.split()]
add('J1','C431092',165,715,'GND VBAT - -')
add('J2','C2913282',400,715,'VBAT GND - -')
add('D1','C353382',605,715,'VBAT GND')
add('J3','C9036',900,580,'3V3 GND MCU_TX PDN Y_EN_N Y_DIR Y_STEP P_EN_N P_DIR P_STEP')
add('R1','C17513',800,470,'MCU_TX PDN')
add('R2','C17414',1010,470,'3V3 PDN')
for i,t in enumerate(['Y','P']):
 y=555-i*260
 add('U'+str(i+1),'MOD',255,y,f'{t}_EN_N {t}_MS1 {t}_MS2 PDN - GND {t}_STEP {t}_DIR GND 3V3 {t}_B2 {t}_B1 {t}_A1 {t}_A2 GND VBAT')
 add('J'+str(i+4),'C21273',565,y+45,f'{t}_A2 {t}_A1 {t}_B1 {t}_B2')
 add('JP'+str(i+1),'C66690',560,y-35,f'3V3 {t}_MS1 3V3 {t}_MS2')
 add('R'+str(i+3),'C17414',560,y-85,f'3V3 {t}_EN_N')
 for j in range(3):
  add('C'+str(3*i+j+1),['C88754','C49678','C49678'][j],800+210*i,365-65*j,['VBAT GND','VBAT GND','3V3 GND'][j])
json.dump(parts,open('parts','w'))
head=open('test.js').read().split("let r=")[0]
open('head','w').write(head)
open('place.js','w').write(head+'let ps='+json.dumps(parts)+""",r={};
for(let [designator,[name,x,y]] of Object.entries(ps)){
 let a=await eda.sch_SourcePrimitiveComponent.get({...ctx,designator});
 if(!a.ok||!a.value?.primitiveId)a=await eda.sch_SourcePrimitiveComponent.add({...ctx,libraryUuid:'project',name,x,y,designator,rotation:0,mirror:false});
 if(!a.ok){r[designator]=a;continue}
 let primitiveId=a.value.primitiveId; r[designator]=(await eda.sch_SourcePin.getGeometry({...ctx,primitiveId})).value}
return [r,await eda.sch_SourceDocument.waitForPersistReady({projectId:p.uuid})]""")


