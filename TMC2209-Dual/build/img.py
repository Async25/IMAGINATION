import base64,json,sys
for n in sys.argv[1:]:open(n+'.png','wb').write(base64.b64decode(json.load(open(n+'.out'))[-1]))
