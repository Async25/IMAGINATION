from cli import *
def f(k):
 v=cli('doc','format','--class-name',k);pathlib.Path(k+'.json').write_text(json.dumps(v,ensure_ascii=False));print(k,str(v)[:135])
list(concurrent.futures.ThreadPoolExecutor(5).map(f,'TSchPin TSchAttr TSchRect TPcbPad TPcbPoly TDocHead TMDevice TMSymbol TMFootprint'.split()))
