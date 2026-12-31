import json,sys
for f in sys.argv[1:]:
 for k,ls in json.load(open(f+'.out')).items():
  print(k, ' | '.join(f"{i} {t['name']} {t.get('supplierId','')}" for i,t in enumerate(ls) if i<12 or '2209' in t['name']))
