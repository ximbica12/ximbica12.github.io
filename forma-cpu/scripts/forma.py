"""Create a study or import triangular OBJ. Run the stages sequentially."""
import argparse,sys,os,subprocess,time,json,resource
from pathlib import Path
p=argparse.ArgumentParser(description=__doc__)
p.add_argument('output',type=Path)
source=p.add_mutually_exclusive_group()
source.add_argument('--obj',type=Path)
source.add_argument('--config',type=Path)
p.add_argument('--brush',type=Path)
p.add_argument('--studio',action='store_true',help='Build offline CPU simulator for the standing template')
p.add_argument('--motion',action='store_true')
p.add_argument('--size',default=256,type=int,choices=(192,256,384,512))
a=p.parse_args()
if a.obj and (a.motion or a.studio):
    p.error('Motion is calibrated only for the included template')
a.output.mkdir(parents=True,exist_ok=False)
start=time.monotonic()
def run(tool,*args):
    subprocess.run([sys.executable,'-B',str(Path(__file__).with_name(tool+'.py')),*map(str,args)],
                   check=True,env=dict(os.environ,OPENBLAS_NUM_THREADS='1',OMP_NUM_THREADS='1'))
if a.obj:
    mesh=a.obj
else:
    run('torso',a.output/'source',*(['--config',a.config] if a.config else []))
    mesh=a.output/'source/study.obj'
run('lite',mesh,a.output/'views','--size',a.size,*(['--brush',a.brush] if a.brush else []))
if a.brush:
    mesh=a.output/'views/edited.obj'
run('pack',mesh,a.output/'delivery',*(['--motion'] if a.motion else []))
if a.studio:
    customized=a.brush or (a.config and set(json.loads(a.config.read_text()))-{'levels','around'})
    run('studio',mesh,a.output/'delivery/studio.html',*(['--full'] if customized else []))
r=dict(seconds=time.monotonic()-start,peak_child_MiB_Linux=resource.getrusage(resource.RUSAGE_CHILDREN).ru_maxrss/1024)
(a.output/'performance.json').write_text(json.dumps(r,indent=2))
print(r)
