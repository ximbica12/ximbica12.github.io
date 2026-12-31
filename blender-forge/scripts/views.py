"""Render an isolated asset in clay, four angles or six with --torso, in a disposable process."""
import os, bpy, math, sys
from pathlib import Path
from mathutils import Vector
if not bpy.app.background or not bpy.data.filepath:
    raise RuntimeError('Open a saved copy in background mode')
args=sys.argv[sys.argv.index('--')+1:]
torso='--torso' in args[1:]
if torso:
    args.remove('--torso')
out=Path(args[0]).resolve()
out.mkdir(parents=True,exist_ok=False)
s=bpy.context.scene
graph=bpy.context.evaluated_depsgraph_get()
objects=[o for o in s.objects if o.type in {'MESH','CURVE','SURF','FONT'} and not o.hide_render and not o.get('studio') and (not args[1:] or o.name in args[1:])]
if not objects or set(args[1:])-set(o.name for o in objects):
    raise ValueError('Check visible asset names')
coords=[o.evaluated_get(graph).matrix_world@Vector(v) for o in objects for v in o.evaluated_get(graph).bound_box]
lo,hi=[Vector([fn(c[i] for c in coords) for i in range(3)]) for fn in (min,max)]
center=(lo+hi)/2
radius=(hi-lo).length/2
if radius<1e-7:
    raise ValueError('Zero size')
# New scene, evaluated geometry only. Original project never saved.
stage=bpy.data.scenes.new('Review')
stage.render.engine='CYCLES'
stage.cycles.device='CPU'
light=os.getenv('FORGE_LIGHT')=='1'
stage.render.film_transparent=True
stage.render.image_settings.file_format='PNG'
stage.render.image_settings.color_mode='RGBA'
stage.cycles.samples=3 if light else 6
stage.cycles.use_denoising=False
stage.render.resolution_x=stage.render.resolution_y=256 if light else 360
stage.render.resolution_percentage=100
stage.world=bpy.data.worlds.new('Grey')
stage.world.color=(.23,.23,.23)
mat=bpy.data.materials.new('Clay')
mat.diffuse_color=(.57,.57,.57,1)
for o in objects:
    ev=o.evaluated_get(graph)
    mesh=bpy.data.meshes.new_from_object(ev,depsgraph=graph)
    mesh.materials.clear()
    mesh.materials.append(mat)
    dup=bpy.data.objects.new(o.name,mesh)
    stage.collection.objects.link(dup)
    dup.matrix_world=ev.matrix_world
def place(data,direction):
    o=bpy.data.objects.new(data.name,data)
    stage.collection.objects.link(o)
    o.location=center+Vector(direction).normalized()*radius*4
    o.rotation_euler=(center-o.location).to_track_quat('-Z','Y').to_euler()
    return o
for direction,power in [((-2,-3,4),3),((3,2,2),1.6)]:
    sun=place(bpy.data.lights.new('Key','SUN'),direction)
    sun.data.energy=power
    sun.data.angle=.18
angles=[('front',(0,-1,0)),('right',(1,0,0)),('top',(0,0,1)),('rear3q',(-2,3,2))]
if torso:
    angles=[('front',(0,-1,0)),('right',(1,0,0)),('left',(-1,0,0)),
            ('front3qR',(1,-1,0)),('front3qL',(-1,-1,0)),('back',(0,1,0))]
for label,d in angles:
    cam=place(bpy.data.cameras.new(label),d)
    cam.data.type='ORTHO'
    cam.data.ortho_scale=radius*2.12
    cam.data.clip_start=max(.000001,radius*.01)
    cam.data.clip_end=max(1,radius*10)
    stage.camera=cam
    stage.render.filepath=str(out/(label+'.png'))
    bpy.ops.render.render(scene=stage.name,write_still=True)
