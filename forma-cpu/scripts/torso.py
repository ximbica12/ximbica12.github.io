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
 [.641,.082,.064,.021],[.663,.058,.058,.018],[.736,.055,.054,.008]],
 projection=.178,center=.445,spacing=.092,width=.095,height=.114,
 drop=.031,spread=.027,around=160,levels=145)

def build(cfg):
    n,m=cfg['around'],cfg['levels']
    if not (32<=n<=320 and 32<=m<=320):
        raise ValueError('Use 32 to 320 samples on each axis')
    s=np.asarray(cfg['sections'],float)
    if s.shape[1]!=4 or np.any(s[:,1:3]<=0):
        raise ValueError('Expected height, half-width, depth radius, offset')
    z=np.linspace(s[0,0],s[-1,0],m)
    rx,ry,cy=PchipInterpolator(s[:,0],s[:,1:])(z).T[:,:,None]
    t=np.arange(n)[None,:]*2*np.pi/n
    x=rx*np.sin(t)
    y=cy-ry*np.cos(t)
    h=np.broadcast_to(z[:,None],x.shape).copy()
    front=np.maximum(0,np.cos(t))
    # Shape the sternum, lower ribs, abdomen and a shallow spinal groove.
    y-=.012*front**6*np.exp(-((h-.126)/.085)**2)
    y+=.009*np.maximum(0,-np.cos(t))**32
    y+=.007*front**10*np.exp(-((h-.594)/.02)**2)
    y-=.005*front**3*np.exp(-((h-.582-.070*abs(x))/.009)**2)
    for k in ('width','height','spacing','projection'):
        if not .005<cfg[k]<.35:
            raise ValueError(k)
    # Blend both sides into the same skin, keeping the back fixed.
    u=(h-cfg['center'])/cfg['height']
    weights=[]
    for sign in (-1,1):
        q=(x-sign*cfg['spacing'])/cfg['width']
        w=np.exp(-.82*(q*q+u*u)**2.0)*front**.55
        weights.append(w*((.38)+.62*(1-np.exp(-(x/.035)**2))))
    total=weights[0]+weights[1]
    x+=cfg['spread']*np.tanh(x/.036)*np.exp(-((u/.95)**4))*front**.65
    y-=cfg['projection']*total
    h-=cfg['drop']*total
    vertices=np.stack([x,y,h],axis=-1).reshape(-1,3)
    vertices=np.vstack([vertices,vertices[:n].mean(axis=0),vertices[-n:].mean(axis=0)])
    faces=[]
    for j in range(m-1):
        for i in range(n):
            a=j*n+i
            b=j*n+(i+1)%n
            faces.extend([(a,b,b+n),(a,b+n,a+n)])
    for i in range(n):
        k=(i+1)%n
        faces.append((n*m,k,i))
        faces.append((n*m+1,(m-1)*n+i,(m-1)*n+k))
    return vertices,np.asarray(faces)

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
