"""Run only in a clean, background Blender session. Output directory must be new."""
import os
import bpy
import json
import math
import sys
from pathlib import Path
from mathutils import Vector

if not bpy.app.background or bpy.data.filepath or "--" not in sys.argv:
    raise RuntimeError("Use blender -b --factory-startup --python-exit-code 1 -P scripts/lab.py -- NEW_DIR")
out = Path(sys.argv[sys.argv.index("--")+1]).resolve()
out.mkdir(parents=True, exist_ok=False)
bpy.ops.wm.read_factory_settings(use_empty=True)
s = bpy.context.scene
s.unit_settings.system = 'METRIC'
s.render.fps = 60
s.frame_end = 150
s.gravity = (0, 0, -9.81)
R, H = .12, 1.20

def finish(o, name, color, metal, rough):
    o.name = name
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    node = next(n for n in m.node_tree.nodes if n.type == 'BSDF_PRINCIPLED')
    node.inputs['Base Color'].default_value = (*color, 1)
    node.inputs['Metallic'].default_value = metal
    node.inputs['Roughness'].default_value = rough
    o.data.materials.append(m)
    return o

def rigid(o, kind, shape):
    bpy.ops.object.select_all(action='DESELECT')
    o.select_set(True)
    bpy.context.view_layer.objects.active = o
    bpy.ops.rigidbody.object_add()
    rb = o.rigid_body
    rb.type, rb.collision_shape = kind, shape
    rb.restitution = .78
    rb.linear_damping = 0
    rb.use_margin = True
    rb.collision_margin = .001

# Closed section swept around Z, outer wall first, then top, bore and underside.
def ring(name, r, width, z, color, count=128):
    if not 0 < width < r or count < 3:
        raise ValueError("Invalid profile")
    profile = [(r,0),(r,z),(r-width,z),(r-width,0)]
    verts, faces = [], []
    for i in range(count):
        a = math.tau*i/count
        verts.extend((x*math.cos(a),x*math.sin(a),h) for x,h in profile)
        for j in range(4):
            k = (j+1)%4
            u,v = 4*i,4*((i+1)%count)
            faces.append((u+j,v+j,v+k,u+k))
    mesh = bpy.data.meshes.new(name)
    mesh.from_pydata(verts,[],faces)
    mesh.update()
    o = bpy.data.objects.new(name,mesh)
    s.collection.objects.link(o)
    b = o.modifiers.new("Edge radius",'BEVEL')
    b.width, b.segments = min(width,z)*.22, 3
    o.modifiers.new("Highlights",'WEIGHTED_NORMAL')
    return finish(o,name,color,.8,.25)

bpy.ops.mesh.primitive_cube_add(size=1,location=(0,0,-.05))
floor = finish(bpy.context.object,"Basalt",(.023,.035,.055),.18,.39)
floor.dimensions = (30,30,.1)
bpy.ops.object.transform_apply(location=False,rotation=False,scale=True)
rigid(floor,'PASSIVE','BOX')
ring("Brass",.43,.035,.025,(.82,.39,.08))
ring("Titanium",.49,.009,.009,(.35,.46,.58))
bpy.ops.mesh.primitive_uv_sphere_add(segments=64,ring_count=32,radius=R,location=(0,0,H+R))
ball = finish(bpy.context.object,"Ceramic",(.025,.42,.44),.12,.19)
bpy.ops.object.shade_smooth()
rigid(ball,'ACTIVE','SPHERE')
ball.rigid_body.mass = .65
w = s.rigidbody_world
w.substeps_per_frame, w.solver_iterations = 12, 20
w.point_cache.frame_end = s.frame_end

def aim(o, z):
    o.rotation_euler = (Vector((0,0,z))-o.location).to_track_quat('-Z','Y').to_euler()

for p, power, size, color in [
    ((-2,-2,3),260,2,(1,.84,.66)),((1,2,2),390,1.5,(.52,.78,1)),
    ((2,-1,1),80,.8,(1,.97,.9))]:
    bpy.ops.object.light_add(type='AREA',location=p)
    light = bpy.context.object
    light.data.energy, light.data.size, light.data.color = power,size,color
    aim(light,.35)
bpy.ops.object.camera_add(location=(2,-3,2.25))
s.camera = bpy.context.object
s.camera.data.lens = 58
aim(s.camera,.6)
s.render.engine = 'CYCLES'
s.cycles.device = 'CPU'
s.cycles.samples = 8 if os.getenv('FORGE_LIGHT')=='1' else 64
s.cycles.use_denoising = False
s.render.resolution_x,s.render.resolution_y,s.render.resolution_percentage = 480,600,100
s.render.image_settings.file_format = 'PNG'
heights = []
for f in range(1,s.frame_end+1):
    s.frame_set(f)
    heights.append(float(ball.matrix_world.translation.z))
contact = next(i for i in range(1,len(heights)-1) if heights[i-1] > heights[i] <= heights[i+1])
expected = math.sqrt(2*H/abs(s.gravity.z))
peak = max(heights[contact+1:])
result = dict(blender=bpy.app.version_string, expected_s=expected, measured_s=contact/s.render.fps,
              min_z=min(heights), rebound_z=peak, heights_m=heights)
(out/'trajectory.json').write_text(json.dumps(result,indent=2))
if (not all(map(math.isfinite, heights)) or abs(contact/s.render.fps-expected)>2/s.render.fps
        or min(heights)<R-.018 or not R+.05<peak<H+R or abs(heights[-1]-R)>.02):
    raise RuntimeError("Inspect trajectory.json")
print("PASS", {k:v for k,v in result.items() if k!='heights_m'})
s.frame_set(1)
bpy.ops.wm.save_as_mainfile(filepath=str(out/'lab.blend'))
for f in range(1,contact+2):
    s.frame_set(f)
    if f in (1,contact+1):
        s.render.filepath = str(out/f"frame-{f}.png")
        bpy.ops.render.render(write_still=True)
