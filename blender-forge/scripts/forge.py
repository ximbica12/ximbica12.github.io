"""Run one bundled Blender task at a time with an explicit CPU budget."""
import argparse, os, re, shutil, subprocess, sys
from pathlib import Path

def read(name):
    try:
        return Path(name).read_text()
    except OSError:
        return ''

def budget():
    threads=min(4,len(os.sched_getaffinity(0)) if hasattr(os,'sched_getaffinity') else os.cpu_count() or 1)
    cpu=read('/sys/fs/cgroup/cpu.max').split()
    if len(cpu)==2 and cpu[0].isdigit() and int(cpu[1])>0:
        threads=min(threads,max(1,int(cpu[0])//int(cpu[1])))
    limits=[]
    match=re.search(r'MemAvailable:\s+(\d+)',read('/proc/meminfo'))
    if match:
        limits.append(int(match[1])//1024)
    cap,used=[read('/sys/fs/cgroup/memory.'+name).strip() for name in ('max','current')]
    if cap.isdigit() and used.isdigit():
        limits.append(max(0,int(cap)-int(used))//1048576)
    return threads,min(limits,default=None)

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--blender',default=os.environ.get('BLENDER_BIN','blender'))
    p.add_argument('--allow-other-version',action='store_true')
    p.add_argument('--light',action='store_true')
    p.add_argument('task',choices=['atelier','views','lab','audit','proxy'])
    p.add_argument('args',nargs=argparse.REMAINDER)
    a=p.parse_args()
    if a.task=='views' and a.args and Path(a.args[0]).suffix.lower()=='.obj':
        rest=[x for x in a.args[2:] if x!='--torso']
        if len(a.args)<2 or rest:
            p.error('Use views input.obj new_folder. Export only the required meshes.')
        return subprocess.call([sys.executable,str(Path(__file__).with_name('lite.py')),*a.args[:2]])
    exe=shutil.which(os.path.expanduser(a.blender))
    if not exe:
        p.error('Set BLENDER_BIN to the verified Blender executable')
    version=subprocess.check_output([exe,'--version'],text=True,timeout=20).splitlines()[0]
    if not version.startswith('Blender 4.5.') and not a.allow_other_version:
        p.error(f'{version} selected. Set BLENDER_BIN to Blender 4.5 LTS or explicitly allow another version')
    threads,available=budget()
    light=a.light or available is None or available<1536
    if light:
        threads=min(2,threads)
    cmd=[exe,'-b','--factory-startup','-Y']
    if a.task in ('views','audit','proxy'):
        if len(a.args)<2 or not Path(a.args[0]).is_file() or Path(a.args[0]).suffix.lower()!='.blend':
            p.error('Expected input.blend followed by a NEW output path')
        cmd.append(str(Path(a.args.pop(0)).resolve()))
    if not a.args or Path(a.args[0]).exists():
        p.error('Provide a new output path')
    script=Path(__file__).resolve().with_name(a.task+'.py')
    cmd.extend(['-t',str(threads),'--python-exit-code','1','-P',str(script),'--',*a.args])
    print(version,'CPU threads',threads,'available MiB',available,'light',light,flush=True)
    if light and '--final' in a.args:
        print('Explicit final render requested. Monitor memory.',flush=True)
    return subprocess.call(cmd,env=dict(os.environ,FORGE_LIGHT=str(int(light))))

if __name__=='__main__':
    sys.exit(main())
