"""Fetch pinned public resources on request or read a local archive. No remote code."""
import argparse, hashlib, json, re, struct, urllib.request
from pathlib import Path
import numpy as np

B='https://raw.githubusercontent.com/SlimeCodex/Booboink/cad0cb95ab4d29d7bbd499ac45cdf587d77e9e27/'
E='https://raw.githubusercontent.com/Charleeh/ecorche/320805e06aee51e2e6f6b22533eb2a59d43f2d4d/'
files={
'booboink.glb':(B+'site/booboink.glb','b0fe1353214d7f1a55a00807244cf15e19caa01d785aca5f0c1f5d515089d5bf'),
'booty.glb':(B+'site/booty.glb','331bdae24bc79f8f23e447b67a2a7726ecbe576640bae59e0b0fb23dc3481345'),
'ecorche.glb':(E+'model/ecorche.glb','9744d3dffced835961104447d23a781ad469588289ce322d84d000e0d498326c'),
'Booboink-MIT.txt':(B+'LICENSE',None),
'ATTRIBUTION.md':(E+'ATTRIBUTION.md',None),
'CC-BY-SA-4.0.txt':(E+'LICENSES/CC-BY-SA-4.0.txt',None)}
def decode(blob):
    magic,version,size,jlen,tag=struct.unpack_from('<4sIII4s',blob)
    if (magic,version,size,tag)!=(b'glTF',2,len(blob),b'JSON'): raise ValueError('Bad GLB')
    return json.loads(blob[20:20+jlen]),memoryview(blob)[28+jlen:]

def extract(blob,out,group):
    doc,buf=decode(blob)
    scale=doc['nodes'][-1]['scale'][0]
    def array(idx):
        a=doc['accessors'][idx]
        v=doc['bufferViews'][a['bufferView']]
        offset=v.get('byteOffset',0)+a.get('byteOffset',0)
        dtype=np.dtype({5122:'<i2',5123:'<u2',5125:'<u4',5121:'u1'}[a['componentType']])
        width={'VEC3':3,'SCALAR':1}[a['type']]
        return np.ndarray((a['count'],width),dtype,buf,offset,(v.get('byteStride',width*dtype.itemsize),dtype.itemsize))
    pattern=r'sternum|manubrium|xiphoid|clavicle|scapula| rib$|costal cartilage|pectoralis|deltoid|trapezius|rectus abdominis|external oblique|latissimus dorsi|serratus anterior|thoracic vertebra'
    items=[]
    offset=1
    with (out/('torso-'+group+'.obj')).open('x') as fp:
        fp.write('# Ecorche subset, CC BY-SA 4.0. See ATTRIBUTION.md and CREDITS.md. Z up, metres.\n')
        for node in doc['nodes']:
            if 'mesh' not in node or not re.search(pattern,node['name'],re.I): continue
            if (node['extras']['layer']=='skeleton') != (group=='skeleton'): continue
            items.append(node['extras'])
            fp.write('o '+node['name'].replace(' ','_')+'\n')
            for prim in doc['meshes'][node['mesh']]['primitives']:
                xyz=array(prim['attributes']['POSITION'])*scale
                tris=array(prim['indices']).astype(np.int64).reshape(-1,3)
                assert tris.min()>=0 and tris.max()<len(xyz)
                np.savetxt(fp,np.column_stack((xyz[:,0],-xyz[:,2],xyz[:,1])),fmt='v %.5f %.5f %.5f')
                np.savetxt(fp,tris+offset,fmt='f %d %d %d')
                offset+=len(xyz)
    (out/('structures-'+group+'.json')).write_text(json.dumps(items,indent=2))
    return len(items)

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('output',type=Path)
    mode=p.add_mutually_exclusive_group(required=True)
    mode.add_argument('--local',type=Path)
    mode.add_argument('--download',action='store_true')
    a=p.parse_args()
    out=a.output
    out.mkdir(parents=True,exist_ok=False)
    inventory={}
    for name,(url,digest) in files.items():
        if a.local: data=(a.local/name).read_bytes()
        else:
            with urllib.request.urlopen(url,timeout=45) as res: data=res.read(20000001)
        sha=hashlib.sha256(data).hexdigest()
        if len(data)>20000000 or (digest and sha!=digest): raise ValueError(name)
        item=dict(url=url,bytes=len(data),sha256=sha)
        if name.endswith('.glb'):
            doc,_=decode(data)
            item.update(meshes=len(doc['meshes']),skins=len(doc.get('skins',[])),clips=len(doc.get('animations',[])))
        inventory[name]=item
        (out/name).write_bytes(data)
    count=sum(extract((out/'ecorche.glb').read_bytes(),out,g) for g in ['skeleton','muscles'])
    (out/'inventory.json').write_text(json.dumps(inventory,indent=2))
    (out/'CREDITS.md').write_text(f"""# Créditos

booboink.glb e booty.glb são cópias inalteradas de SlimeCodex/Booboink, MIT. Consulte Booboink-MIT.txt.

Écorché (https://github.com/Charleeh/ecorche), CC BY-SA 4.0. Baseado em BodyParts3D, © The Database Center for Life Science, CC BY 4.0, e Z-Anatomy de Gauthier Kervyn, CC BY-SA 4.0. Consulte ATTRIBUTION.md e CC-BY-SA-4.0.txt.

ecorche.glb é o original. torso-*.obj e structures-*.json são adaptações sob CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/). Seleção de {count} estruturas, conversão para OBJ em metros com Z vertical, sem cores ou materiais. Referência masculina de anatomia artística. Não usar para fins clínicos. URLs e revisões em inventory.json.
""",encoding='utf8')
    print('Structures:',count)
if __name__=='__main__': main()
