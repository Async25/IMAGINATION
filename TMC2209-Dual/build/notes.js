const p=await eda.dmt_Project.getCurrentProjectInfo(),b=p.data[0],ctx={projectId:p.uuid,schematicName:b.schematic.name,pageName:b.schematic.page[0].name},ec=eda.dmt_EditorControl;
let t=await ec.openDocument(b.schematic.page[0].uuid);await ec.waitForDocumentReady(t);
let r=[];for(let [x,y,s,z=13]of [
[60,782,'01    4S INPUT                 XT30 THROUGH                    TRANSIENT CLAMP',14],
[725,773,'TMC2209    /    DUAL AXIS',22],[725,733,'4S     •     3V3 I/O     •     1-WIRE UART     /     REV A',13],
[60,643,'02    YAW',15],[60,383,'03    PITCH',15],
[725,661,'04    CONTROL   /   IDC 10',15],[725,518,'TX via 1k     /     RX tied to PDN     /     EN active low',11],
[725,408,'05    DECOUPLING      /      YAW                         PITCH',13],
[60,161,'ADDRESS     /     MS2 : MS1',14],[60,128,'JP1  YAW   00       •       JP2  PITCH   01',12],[60,99,'1–2   MS1     /     3–4   MS2     /     CLOSED = 1',11],[60,64,'PDN = pin 4     /     pin 5 open     /     CLK grounded',11]]){
let a=await eda.sch_PrimitiveText.create(x,y,s,0,z>12?'#125572':'#34556A',undefined,z,z>12,false,false,2);r.push(!!a)}
return [r,await eda.sch_Document.save(),await eda.sch_Drc.check(true,false,true)]
