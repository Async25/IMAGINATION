from cli import *
from collections import Counter
import re
for f in [*pathlib.Path('snapshot').rglob('*.esch2'),*pathlib.Path('snapshot').rglob('*.epcb2')]:
 t=f.read_bytes().decode()
 begin=t.rindex('{"type":"DOCHEAD"',0,t.index('"title":"CONN-TH_XT30PW-F-1"'))
 end=t.index('{"type":"DOCHEAD"',begin+10)
 ft=t[begin:end]
 print([l[:120]for l in ft.splitlines()if '"type":"PAD"'in l])
 def fix(m):
  v=json.loads(m[1])
  d=70.866 if int(v['num'])<=2 else 43.307
  v['hole'].update(width=d,height=d)
  return '||'+json.dumps(v,ensure_ascii=False,separators=(',',':'))+'|'
 q,n=re.subn(r'(?m)(?<=\})\|\|(\{[^\n]+?"hole":\{[^\n]+\})\|$',fix,ft)
 assert n==4
 z=pathlib.Path('xt-footprint');z.write_bytes(q.encode())
 assert cli('format','validate','--file',str(z))['ok']
 final=t[:begin]+q+t[end:]
 z.write_bytes(final.encode())
 def count(a):
  r=cli('format','validate','--file',str(a))
  return Counter((p['code'],p.get('field'))for p in r['problems'])
 assert count(z)==count(f)
 (pathlib.Path('../Project')/f.relative_to('snapshot')).write_bytes(final.encode())
