import json,collections,sys
v=json.load(open(sys.argv[1]+'.out'))
def find(v):
 if type(v)==list:
  for a in v:find(a)
 if isinstance(v,dict) and 'violations' in v:
  print(collections.Counter(t['ruleName']for t in v['violations']))
  for t in v['violations']:
   if t['ruleName']!='Common' and 'connect' not in t['ruleName'].lower() and 'rat' not in t['ruleName'].lower():print(t['ruleName'],t['position'],t['obj1Type'],t.get('obj2Type',t['errorType']),t.get('minDistance'))
find(v)


