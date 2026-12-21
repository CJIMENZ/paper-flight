"""Convert the cinematic set instructions into a portable level for both clients."""
from pathlib import Path
import math, random, json
from math import sin,cos,pi
root=Path(__file__).resolve().parent.parent
rows=[]
def shape(x,y,z,w,d,h,color,kind='Cube',rot=(0,0,0),shadow=True):
    if y>1 and z>0.8: return
    rows.append([world,kind,color,*[round(a,4) for a in (x,y,z,w,d,h,*rot)]])
exec((root/'Tools/worlds.py').read_text())
(root/'Content/route.csv').write_text(''.join(','.join(map(str,r))+'\n' for r in rows))
(root/'Web/route.js').write_text('const route='+json.dumps(rows,separators=(',',':'))+';\n')
print(len(rows))
