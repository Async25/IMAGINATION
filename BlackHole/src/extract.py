from pathlib import Path
import struct,io,sys
from PIL import Image
sys.path.insert(0,'lib')
import lz4.block
f=Path(r'D:\steam\steamapps\workshop\content\431960\3219398263\scene.pkg').open('rb')
def u():return int.from_bytes(f.read(4),'little')
def string():return f.read(u()).decode()
assert string()=='PKGV0020'
d={string():(u(),u()) for i in range(u())}
p=f.tell()
for name,(off,size) in d.items():
 if not name.endswith('.tex') or 'Acheron' in name:continue
 f.seek(p+off+67)
 w,h,compressed,length,n=struct.unpack('<5I',f.read(20))
 data=f.read(n)
 if compressed:
  mode='L' if length==w*h else 'RGBA'
  im=Image.frombytes(mode,(w,h),lz4.block.decompress(data,length))
  out='mask' if mode=='L' else 'normal'
  im.save(out+'.png')
 else:
  out='sky' if 'Black' in name else 'lake'
  Path(out+'.png').write_bytes(data)
  im=Image.open(io.BytesIO(data))
 print(out,im.mode,im.getbbox(),im.getextrema())
 im.thumbnail((896,504))
 im.save(out+'-view.png')
