from lib import *
from copy import deepcopy as cp
from uuid import uuid4
import pathlib,subprocess
def uid():return uuid4().hex[:16]
def item(d,t):return next(cp(v) for h,v in d if h['type']==t)
def add(d,t,v,i=None):d.append([dict(type=t,id=i or uid(),ticket=len(d)+1),v])
ds=json.load(open('ds'))
def meta(d,t,name):
 d=cp(d)
 d[0][1]['uuid']=uid()
 d[0][0]['ticket']=len(d)+5
 d.insert(1,[dict(type='META',id='META',ticket=len(d)+4),dict(title=name,description='',tags=[],source='')])
 if t=='SYMBOL':d[1][1]['docType']=2
 for i,(h,v) in enumerate(d[1:]):h['ticket']=i+1
 return d
def mod():
 s=cp(seed[1][:4]);p='TMC2209-StepStick.1'
 s[3][0]['id']=p;s[3][1]=dict(title=p,BBOX=[-50,-80,50,80])
 for k,v in [('Symbol',p[:-2]),('Designator','U?'),('Footprint','StepStick-16')]:add(s,'ATTR',dict(item(seed[1],'ATTR'),key=k,value=v,partId=p))
 add(s,'RECT',dict(item(seed[1],'RECT'),partId=p,dotX1=-50,dotY1=-80,dotX2=50,dotY2=80))
 f=[cp(a)for a in seed[4] if a[0]['type']in ('DOCHEAD','META','LAYER','ACTIVE_LAYER','CANVAS','ATTR')]
 for h,v in f:
  if v.get('key')=='Footprint':v['value']='StepStick-16'
 for i,n in enumerate('EN MS1 MS2 PDN UART CLK STEP DIR GND VIO MB2 MB1 MA1 MA2 GND VM'.split(),1):
  a=1 if i<=8 else -1;b=(i-1 if i<=8 else 16-i)
  y=b*20-70;pid=uid()
  add(s,'PIN',dict(item(seed[1],'PIN'),partId=p,x=70*a,y=y,length=20,rotation=180 if a==1 else 0),pid)
  for k,v,x,Y,al in [('Pin Name',n,45,y-4,'RIGHT' if a==1 else 'LEFT'),('Pin Number',str(i),60,y+1,'CENTER'),('Pin Type','Undefined',70,y,'LEFT')]:
   add(s,'ATTR',dict(item(seed[1],'ATTR'),partId=p,parentId=pid,key=k,value=v,x=x*a,y=Y,align=al+'_BOTTOM',valueVisible=k!='Pin Type',fontSize=10))
  pad=dict(item(seed[4],'PAD'),num=str(i),centerX=a*250,centerY=b*100-350,defaultPad=dict(padType='RECT' if i==1 else 'ELLIPSE',width=68,height=68),hole=dict(holeType='ROUND',width=43.307,height=43.307))
  if i==1:pad['defaultPad']['radius']=0
  add(f,'PAD',pad)
 for path in [[-310,-405,'L',260,-405,310,-355,310,405,-310,405,-310,-405],[185,-390,'L',185,-310,220,-310]]:
  add(f,'POLY',dict(item(seed[4],'POLY'),path=path,width=6))
 return s[:1]+s[2:],f[:1]+f[2:]
S=[];F=[];D=[];names={};fps={}
for k in 'MOD C431092 C2913282 C21273 C9036 C66690 C353382 C49678 C88754 C17414 C17513'.split():
 if k=='MOD':
  s,f=mod();sn='TMC2209-StepStick';fn='StepStick-16';dn=sn;att={'Manufacturer Part':sn,'Designator':'U?','Name':'TMC2209','Add into BOM':'yes','Convert to PCB':'yes'}
 else:
  a=ds[k];s,f=[read(t)[0]for t in g[k][1:]];sn=a['symbolName'];fn=a['footprintName'];dn=a['name'];att=a['otherProperty']
  if k=='C431092':s=read(g['C2913282'][1].replace('XT30PW-F','XT30PW-M'))[0]
  if k=='C21273':
   fn='XH2.54-4AW-P2.54';dn='XH2.54-4AW';att['Manufacturer Part']=dn;att['Name']=dn
   for t in list(att):
    if t.startswith(('Supplier','Manufacturer','LCSC','Datasheet','JLCPCB','3D','Pitch'))and t!='Manufacturer Part':del att[t]
   for h,v in f:
    if h['type']=='PAD':v['centerX']=100*(int(v['num'])-2.5)
    if v.get('key')=='Footprint':v['value']=fn
  if k=='C88754':att['Name']='100uF / 35V'
  if k=='C66690':att['Name']='ADDR 2x2'
  if k=='C9036':att['Name']='IDC 2x5'
  if k=='C2913282':att['Name']='XT30PW-F'
  for h,v in s:
   if v.get('key')=='Pin Type':v['value']='Undefined'
 s=meta(s,'SYMBOL',sn);S.append(s)
 if fn not in fps:fps[fn]=meta(f,'FOOTPRINT',fn);F.append(fps[fn])
 f=fps[fn]
 for t,n,o in [('Symbol',sn,s),('Footprint',fn,f)]:
  att[t]=o[0][1]['uuid'];att[t+'Name']=json.dumps(dict(name=n,uuid=att[t],source=''))
 d=meta(cp(seed[10][:1]),'DEVICE',dn);d[1][1]=dict(title=dn,tags=[],source='',images=[],attributes=att)
 D.append(d);names[k]=dn
page=seed[-1][:next(i for i,(h,v)in enumerate(seed[-1])if h.get('id')=='8762ab272b16433a')]
def dump(z):return json.dumps(z,ensure_ascii=False,separators=(',',':'))
out=''.join(dump(h)+'||'+dump(v)+'|\n' for d in [seed[0],*S,*F,seed[7],*D,seed[11],page]for h,v in d)
pathlib.Path('lib.esch2').write_bytes(out.encode())
json.dump(names,open('names','w'))
r=json.loads(subprocess.run(['E:/EDA/lceda-pro/lceda-pro.exe','format','validate','--file','lib.esch2'],capture_output=True).stdout.decode())
print(r['ok'],str(r)[:1000])

print(str({k:v for k,v in r['value'].items() if k!='docs'})[:1500])


