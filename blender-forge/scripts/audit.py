"""Read evaluated mesh geometry in the current view layer. Never save changes."""
import bmesh
import bpy
import json
import math
import sys
from pathlib import Path

args = sys.argv[sys.argv.index("--")+1:]
strict = "--closed" in args
graph = bpy.context.evaluated_depsgraph_get()
rows = []
for obj in bpy.context.view_layer.objects:
    if obj.type != 'MESH':
        continue
    ev = obj.evaluated_get(graph)
    mesh = ev.to_mesh()
    bm = bmesh.new()
    try:
        bm.from_mesh(mesh)
        bm.transform(ev.matrix_world)
        bm.normal_update()
        if any(not math.isfinite(x) for v in bm.verts for x in v.co):
            raise ValueError("Nonfinite coordinates in "+obj.name)
        mesh.calc_loop_triangles()
        span = [max(axis)-min(axis) for axis in zip(*(v.co for v in bm.verts))]
        eps = max([1e-12]+span)*1e-8
        row = dict(name=obj.name, size_BU=span, triangles=len(mesh.loop_triangles),
                   uv_layers=len(mesh.uv_layers), materials=len(mesh.materials),
                   mirrored=ev.matrix_world.to_3x3().determinant()<0,
                   boundary=sum(e.is_boundary for e in bm.edges),
                   wire=sum(e.is_wire for e in bm.edges),
                   isolated=sum(not v.link_edges for v in bm.verts),
                   fan=sum(len(e.link_faces)>2 for e in bm.edges),
                   nonmanifold_vertices=sum(not v.is_manifold for v in bm.verts),
                   flipped_neighbors=sum(e.is_manifold and not e.is_contiguous for e in bm.edges),
                   tiny_faces=sum(f.calc_area()<=eps**2 for f in bm.faces),
                   short_edges=sum(e.calc_length()<=eps for e in bm.edges),
                   signed_volume_BU3=bm.calc_volume(signed=True))
        row["review_closed"] = (not bm.faces or row["signed_volume_BU3"]<=0 or
            any(row[k] for k in ("boundary","wire","isolated","fan","nonmanifold_vertices",
                                  "flipped_neighbors","tiny_faces","short_edges")))
        rows.append(row)
    finally:
        bm.free()
        ev.to_mesh_clear()
with Path(args[0]).open('x',encoding='utf8') as f:
    json.dump(dict(version=bpy.app.version_string,frame=bpy.context.scene.frame_current,
                   scale_length=bpy.context.scene.unit_settings.scale_length,objects=rows),
              f,indent=2,ensure_ascii=False,allow_nan=False)
if not rows or (strict and any(r["review_closed"] for r in rows)):
    raise RuntimeError("Check scene and report: "+args[0])
