"""Bundle a static triangular model and local CPU viewer into one offline file."""
import base64,sys
from pathlib import Path
from lite import load
v,f=load(Path(sys.argv[1]))
def encode(x,dtype):
    return base64.b64encode(x.astype(dtype).tobytes()).decode()
src=Path(__file__).with_name('studio.html').read_text()
src=src.replace('@MOTION@',Path(__file__).with_name('motion.cjs').read_text())
with Path(sys.argv[2]).open('x',encoding='utf8') as page:
    page.write(src.replace('@POINTS@',encode(v,'<f4')).replace('@FACES@',encode(f,'<u4')))
