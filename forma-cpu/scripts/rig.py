"""Read the five primitives of the bundled SlimeCodex rig in its bind pose."""
from pathlib import Path
import hashlib, json, struct
import numpy as np

def read_rig():
    root=Path(__file__).resolve().parent.parent/'assets'
    data=(root/'booboink.glb').read_bytes()
    if hashlib.sha256(data).hexdigest()!='b0fe1353214d7f1a55a00807244cf15e19caa01d785aca5f0c1f5d515089d5bf':
        raise ValueError('Unexpected rig version')
    size=struct.unpack_from('<I',data,12)[0]
    doc=json.loads(data[20:20+size])
    def array(index):
        a=doc['accessors'][index]
        view=doc['bufferViews'][a['bufferView']]
        dtype={5121:'u1',5123:'<u2',5125:'<u4',5126:'<f4'}[a['componentType']]
        return np.frombuffer(data,dtype=dtype,count=a['count']*{'SCALAR':1,'VEC3':3,'VEC4':4}[a['type']],offset=28+size+view.get('byteOffset',0)+a.get('byteOffset',0)).reshape(a['count'],-1)
    names=[doc['nodes'][i]['name'] for i in doc['skins'][0]['joints']]
    xyz,faces,weights,material=[],[],[],[]
    off=0
    for mesh in doc['meshes']:
        prim=mesh['primitives'][0]
        attrs=prim['attributes']
        v=array(attrs['POSITION'])
        w=array(attrs['WEIGHTS_0'])
        j=array(attrs['JOINTS_0'])
        values=np.column_stack([(w*(j==names.index(key))).sum(axis=1) for key in ('breast_R','tip_R','breast_L','tip_L')])
        weights.append(values)
        material.append(np.full(len(v),{'body':0,'cup_left':1,'cup_right':1,'ties':2,'bands':2}[mesh['name']]))
        xyz.append(np.column_stack((v[:,0]*1.74,-v[:,2]*2.06,.335+v[:,1]*1.94)))
        faces.append(array(prim['indices']).astype(np.int32).reshape(-1,3)+off)
        off+=len(v)
    return np.vstack(xyz),np.vstack(faces),np.vstack(weights),np.concatenate(material),(root/'Booboink-MIT.txt').read_text()
