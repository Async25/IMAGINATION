import json
ds={a['supplierId']:a for f in ['more','find','net'] for v in json.load(open(f+'.out')).values() for a in v if a.get('supplierId')}
subset={k:ds[k] for k in 'C9900017095 C431092 C2913282 C353382 C9036 C55160401 C66690 C27438 C21273 C146115 C49678 C17414 C17513 C88754 C88744 C53261170'.split()}
for k,t in subset.items():print(k,t['name'],t['footprintName'], t['description'][:65])
json.dump(subset,open('ds','w'))
open('geo.js','w').write("let r={};for(let [k,a] of Object.entries("+json.dumps({k:[t['footprintUuid'],t['libraryUuid'],t['symbolUuid']] for k,t in subset.items()})+")){try{r[k]=[await eda.lib_Footprint.getGeometry(a[0],a[1]),await eda.lib_Symbol.getDocumentSource(a[2],a[1]),await eda.lib_Footprint.getDocumentSource(a[0],a[1])]}catch(e){r[k]=String(e)}}return r")
