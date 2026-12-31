"""Export selected evaluated meshes as a static, triangulated Z-up OBJ."""
import bpy,sys
from pathlib import Path
args=sys.argv[sys.argv.index('--')+1:]
if not bpy.app.background or not bpy.data.filepath or len(args)<2:
    raise ValueError('Expected output.obj and explicit mesh names')
objs=[bpy.context.scene.objects[name] for name in dict.fromkeys(args[1:])]
if any(o.type!='MESH' for o in objs):
    raise ValueError('Use mesh objects only')
graph=bpy.context.evaluated_depsgraph_get()
offset=1
path=Path(args[0])
if path.suffix.lower()!='.obj' or path.exists():
    raise ValueError('Choose a new .obj path')
temp=path.with_suffix('.obj.part')
with temp.open('x',encoding='utf8') as f:
    f.write('# Static world coordinates, Z up, front -Y\n')
    for o in objs:
        ev=o.evaluated_get(graph)
        m=ev.to_mesh()
        try:
            m.calc_loop_triangles()
            mat=ev.matrix_world
            reverse=mat.to_3x3().determinant()<0
            for v in m.vertices:
                f.write('v %.9g %.9g %.9g\n'%tuple(mat@v.co))
            for tri in m.loop_triangles:
                ids=[i+offset for i in tri.vertices]
                f.write('f %d %d %d\n'%tuple(ids[::-1] if reverse else ids))
            offset+=len(m.vertices)
        finally:
            ev.to_mesh_clear()
temp.rename(path)
