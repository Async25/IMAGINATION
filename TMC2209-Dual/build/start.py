from cli import *
import shutil
file=pathlib.Path('../Project/TMC2209-Dual.eprj3').resolve()
if 'seed' in sys.argv:
 assert cli('format','validate','--file','lib.esch2')['ok']
 shutil.copyfile('lib.esch2',file.parent/'sch/Schematic1/P1.esch2')
r=cli('open','--mode','half_offline','--path',file.as_posix());print(r);open('sid','w').write(r['sessionId'])
