import pathlib,zipfile,shutil,csv,json
root=pathlib.Path('..').resolve()
with open('../Dual-CPL',encoding='utf16') as f,open('../Dual-CPL.csv','w',encoding='utf-8-sig',newline='')as o:
 a=list(csv.reader(f,delimiter='\t'));a=[r for r in a if r];print(len(a));assert len(a)==21
 csv.writer(o).writerows(a)
shutil.copyfile('../Dual-Gerber','../Dual-Gerber.zip')
assert not json.load(open('erc.out'))[0]
r=json.load(open('drc.out'))
assert not r[0]['items'] and r[1]['state']=='passed'
for path in ['Dual-Gerber.zip','Dual-BOM.xlsx','TMC2209-Dual.epro2']:
 z=zipfile.ZipFile(root/path);assert z.testzip()==None
with zipfile.ZipFile(root.parent/'TMC2209-Dual-RevA.zip','w',zipfile.ZIP_DEFLATED) as z:
 for f in list(root.glob('*.*'))+list((root/'Project').rglob('*')):
  if f.is_file():z.write(f,f.relative_to(root).as_posix())
z=zipfile.ZipFile(root.parent/'TMC2209-Dual-RevA.zip')
print(z.namelist());assert z.testzip()==None
