"""Inspect triangular geometry and write a Y-up GLB, optionally with damped motion."""
import argparse,json,struct
from pathlib import Path
from lite import load,unit,np

def normals(v,f):
    a,b,c=v[f].transpose(1,0,2)
    face=np.cross(b-a,c-a)
    n=np.zeros_like(v)
    for col in f.T:
        np.add.at(n,col,face)
    return unit(n),face

def audit(v,f):
    n,face=normals(v,f)
    edges=np.vstack((f[:,[0,1]],f[:,[1,2]],f[:,[2,0]])).astype(np.int64)
    a,b=edges.T
    codes=np.minimum(a,b)*len(v)+np.maximum(a,b)
    _,idx,count=np.unique(codes,return_inverse=True,return_counts=True)
    winding=np.bincount(idx.ravel(),weights=np.sign(b-a))
    r=dict(vertices=len(v),triangles=len(f),boundary=int(sum(count==1)),
           nonmanifold_edges=int(sum(count>2)),winding_errors=int(sum((count==2)&(winding!=0))),
           degenerate=int(sum(np.linalg.norm(face,axis=1)<1e-14)),
           unused=int(len(v)-len(np.unique(f))),zero_normals=int(sum(np.linalg.norm(n,axis=1)<.1)),
           signed_volume=float(np.sum(v[f[:,0]]*face)/6))
    return r

def y_up(v):
    return np.column_stack((v[:,0],v[:,2],-v[:,1]))

def write(path,v,f,animated):
    data=bytearray()
    doc={'asset':{'version':'2.0','generator':'Forma CPU'},'scene':0,'scenes':[{'nodes':[0]}],
         'nodes':[{'mesh':0}],'accessors':[],'bufferViews':[],
         'materials':[{'name':'Matte study','pbrMetallicRoughness':dict(baseColorFactor=[.42,.5,.57,1],metallicFactor=0,roughnessFactor=.78)}]}
    def add(arr,kind='VEC3',indices=False,bounds=False):
        x=np.ascontiguousarray(arr,dtype='<u4' if indices else '<f4')
        entry=dict(bufferView=len(doc['bufferViews']),componentType=5125 if indices else 5126,count=len(x),type=kind)
        if bounds:
            entry.update(min=np.atleast_1d(x.min(axis=0)).tolist(),max=np.atleast_1d(x.max(axis=0)).tolist())
        doc['bufferViews'].append(dict(buffer=0,byteOffset=len(data),byteLength=x.nbytes))
        if indices or kind=='VEC3':
            doc['bufferViews'][-1]['target']=34963 if indices else 34962
        data.extend(x.tobytes())
        doc['accessors'].append(entry)
        return len(doc['accessors'])-1
    n,face=normals(v,f)
    prim=dict(attributes=dict(POSITION=add(y_up(v),bounds=True),NORMAL=add(y_up(n))),
              indices=add(f.ravel(),'SCALAR',True),material=0)
    mesh={'primitives':[prim]}
    doc['meshes']=[mesh]
    if animated:
        # Restrict this illustrative deformation to the built-in standing template.
        x,y,z=v.T
        mask=np.clip((-y-.098)/.172,0,1)
        mask=mask**2*(3-2*mask)*np.exp(-((z-.42)/.135)**4)
        if mask.max()<.5:
            raise ValueError('Motion requires the default torso coordinate frame')
        dv=np.zeros_like(v)
        dv[:,2]=-.009*mask
        n2,face2=normals(v+dv,f)
        if np.any(np.sum(face*face2,axis=1)<=0):
            raise ValueError('Local inversion in motion')
        prim['targets']=[dict(POSITION=add(y_up(dv),bounds=True),NORMAL=add(y_up(n2-n)))]
        mesh['weights']=[0.]
        t=np.arange(73)/30
        # Underdamped oscillator from rest position with an initial velocity.
        weights=np.exp(-3.6*t)*np.sin(13*t)
        doc['animations']=[dict(name='Damped response',samplers=[dict(input=add(t,'SCALAR',bounds=True),
             output=add(weights,'SCALAR'),interpolation='LINEAR')],channels=[dict(sampler=0,target=dict(node=0,path='weights'))])]
    doc['buffers']=[{'byteLength':len(data)}]
    j=json.dumps(doc,separators=(',',':')).encode()
    j+=b' '*(-len(j)%4)
    with path.open('xb') as out:
        out.write(struct.pack('<4sIII4s',b'glTF',2,28+len(j)+len(data),len(j),b'JSON'))
        out.write(j)
        out.write(struct.pack('<I4s',len(data),b'BIN\0'))
        out.write(data)

if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('source',type=Path)
    p.add_argument('directory',type=Path)
    p.add_argument('--motion',action='store_true')
    a=p.parse_args()
    v,f=load(a.source)
    r=audit(v,f)
    a.directory.mkdir(parents=True,exist_ok=False)
    (a.directory/'audit.json').write_text(json.dumps(r,indent=2))
    print(r)
    if any(r[k] for k in ['boundary','nonmanifold_edges','winding_errors','degenerate','unused','zero_normals']) or r['signed_volume']<=0:
        raise SystemExit('Review audit.json before exporting a solid')
    write(a.directory/'model.glb',v,f,a.motion)
