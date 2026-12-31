"""Parametric adult torso study. Metres, Z up, facing -Y."""
import argparse,json
from pathlib import Path
import numpy as np
from scipy.interpolate import PchipInterpolator

# height, half-width, sagittal radius, sagittal offset
DEFAULT=dict(sections=[[0,.176,.118,.012],[.055,.183,.123,.012],
 [.14,.158,.111,.008],[.21,.133,.096,.006],[.27,.137,.101,.003],
 [.345,.159,.115,0],[.425,.174,.123,0],[.501,.18,.112,.005],
 [.555,.205,.101,.009],[.588,.199,.091,.012],[.611,.162,.079,.018],
 [.641,.082,.064,.021],[.663,.058,.058,.018],[.697,.055,.054,.008]],
 projection=.197,center=.399,spacing=.106,width=.112,height=.143,
 drop=.046,spread=.028,around=160,levels=145)

def blend(a,b,k):
    return np.minimum(a,b)-np.maximum(k-np.abs(a-b),0)**2/(4*k)

def field(x,y,z,c,profile):
    # Approximate signed distances, in metres. The cut planes close both ends.
    A=np.abs(x)
    rx,ry,cy=profile(np.clip(z,profile.x[0],profile.x[-1])).T

    def gauss(u): return np.exp(-u*u)
    front=np.clip(-y/.07,0,1)
    back=np.clip(y/.07,0,1)
    bulge=.012*gauss((z-.126)/.077)*gauss(x/.08)
    bulge-=.005*gauss((z-.144)/.008)*gauss(x/.006)
    bulge-=.004*gauss((z-.596)/.019)*gauss(x/.024)
    bulge+=.0045*gauss((z-.588-.08*A)/.010)*gauss((A-.098)/.082)
    bulge+=.004*gauss((A-.04-.38*(.69-z))/.013)*gauss((z-.654)/.046)
    bulge+=.004*gauss((A-.051)/.043)*gauss((z-.218)/.082)
    bulge-=.002*gauss(x/.011)*gauss((z-.205)/.085)
    bulge+=.005*gauss((A-.112)/.044)*gauss((z-.093-.53*(A-.082))/.021)
    bulge-=.003*gauss((z-.569-.14*A)/.017)*gauss((A-.106)/.073)
    bulge+=.006*gauss((A-.124)/.056)*gauss((z-.308)/.048)
    rear=.009*gauss(x/.02)*gauss((z-.39)/.27)
    rear-=.007*gauss((A-.087)/.054)*gauss((z-.498)/.083)
    base=(np.sqrt((x/rx)**2+((y-cy+front*bulge+back*rear)/ry)**2)-1)*.107
    # Rounded deltoid caps.
    shoulder=(np.sqrt(((A-.169)/.046)**2+((y-.008)/.082)**2+((z-.543)/.065)**2)-1)*.057
    body=blend(base,shoulder,.044)
    # Short, oblique upper-arm sections with a planar end.
    axis=.41*(A-.195)-.912*(z-.55)
    across=.912*(A-.195)+.41*(z-.55)
    taper=.071-.014*np.clip(axis/.20,0,1)
    arm=np.sqrt(across**2+((y-.008)*.94)**2+np.minimum(axis,0)**2)-taper
    arm=np.maximum(arm,axis-.197)
    body=blend(body,arm,.034)
    # Tilt root toward the rib cage above the lower pole.
    d=c['center']-c['drop']
    h=z-d
    upper=np.maximum(h,0)
    w=c['width']
    r=c['height']
    depth=.59*c['projection']
    anchor=.107+c['projection']-depth
    mid=c['spacing']+c['spread']*.39
    radius=w*(1-.22*np.clip(upper/r,0,1)**2)
    q=(A-mid+.072*h)/radius
    vertical=h/np.where(h>0,r*1.35,r*.90)
    sag=(y+anchor-.44*upper**2/r-.13*h)/depth
    mass=(np.sqrt(q*q+vertical*vertical+sag*sag)-1)*w
    # Broad transition superiorly, tighter under the fold.
    join=.021+.068*np.clip(.45+h/.138,0,1)
    out=blend(body,mass,join)
    return np.maximum(out,np.maximum(profile.x[0]-z,z-profile.x[-1]))

def surface(grid,origin,step):
    # Surface nets: average the zero crossings in each active cell.
    shape=np.array(grid.shape)
    offsets=np.array([shape[1]*shape[2],shape[2],1])
    flat=grid.ravel()
    active=np.zeros(grid.size,dtype=bool)
    quads=[]
    for i in range(3):
        q=np.argwhere(np.diff(grid<0,axis=i))
        p=q@offsets
        a,b=offsets[(i+1)%3],offsets[(i+2)%3]
        idx=p[:,None]+np.array([0,-a,-a-b,-b])
        outside=flat[p]>=0
        idx[outside]=idx[outside,::-1]
        active[idx]=True
        quads.append(idx)
    idx=np.flatnonzero(active)
    pos=np.column_stack(np.unravel_index(idx,shape))
    accum=np.zeros((len(idx),3))
    count=np.zeros(len(idx))
    for i in range(3):
        for a,b in [(0,0),(0,1),(1,0),(1,1)]:
            corner=np.roll([0,a,b],i)
            p=idx+corner@offsets
            start,end=flat[p],flat[p+offsets[i]]
            ok=(start<0)!=(end<0)
            accum[ok]+=corner
            accum[ok,i]+=start[ok]/(start[ok]-end[ok])
            count[ok]+=1
    v=origin+step*(pos+accum/count[:,None])
    quads=np.searchsorted(idx,np.vstack(quads))
    # Relax the quad network before triangulation, avoiding a diagonal bias.
    u=quads.ravel()
    adj=np.roll(quads,1,axis=1).ravel()
    degree=np.bincount(u)
    for _ in range(4):
        avg=np.column_stack([np.bincount(u,v[adj,k])/degree for k in range(3)])
        v+=.46*(avg-v)
    f=np.vstack((quads[:,[0,1,2]],quads[:,[0,2,3]]))
    return v,f

def build(cfg):
    s=np.asarray(cfg['sections'],float)
    if s.ndim!=2 or s.shape[1]!=4 or np.any(s[:,1:3]<=0):
        raise ValueError('Expected height, half-width, depth radius, offset')
    profile=PchipInterpolator(s[:,0],s[:,1:])
    for k in ('width','height','spacing','projection'):
        if not .005<cfg[k]<.35:
            raise ValueError(k)
    if cfg['spacing']+.39*cfg['spread'] < cfg['width']+.001:
        raise ValueError('Increase spacing or reduce width to keep the two lobes distinct')
    step=max(.0049,min(.009, .81/min(cfg['around'],cfg['levels'])))
    origin=np.array([-.32,-.43,-.0237])
    half=int(np.ceil(.38/step))
    origin[0]=-half*step
    x=np.arange(-half,half+1,dtype=np.float32)[:,None]*step
    y=np.arange(-.43,.235,step,dtype=np.float32)[None,:]
    z=np.arange(origin[2],.8,step)
    grid=np.empty((x.size,y.size,z.size),np.float32)
    for i,h in enumerate(z):
        grid[:,:,i]=field(x,y,h,cfg,profile)
    if not np.isfinite(grid).all() or any((np.take(grid,[0,-1],axis=k)<=0).any() for k in range(3)):
        raise ValueError('Shape exceeds sampling volume or invalid field')
    return surface(grid,origin,step)

if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('directory',type=Path)
    p.add_argument('--config',type=Path)
    args=p.parse_args()
    options=json.loads(args.config.read_text()) if args.config else {}
    if set(options)-set(DEFAULT):
        p.error('Unknown parameter')
    cfg={**DEFAULT,**options}
    v,f=build(cfg)
    args.directory.mkdir(parents=True,exist_ok=False)
    (args.directory/'design.json').write_text(json.dumps(cfg,indent=2))
    with (args.directory/'study.obj').open('x') as out:
        np.savetxt(out,v,fmt='v %.9g %.9g %.9g')
        np.savetxt(out,f+1,fmt='f %d %d %d')
