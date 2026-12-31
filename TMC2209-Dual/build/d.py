from cli import *
for k,v in zip(sys.argv[1:],concurrent.futures.ThreadPoolExecutor(5).map(doc,sys.argv[1:])):
 print(k,*[p['name']+('?' if not p.get('required') else '') for p in v.get('params',[])],v.get('returns',{}).get('type',''))
