import json,subprocess,sys,pathlib,concurrent.futures
def cli(*args):
 r=subprocess.run(['E:/EDA/lceda-pro/lceda-pro.exe',*args],capture_output=True)
 v=json.loads(r.stdout.decode('utf8').strip())
 if not v['ok']:raise Exception(v)
 return v['value']
def doc(k):
 c,_,m=k.partition('.')
 p=pathlib.Path(k+'.json')
 if not p.exists():p.write_text(json.dumps(cli('doc','api','--class-name',c,*(['--method-name',m] if m else [])),ensure_ascii=False),encoding='utf8')
 return json.loads(p.read_text(encoding='utf8'))
if __name__=='__main__':
 if sys.argv[1]=='doc':
  for v in concurrent.futures.ThreadPoolExecutor(5).map(doc,sys.argv[2:]):print(v.get('signature',v))
 else:
  n=sys.argv[1]
  v=cli('invoke','--session',pathlib.Path('online').read_text().strip(),'--code-file',n+'.js','--timeout','120000')
  t=json.dumps(v,ensure_ascii=False)
  pathlib.Path(n+'.out').write_text(t,encoding='utf8')
  print(t[:int(sys.argv[2]) if len(sys.argv)>2 else 1500])

