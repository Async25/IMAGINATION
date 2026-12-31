import json,collections
def read(s):
 d=[]
 for l in s.splitlines():
  h,v=map(json.loads,l.rstrip('|').split('||',1))
  if h['type']=='DOCHEAD':d.append([])
  d[-1].append([h,v])
 return d
seed=read(open('seed').read())
g=json.load(open('geo.out'))
if __name__=='__main__':
 for i,d in enumerate(seed):print(i,d[0][1]['docType'],collections.Counter(h['type']for h,v in d))
 print(seed[10][1],seed[1][2:5])
 for k in ['C431092','C2913282']:
  for h,v in read(g[k][2])[0]:
   if v.get('layerId')==3 or v.get('layer')==3:print(k,h['type'],str(v.get('path',v))[:125])
 for typ,i in [('PAD',4),('POLY',4),('PIN',1),('RECT',1),('ATTR',1)]:
  print([a for a in seed[i]if a[0]['type']==typ][:1])
 print([a for a in seed[-1] if a[0]['type']=='COMPONENT'][:2])
