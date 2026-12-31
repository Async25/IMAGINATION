import numpy as np,scipy.ndimage as ndi,io,math,json,csv
from PIL import Image
exec(open('gerber.py').read().split('for k,s in')[0])
D=json.loads(json.load(open('erc.out'))[1])
parts=json.load(open('parts'))
nets={i['props']['Designator']:i['pinInfoMap'] for i in D['components'].values()}
probe={r[1]:r for r in json.loads(f.read('FlyingProbeTesting.json'))['pins']['rows']}
assert set(parts)==set(nets) and len(nets)==20
def drill(typ):
 txt=f.read('Drill_'+typ+'_Through.DRL').decode();ds=dict(re.findall(r'(T\d+)C([.0-9]+)',txt));out=[]
 for l in txt.splitlines():
  if l in ds:d=float(ds[l])
  if l.startswith('X'):out.append((*map(float,l[1:].split('Y')),d))
 return out
dr=drill('PTH')
holes=drill('NPTH')
assert sorted(holes)==[(x,y,3.2004) for x in [3.5,56.5]for y in [3.5,38.5]]
print(len(dr),len(holes))
def raster(k):
 body=layer('.G'+k+'L','#fff','#000')
 svg=f'<svg xmlns="http://www.w3.org/2000/svg" width="4800" height="3360" viewBox="0 0 60 42"><rect width="60" height="42" fill="black"/><g stroke-linecap="round" stroke-linejoin="round">{body}</g></svg>'
 a=np.array(Image.open(io.BytesIO(resvg_py.svg_to_bytes(svg_string=svg))))[:,:,0]>127
 v,n=ndi.label(a)
 print(k,n)
 return v
ts,bs=map(raster,'TB')
par={}
def root(x):
 if x not in par:par[x]=x
 while par[x]!=x:x=par[x]
 return x
def key(l,x,y):
 v=(ts if l==1 else bs)[round(y*80),round(x*80)]
 assert v,(l,x,y)
 return (l,v)
for x,y,r in dr:par[root(key(1,x,y))]=root(key(2,x,y))
nn={};rows=[]
for d,x,y,r,v in json.load(open('pads.out')):
 assert len(v)==len(parts[d][3])
 for p in sorted(v,key=lambda p:int(p['padNumber'])):
  n=p['padNumber'];net=p['net'];a,b=xy=[round(p[q]*.0254,4)for q in ['x','y']]
  assert net==nets[d][n]['net']==parts[d][3][int(n)-1].replace('-',''),(d,n,net)
  rs=probe[d+'_'+n];assert not net or rs[6]==net
  if d in ('U1','U2'):
   assert abs(p['x']-(x+100*((int(n)-1 if int(n)<9 else 16-int(n))-3.5)))<.01
   assert p['y']==y+(-250 if int(n)<9 else 250)
   assert nets[d][n]['name']=='EN MS1 MS2 PDN UART CLK STEP DIR GND VIO MB2 MB1 MA1 MA2 GND VM'.split()[int(n)-1]
  if p['layer']==12:
   assert min(math.dist((a,b,p['hole'][1]*.0254),h)for h in dr)<.004
  keynet=net or d+'.'+n
  nn.setdefault(keynet,set()).add(root(key(2 if p['layer']==2 else 1,a,b)))
  rows.append([d,n,nets[d][n]['name'],net or 'NC',a,b,round(p['hole'][1]*.0254,3) if p['layer']==12 else ''])
print('pins',len(rows),'nets incl NC',len(nn))
for k,v in nn.items():
 if len(v)!=1:print('open',k,v)
 for s,w in nn.items():
  if k<s and v&w:print('short',k,s)
assert all(len(v)==1 for v in nn.values()) and len(set.union(*nn.values()))==len(nn)
with open('../Dual-Pinout.csv','w',newline='',encoding='utf-8-sig')as h:
 w=csv.writer(h);w.writerow(['位号','脚号','符号脚名','网络','X/mm','Y/mm','孔径/mm']);w.writerows(rows)
print('PASS')
