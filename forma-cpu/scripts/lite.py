"""CPU-only Z-up triangular OBJ editor and six-view software renderer."""
import argparse,json,os,time
from pathlib import Path
os.environ['OPENBLAS_NUM_THREADS']='1'
import numpy as np
from PIL import Image

def load(path):
    v,f=[],[]
    with path.open(encoding='utf8') as stream:
        for line in stream:
            t=line.split('#',1)[0].split()
            if not t:
                continue
            if t[0]=='v':
                v.append(tuple(map(float,t[1:4])))
            if t[0]=='f':
                if len(t)!=4:
                    raise ValueError('Triangulate before export')
                ids=[int(x.split('/')[0]) for x in t[1:]]
                f.append(tuple(i-1 if i>0 else len(v)+i if i<0 else -1 for i in ids))
            if len(f)>250000 or len(v)>250000:
                raise ValueError('Export a lighter proxy (up to 250k vertices and triangles)')
    v=np.asarray(v,float)
    f=np.asarray(f,np.int32)
    if not f.size or not v.size or f.min()<0 or f.max()>=len(v) or v.shape[1]!=3 or not np.isfinite(v).all():
        raise ValueError('Invalid geometry')
    return v,f

def edit(v,settings):
    for op in settings:
        c,r,d=(np.asarray(op[k],float) for k in ('center','radii','delta'))
        if any(a.shape!=(3,) or not np.isfinite(a).all() for a in (c,r,d)) or (r<=0).any():
            raise ValueError('Expected three coordinates and positive radii')
        w=np.maximum(0,1-np.sum(((v-c)/r)**2,axis=1))**2
        if not w.any():
            raise ValueError('No vertices inside brush')
        v+=w[:,None]*d
    return v

def unit(a):
    return a/np.maximum(np.linalg.norm(a,axis=-1,keepdims=True),1e-15)

def render(v,f,n,angle,size):
    z=np.array([np.sin(angle),-np.cos(angle),0.])
    x=np.array([np.cos(angle),np.sin(angle),0.])
    points=v@np.stack([x,[0,0,-1],z]).T
    points[:,:2]=(points[:,:2]+.5)*(size-1)
    depth=np.full(size*size,-np.inf)
    shade=np.zeros(size*size)
    lighting=unit(-.5*x+.6*z+np.array([0,0,.7]))
    key=np.clip((n@lighting+.32)/1.32,0,1)
    fill=np.clip(n@unit(.82*x+.18*z+[0,0,.33]),0,1)
    rim=np.clip(n@unit(.48*x-.74*z+[0,0,.53]),0,1)
    highlight=np.maximum(n@unit(lighting+z),0)**24
    light=.095+.58*key+.14*fill+.41*rim+.10*highlight
    # Process small groups to bound memory even with large projected triangles.
    tri=points[f]
    lo=np.ceil(tri[:,:,:2].min(axis=1)).astype(int).clip(0,size-1)
    hi=np.floor(tri[:,:,:2].max(axis=1)).astype(int).clip(0,size-1)
    dims=np.maximum(hi-lo+1,0)
    counts=dims.prod(axis=1)
    ends=counts.cumsum()
    begin=0
    while begin<len(f):
        prev=ends[begin-1] if begin else 0
        end=max(begin+1,int(ends.searchsorted(prev+65536,side='right')))
        ids=np.repeat(np.arange(begin,end),counts[begin:end])
        begin=end
        if not len(ids):
            continue
        offset=np.arange(len(ids))+prev-ends[ids]+counts[ids]
        px=lo[ids,0]+offset%dims[ids,0]
        py=lo[ids,1]+offset//dims[ids,0]
        a,b,c=tri[ids].transpose(1,0,2)
        denom=(b[:,1]-c[:,1])*(a[:,0]-c[:,0])+(c[:,0]-b[:,0])*(a[:,1]-c[:,1])
        valid=np.abs(denom)>1e-10
        denom[~valid]=1
        u=((b[:,1]-c[:,1])*(px-c[:,0])+(c[:,0]-b[:,0])*(py-c[:,1]))/denom
        t=((c[:,1]-a[:,1])*(px-c[:,0])+(a[:,0]-c[:,0])*(py-c[:,1]))/denom
        w=1-u-t
        good=valid&(u>=-1e-8)&(t>=-1e-8)&(w>=-1e-8)
        pix=(py*size+px)[good]
        dist=(u*a[:,2]+t*b[:,2]+w*c[:,2])[good]
        np.maximum.at(depth,pix,dist)
        visible=depth[pix]==dist
        colors=light[f[ids[good][visible]]]
        weights=np.column_stack((u,t,w))[good][visible]
        shade[pix[visible]]=np.sum(colors*weights,axis=1)
    # Screen-space crevice shading at three radii, limited to visible pixels.
    mask=np.isfinite(depth)
    y0,x0=np.where(mask.reshape(size,size))
    occ=np.zeros(len(y0))
    for d in (.008,.023,.052):
        for theta in np.arange(8)*np.pi/4:
            i=np.clip(y0+round(d*size*np.sin(theta)),0,size-1)
            j=np.clip(x0+round(d*size*np.cos(theta)),0,size-1)
            dz=depth[i*size+j]-depth[mask]
            occ+=np.clip(dz/(1.6*d)-.14,0,1)*np.clip(1-dz/.21,0,1)
    shade[mask]*=np.exp(-occ*.063)
    image=np.zeros((size*size,4),np.uint8)
    image[:,:3]=(shade[:,None]**.69*np.array([230,238,247])).clip(0,255)
    image[:,3]=np.isfinite(depth)*255
    return Image.fromarray(image.reshape(size,size,4))

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('mesh',type=Path)
    p.add_argument('output',type=Path)
    p.add_argument('--brush',type=Path)
    p.add_argument('--size',type=int,choices=[192,256,384,512],default=256)
    args=p.parse_args()
    start=time.monotonic()
    v,f=load(args.mesh)
    if args.brush:
        edit(v,json.loads(args.brush.read_text()))
    lo,hi=v.min(axis=0),v.max(axis=0)
    scale=max(hi[2]-lo[2],np.linalg.norm((hi-lo)[:2]))*1.10
    if scale<=0 or not np.isfinite(scale):
        raise ValueError('Invalid size')
    args.output.mkdir(parents=True,exist_ok=False)
    if args.brush:
        with (args.output/'edited.obj').open('x') as out:
            np.savetxt(out,v,fmt='v %.9g %.9g %.9g')
            np.savetxt(out,f+1,fmt='f %d %d %d')
    v=(v-(lo+hi)/2)/scale
    a,b,c=v[f].transpose(1,0,2)
    normals=np.cross(b-a,c-a)
    n=np.zeros_like(v)
    for idx in f.T:
        np.add.at(n,idx,normals)
    n=unit(n)
    for name,degrees in [('front',0),('right',90),('left',-90),('front3qR',45),('front3qL',-45),('back',180)]:
        render(v,f,n,np.deg2rad(degrees),args.size).save(args.output/(name+'.png'))
    report=dict(vertices=len(v),triangles=len(f),minimum=lo.tolist(),maximum=hi.tolist(),seconds=time.monotonic()-start)
    (args.output/'mesh.json').write_text(json.dumps(report,indent=2))
    print(report)
if __name__=='__main__':
    main()
