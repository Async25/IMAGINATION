from cli import *
from collections import Counter
for f in [*pathlib.Path('../Project').rglob('*.esch2'),*pathlib.Path('../Project').rglob('*.epcb2')]:
 r=cli('format','validate','--file',str(f))
 print(Counter((a.get('type'),a.get('field'),str(a.get('value'))[:40])for a in r['problems']))
 for l in f.read_text().split('\n'):
  if '||' not in l and l:print('other',l[:60])
  if '"type":"META"' in l and 'XT30PW-F' in l:print(l[:160])

