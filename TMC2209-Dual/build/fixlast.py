from cli import *
for f in [*pathlib.Path('../Project').rglob('*.epcb2'),*pathlib.Path('../Project').rglob('*.esch2')]:
 d=f.read_bytes().decode().rstrip().replace('"up,"strikeout"', '"up","strikeout"')
 if not d.endswith('|'):d+='|'
 for l in d.split('\n'):
  if l:
   h,v=l[:-1].split('||',1);json.loads(h)
   if v:json.loads(v)
 z=pathlib.Path(f.name);z.write_bytes((d+'\n').encode())
 r=cli('format','validate','--file',str(z))
 print(r['summary'])
 assert all(p.get('type') in ['LAYER','PRIMITIVE','PREFERENCE'] for p in r['problems'] if p['severity']=='error')
 f.write_bytes(z.read_bytes())
