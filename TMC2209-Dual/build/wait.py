from cli import *
import time
for i in range(25):
 r=cli('invoke','--session',open('sid').read(),'--code-file','ready.js')
 if r and r.get('data'):print(r['friendlyName']);break
 time.sleep(.4)
else:raise Exception('not ready')
