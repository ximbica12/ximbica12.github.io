"""Small standalone CPU cloth benchmark for Physika 0.5.0. SI units, Z up."""
from pathlib import Path
import json, sys, time
import numpy as np
import physika as pk

def test(folder):
    folder.mkdir(parents=True,exist_ok=False)
    n=9
    points=[(i*.035,j*.035,1.) for j in range(n) for i in range(n)]
    triangles=[]
    for j in range(n-1):
        for i in range(n-1):
            k=i+n*j
            triangles.extend([(k,k+1,k+n),(k+1,k+n+1,k+n)])
    report=[]
    for name,wind in [('still',(0.,0.,0.)),('wind',(1.,1.,3.))]:
        scene=pk.Scene(fps=30)
        mesh=scene.mesh('Panel',points,triangles)
        scene.cloth(mesh,material='cotton',pins=list(range(n)),wind=wind)
        t=time.monotonic()
        path=str(folder/(name+'.vsim'))
        scene.bake(path,frames=31,threads=2)
        take=pk.Take(path)
        heights=[]
        pin_error=0.
        for frame in range(31):
            _,xyz,_=list(take.surfaces(frame))[0]
            v=np.asarray(xyz).reshape((-1,3))
            if not np.isfinite(v).all(): raise ValueError('Nonfinite vertices')
            pin_error=max(pin_error,float(np.linalg.norm(v[:n]-points[:n],axis=1).max()))
            heights.append(float(v[-n:,2].mean()))
        if pin_error>.001 or (name=='still' and min(heights)>.99) or (name=='wind' and max(heights)<1.01): raise ValueError('Check pins or gravity')
        report.append(dict(trial=name,wind=wind,pin_error_m=pin_error,free_edge_z_m=heights,elapsed_s=time.monotonic()-t))
    (folder/'cloth.json').write_text(json.dumps(report,indent=2))
    print([round(r['free_edge_z_m'][-1],5) for r in report])

if __name__=='__main__': test(Path(sys.argv[1]))
