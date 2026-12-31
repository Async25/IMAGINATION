import sys,zipfile,re,warnings
sys.path.insert(0,'libtools')
import gerbonara as g, resvg_py
warnings.simplefilter('ignore')
f=zipfile.ZipFile('../Dual-Gerber')
def layer(k,color,bg):
 file=next(n for n in f.namelist() if n.endswith(k))
 a=g.GerberFile.from_string(f.read(file).decode())
 return ''.join(map(str,a.svg_objects(fg=color,bg=bg)))
for k,s in [('T','Top'),('B','Bottom')]:
 body='<rect width="60" height="42" fill="#063436"/>'
 body+=layer('.G'+k+'L','#115151','#063436')
 body+=layer('.G'+k+'S','#efc277','#115151')
 body+=layer('.G'+k+'O','#fffde7','#115151')
 for typ in ('PTH','NPTH'):
  t=f.read('Drill_'+typ+'_Through.DRL').decode()
  ds=dict(re.findall(r'(T\d+)C([.0-9]+)',t))
  for l in t.splitlines():
   if l in ds:r=float(ds[l])/2
   if l.startswith('X'):
    x,y=l[1:].split('Y')
    body+=f'<circle cx="{x}" cy="{y}" r="{r}" fill="#10141a"/>'
 trans='translate(0,42) scale(1,-1)' if k=='T' else 'translate(60,42) scale(-1,-1)'
 svg=f'<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="840" viewBox="0 0 60 42"><g transform="{trans}" stroke-linecap="round" stroke-linejoin="round">{body}</g></svg>'
 open(s+'.svg','w').write(svg)
 for width,name in [(1080,s),(2400,'../Dual-'+s)]:
  open(name+'.png','wb').write(resvg_py.svg_to_bytes(svg_string=svg,width=width))

