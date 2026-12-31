import json,zipfile,collections
d=zipfile.ZipFile('../TMC2209-Dual.epro2').read('TMC2209-Dual.epru').decode()
cnt={}
for l in d.split('\n'):
 if '||' not in l:continue
 a,b=l[:-1].split('||',1)
 if not b:continue
 h=json.loads(a)
 if h['type']=='DOCHEAD':
  tp=json.loads(b)['docType'];cnt[tp]=collections.Counter()
 cnt[tp][h['type']]+=1
print(cnt['PCB']);print(cnt['SCH_PAGE'])
print(json.load(open('drc.out')))

