import json
for k,(g,s,f) in json.load(open('geo.out')).items():
 if k in ('C9900017095','C55160401','C53261170'):continue
 print(k, [round(v) for v in g['bodyBBox'].values()],[(p['padNumber'],round(p['x'],1),round(p['y'],1),round(p['width']),round(p['height']))for p in g['pads']])
 if k in ('C431092','C2913282','C353382','C88754'):print(s[:900], '\n',f[:320])
