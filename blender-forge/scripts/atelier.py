"""Original fluted porcelain study. Blender background, factory startup, new folder."""
import bpy
import sys
import math
import time
import json
from pathlib import Path
from mathutils import Vector

if not bpy.app.background or bpy.data.filepath or '--' not in sys.argv:
    raise RuntimeError("Use a fresh background process")
args = sys.argv[sys.argv.index('--')+1:]
out = Path(args[0]).resolve()
out.mkdir(parents=True,exist_ok=False)
start = time.monotonic()
bpy.ops.wm.read_factory_settings(use_empty=True)
s = bpy.context.scene
s.unit_settings.system='METRIC'

def surface(name, rgb, metal, rough):
    m=bpy.data.materials.new(name)
    m.use_nodes=True
    p=m.node_tree.nodes.get("Principled BSDF")
    for key,value in [('Base Color',(*rgb,1)),('Metallic',metal),('Roughness',rough),('Coat Weight',.28)]:
        if key in p.inputs:
            p.inputs[key].default_value=value
    return m

glaze=surface('Petrol',(.008,.092,.112),0,.22)
gold=surface('Gilt',(.85,.48,.14),.88,.24)
ivory=surface('Bone',(.86,.76,.58),0,.2)
stone=surface('Sand',(.32,.244,.185),0,.68)

def mesh_object(name,vs,fs,ids):
    mesh=bpy.data.meshes.new(name)
    mesh.from_pydata(vs,[],fs)
    mesh.update()
    obj=bpy.data.objects.new(name,mesh)
    s.collection.objects.link(obj)
    for m in (glaze,gold,ivory):
        mesh.materials.append(m)
    mesh.polygons.foreach_set("use_smooth",[True]*len(fs))
    mesh.polygons.foreach_set("material_index",ids)
    return obj

# Millimetres. Each row controls radius, elevation, flute depth and next strip finish.
def turn(name,profile,n=320):
    # Subdivide only the meridian, preserving horizontal bands and cap topology.
    smooth=[profile[0]]
    for a,b in zip(profile,profile[1:]):
        for t in (.25,.75):
            smooth.append(tuple((1-t)*x+t*y for x,y in zip(a[:3],b[:3]))+(a[3],))
    profile=smooth+[profile[-1]]
    vs,fs,ids=[],[],[]
    for j,(r,z,d,mat) in enumerate(profile):
        for i in range(n):
            a=math.tau*i/n
            radius=(r+d*(.5+.5*math.cos(40*a))**2)*.001
            vs.append((radius*math.cos(a),radius*math.sin(a),z*.001))
            if j:
                k=(i+1)%n
                b=(j-1)*n
                fs.append((b+i,b+k,b+k+n,b+i+n))
                ids.append(profile[j-1][3])
    fs.extend([tuple(reversed(range(n))),tuple(range(len(vs)-n,len(vs)))])
    ids.extend([0,profile[-1][3]])
    o=mesh_object(name,vs,fs,ids)
    return o

turn('Saucer',[(10,1,0,0),(32,1,0,0),(33,0,0,0),(36,0,0,0),(37,1,0,0),
 (52,3,0,0),(68,9,0,0),(73,12,0,0),(74,13,0,1),(74,14,0,1),(73,14.5,0,0),
 (72,14,0,0),(65,11,0,0),(50,6,0,0),(33,5,0,1),(32.5,5,0,0),(31,5,0,0),
 (30,4,0,0),(29,4,0,0),(10,4,0,0)])
turn('Cup',[(9,5,0,0),(21,5,0,0),(22,4,0,0),(25,4,0,0),(26,5,0,1),
 (26,6,0,0),(26,8,0,0),(28,9,.2,0),(32,13,1,0),(36,21,1.25,0),
 (39,33,1.3,0),(41,50,1.2,0),(42,63,.65,0),(42.4,66,0,0),(42.5,68,0,1),
 (42.55,68.6,0,0),(42.6,72,0,1),(42.5,73,0,1),(41.8,73.6,0,1),
 (40.5,73.6,0,1),(39.8,73,0,2),(39.7,72,0,2),(39,52,0,2),
 (36.5,32,0,2),(32,21,0,2),(27,15,0,2),(19,12,0,2),(9,12,0,2)])

# Elliptical section along a cubic Bezier. Strengthen the two attachment pads.
pts=[Vector((x,0,z)) for x,z in [(41,59),(79,75),(73,25),(36,24)]]
vs,fs=[],[]
n=24
for i in range(65):
    t=i/64
    a=1-t
    p,q,r,u=pts
    center=p*a**3+3*q*a*a*t+3*r*a*t*t+u*t**3
    tangent=((q-p)*a*a+2*(r-q)*a*t+(u-r)*t*t).normalized()
    side=Vector((0,1,0))
    normal=tangent.cross(side)
    w=1+.45*(2*t-1)**8
    for j in range(n):
        angle=math.tau*j/n
        vs.append((center+w*(side*5.6*math.cos(angle)+normal*3.9*math.sin(angle)))*.001)
        if i:
            b=(i-1)*n
            k=(j+1)%n
            fs.append((b+j,b+k,b+k+n,b+j+n))
fs.extend([tuple(reversed(range(n))),tuple(range(64*n,65*n))])
mesh_object('Handle',vs,fs,[0]*len(fs))
bpy.ops.mesh.primitive_plane_add(size=4)
ground=bpy.context.object
ground.name='Backdrop'
ground.data.materials.append(stone)
ground['studio']=True

def point(o):
    o.rotation_euler=(Vector((.004,0,.031))-o.location).to_track_quat('-Z','Y').to_euler()
for pos,power,size,color in [((-.18,-.12,.24),1.8,.18,(1,.91,.8)),((.09,.18,.19),2,.13,(.78,.9,1)),((.2,-.15,.12),.65,.12,(1,.92,.8))]:
    bpy.ops.object.light_add(type='AREA',location=pos)
    l=bpy.context.object
    l.data.energy,l.data.size,l.data.color=power,size,color
    point(l)
bpy.ops.object.camera_add(location=(.09,-.30,.18))
s.camera=bpy.context.object
s.camera.data.clip_start=.001
s.camera.data.lens=64
point(s.camera)
s.render.engine='CYCLES'
s.cycles.device='CPU'
s.cycles.use_denoising=False
s.render.resolution_percentage=100
s.render.image_settings.file_format='PNG'
for side,samples in ([(256,4),(960,64)] if '--final' in args else [(256,4)]):
    s.render.resolution_x=s.render.resolution_y=side
    s.cycles.samples=samples
    s.render.filepath='//porcelain-'+str(side)+'.png'
    if side==256:
        bpy.ops.wm.save_as_mainfile(filepath=str(out/'porcelain.blend'))
    begin=time.monotonic()
    bpy.ops.render.render(write_still=True)
    info=dict(version=bpy.app.version_string,seconds=time.monotonic()-begin,
              elapsed=time.monotonic()-start,device=s.cycles.device,px=side,samples=samples)
    (out/f'timing-{side}.json').write_text(json.dumps(info,indent=2))
    print(info)
