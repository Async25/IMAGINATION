from cli import *
import shutil
for f in [*pathlib.Path('../Project').rglob('*.epcb2'),*pathlib.Path('../Project').rglob('*.esch2')]:
 r=cli('format','validate','--file',str(f))
 a=f.read_bytes().decode().split('\n')
 for p in r['problems']:
  if 'fileLine' not in p:continue
  i=p['fileLine']-1
  if p.get('code')=='REF_DANGLING' and p.get('type')=='POURED':
   assert any(l.startswith('{"type":"POUR",') and p['value'] in l and l.endswith('|||') for l in a)
   a[i]=''
  if p.get('type')=='TEXT' and p.get('field')=='strikeout':
   a[i]=a[i][:-2]+',"strikeout":false}|'
 z=pathlib.Path(f.name)
 z.write_bytes(('\n'.join(l for l in a if l)+'\n').encode())
 nr=cli('format','validate','--file',str(z))
 print(nr['summary']);assert nr['summary']['error']<=r['summary']['error'] and all(p.get('code')!='REF_DANGLING' for p in nr['problems'])
 shutil.copyfile(z,f)
