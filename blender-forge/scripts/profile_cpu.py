"""Read local resource hints. Optional HTTPS GET only for the published skill."""
from pathlib import Path
import json, shutil, sys, os, subprocess

def read(path):
    try:
        return Path(path).read_text().strip()
    except OSError:
        return None

info={'logical_cpu':os.cpu_count(),'free_disk_GiB':round(shutil.disk_usage('.').free/2**30,2),
      'network':'untested','device':'CPU'}
if hasattr(os,'sched_getaffinity'):
    info['affinity']=len(os.sched_getaffinity(0))
for k in ('cpu.max','memory.max','memory.current'):
    info[k]=read('/sys/fs/cgroup/'+k)
info['system_MemAvailable']=next((l.split(':')[1].strip() for l in
    (read('/proc/meminfo') or '').splitlines() if l.startswith('MemAvailable:')),None)
exe=shutil.which(os.path.expanduser(os.environ.get('BLENDER_BIN','blender')))
if exe:
    try:
        p=subprocess.run([exe,'--version'],capture_output=True,text=True,timeout=15)
        info['blender']=p.stdout.splitlines()[0] if p.returncode==0 and p.stdout else 'version failed'
    except (OSError,subprocess.TimeoutExpired):
        info['blender']='unavailable'
else:
    info['blender']='missing from PATH'
if '--github' in sys.argv:
    import urllib.request
    class NoRedirect(urllib.request.HTTPRedirectHandler):
        def redirect_request(self,*args):
            return None
    url='https://raw.githubusercontent.com/ximbica12/ximbica12.github.io/muse-blender-forge/blender-forge/SKILL.md'
    try:
        with urllib.request.build_opener(NoRedirect).open(url,timeout=6) as response:
            info['network']='skill reachable' if b'name: blender-forge' in response.read(512) else 'unexpected response'
    except OSError as exc:
        info['network']=type(exc).__name__+' '+str(getattr(exc,'code',''))
print(json.dumps(info,indent=2))
