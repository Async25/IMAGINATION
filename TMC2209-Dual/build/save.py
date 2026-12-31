import json,base64,sys,zipfile,pathlib
for n in sys.argv[1:]:
 for r in json.load(open(n+'.out')):
  if not r:
   print('no data');continue
  name,size,b=r; data=base64.b64decode(b);assert len(data)==size
  f=pathlib.Path('..')/pathlib.Path(name).name;f.write_bytes(data);print(f,size)
  if zipfile.is_zipfile(f):print(zipfile.ZipFile(f).namelist()[:28])
