"""Bundle a static triangular model and local CPU viewer into one offline file."""
import base64,sys
from pathlib import Path
from lite import load
from rig import read_rig
body,tri,weights,mat,license_text=read_rig()
v,f=load(Path(sys.argv[1]))
def encode(x,dtype):
    return base64.b64encode(x.astype(dtype).tobytes()).decode()
src=Path(__file__).with_name('studio.html').read_text()
if '--full' in sys.argv[3:]:
    src=src.replace('selectRig(true);requestAnimationFrame(frame)','selectRig(false);requestAnimationFrame(frame)')
src=src.replace('@MOTION@',Path(__file__).with_name('motion.cjs').read_text())
src=src.replace('@RIG@',encode(body,'<f4')).replace('@TRI@',encode(tri,'<u4')).replace('@WEIGHTS@',encode(weights,'<f4')).replace('@MAT@',encode(mat,'u1')).replace('@CREDITS@',license_text)
with Path(sys.argv[2]).open('x',encoding='utf8') as page:
    page.write(src.replace('@POINTS@',encode(v,'<f4')).replace('@FACES@',encode(f,'<u4')))
