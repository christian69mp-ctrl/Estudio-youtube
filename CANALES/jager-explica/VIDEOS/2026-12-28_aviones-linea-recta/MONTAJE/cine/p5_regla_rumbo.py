"""Plano 5b (D-087): «el marino trazaba una línea con la regla, medía el ángulo y lo seguía». Carta náutica GENÉRICA (red de rumbos
de un portulano dibujada por código; ninguna costa real) sobre una mesa; una regla de latón se apoya y un lápiz traza la línea de
rumbo; al lado, una brújula cuya aguja se estabiliza. RECREACIÓN (el rótulo lo pone el montaje). 6,3 s.
Uso: blender -b --python p5_regla_rumbo.py -- carpeta_salida [frame_unico]"""
import bpy, math, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import comun as K
from mathutils import Vector
arg = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else sys.argv[1:]   # blender -b --python … -- args  |  python3 (pip bpy) … args
OUT = arg[0] if arg else '/tmp/p5/'; UNO = int(arg[1]) if len(arg) > 1 else None
FPS = 25; F = lambda s: int(round(s * FPS)) + 1
sc = K.escena(frames=F(6.4), muestras=int(os.environ.get('MUESTRAS', 28)))
K.hdri(sc, 'brown_photostudio_02_1k.hdr', fuerza=0.6, rot=2.0)
bpy.ops.mesh.primitive_plane_add(size=12, location=(0, 0, -0.01)); mesa = bpy.context.object
mesa.data.materials.append(K.C.pbr('madera', 'wood_table_001', escala=0.6, res='2k'))
bpy.ops.object.light_add(type='AREA', location=(-2.2, 1.6, 2.2)); v = bpy.context.object; v.data.energy = 260; v.data.size = 1.6; v.data.color = (1.0, 0.82, 0.6)
v.rotation_euler = (Vector((0, 0, 0)) - v.location).to_track_quat('-Z', 'Y').to_euler()
bpy.ops.object.light_add(type='POINT', location=(1.6, -1.2, 0.8)); vel = bpy.context.object; vel.data.energy = 25; vel.data.color = (1.0, 0.6, 0.3); vel.data.shadow_soft_size = 0.05
# pergamino (procedural) + red de rumbos encima
bpy.ops.mesh.primitive_plane_add(size=1, location=(0, 0, 0)); per = bpy.context.object; per.scale = (2.4, 1.6, 1)
bpy.ops.object.transform_apply(scale=True)
m = bpy.data.materials.new('pergamino'); m.use_nodes = True; N = m.node_tree.nodes; L = m.node_tree.links; b = N['Principled BSDF']
nz = N.new('ShaderNodeTexNoise'); nz.inputs['Scale'].default_value = 3.5; nz.inputs['Detail'].default_value = 8
cr = N.new('ShaderNodeValToRGB'); cr.color_ramp.elements[0].color = (0.48, 0.34, 0.18, 1); cr.color_ramp.elements[1].color = (0.80, 0.66, 0.44, 1)
L.new(nz.outputs['Fac'], cr.inputs['Fac'])
ti = N.new('ShaderNodeTexImage'); ti.image = bpy.data.images.load(K.TEX + 'portulano.png'); ti.interpolation = 'Cubic'
uvn = N.new('ShaderNodeTexCoord'); L.new(uvn.outputs['UV'], ti.inputs['Vector'])
mx = N.new('ShaderNodeMix'); mx.data_type = 'RGBA'; L.new(ti.outputs['Alpha'], mx.inputs[0]); L.new(cr.outputs['Color'], mx.inputs[6]); L.new(ti.outputs['Color'], mx.inputs[7])
L.new(mx.outputs[2], b.inputs['Base Color']); b.inputs['Roughness'].default_value = 0.85
bp = N.new('ShaderNodeBump'); bp.inputs['Strength'].default_value = 0.15; nz2 = N.new('ShaderNodeTexNoise'); nz2.inputs['Scale'].default_value = 60
L.new(nz2.outputs['Fac'], bp.inputs['Height']); L.new(bp.outputs['Normal'], b.inputs['Normal'])
per.data.materials.append(m)
# regla de latón: llega deslizándose y se apoya en diagonal
lat = K.C.metal_cepillado('laton', color=(0.80, 0.60, 0.30), rough=0.22, aniso=0.6)
bpy.ops.mesh.primitive_cube_add(size=1); reg = bpy.context.object; reg.scale = (1.5, 0.09, 0.012); bpy.ops.object.transform_apply(scale=True)
reg.data.materials.append(lat); K.C.bisel(reg, 0.004)
ANG = 0.32; P0 = Vector((-0.65, -0.35, 0.0)); dirv = Vector((math.cos(ANG), math.sin(ANG), 0)); nrm = Vector((-math.sin(ANG), math.cos(ANG), 0))
reg.rotation_euler = (0, 0, ANG)
K.key(reg, 'location', [(1, P0 + dirv * 0.75 + nrm * 0.62 + Vector((0, 0, 0.006))), (F(1.3), P0 + dirv * 0.75 + nrm * 0.055 + Vector((0, 0, 0.006)))])
# línea de rumbo (lápiz): curva que crece pegada al canto de la regla
cu = bpy.data.curves.new('rumbo', 'CURVE'); cu.dimensions = '3D'; sp = cu.splines.new('POLY'); sp.points.add(1)
A = P0 - nrm * 0.006 + Vector((0, 0, 0.002)); B = P0 + dirv * 1.5 - nrm * 0.006 + Vector((0, 0, 0.002))
sp.points[0].co = (*A, 1); sp.points[1].co = (*B, 1); cu.bevel_depth = 0.0065
cu.bevel_factor_end = 0.0; cu.keyframe_insert('bevel_factor_end', frame=F(1.5)); cu.bevel_factor_end = 1.0; cu.keyframe_insert('bevel_factor_end', frame=F(5.0))
li = bpy.data.objects.new('rumbo', cu); sc.collection.objects.link(li)
ml = bpy.data.materials.new('grafito'); ml.use_nodes = True; bl = ml.node_tree.nodes['Principled BSDF']; bl.inputs['Base Color'].default_value = (0.015, 0.015, 0.02, 1); bl.inputs['Roughness'].default_value = 0.3; bl.inputs['Metallic'].default_value = 0.3   # grafito: más oscuro y con brillo
cu.materials.append(ml)
# lápiz hexagonal de madera que recorre la línea
bpy.ops.mesh.primitive_cylinder_add(vertices=6, radius=0.018, depth=0.42); lap = bpy.context.object
ma = bpy.data.materials.new('lapiz'); ma.use_nodes = True; ba = ma.node_tree.nodes['Principled BSDF']; ba.inputs['Base Color'].default_value = (0.55, 0.12, 0.05, 1); ba.inputs['Roughness'].default_value = 0.35
lap.data.materials.append(ma)
bpy.ops.mesh.primitive_cone_add(vertices=6, radius1=0.018, depth=0.05, location=(0, 0, -0.235)); pun = bpy.context.object
mp2 = bpy.data.materials.new('madera_lapiz'); mp2.use_nodes = True; mp2.node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value = (0.85, 0.68, 0.45, 1); pun.data.materials.append(mp2)
pun.parent = lap
piv = bpy.data.objects.new('lapiz_piv', None); sc.collection.objects.link(piv); lap.parent = piv; lap.location = (0, 0, 0.26)
piv.rotation_euler = (0.42, -0.25, 0)
K.key(piv, 'location', [(1, A + Vector((0, -0.1, 0.25))), (F(1.4), A + Vector((0, 0, 0.0))), (F(5.0), B + Vector((0, 0, 0.0))), (F(6.4), B + Vector((0.05, -0.05, 0.12)))])
# brújula: caja de latón, rosa impresa, cristal y aguja que oscila y se estabiliza
C0 = Vector((0.72, -0.48, 0))
bpy.ops.mesh.primitive_cylinder_add(radius=0.2, depth=0.05, location=C0 + Vector((0, 0, 0.025))); caja = bpy.context.object; caja.data.materials.append(lat); K.C.bisel(caja, 0.006)
bpy.ops.mesh.primitive_cylinder_add(radius=0.175, depth=0.004, location=C0 + Vector((0, 0, 0.051))); esf = bpy.context.object
me_, _ = K.mat_img('esfera', K.TEX + 'rosa_brujula.png', rough=0.6); esf.data.materials.append(me_)   # rosa de los vientos impresa
bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.mesh.select_all(action='SELECT'); bpy.ops.uv.cylinder_project(direction='ALIGN_TO_OBJECT') if False else None; bpy.ops.object.mode_set(mode='OBJECT')
uvl = esf.data.uv_layers.active.data
for poly in esf.data.polygons:
    for li in poly.loop_indices:
        co = esf.data.vertices[esf.data.loops[li].vertex_index].co; uvl[li].uv = (0.5 + co.x / 0.35, 0.5 + co.y / 0.35)
bpy.ops.mesh.primitive_cylinder_add(radius=0.18, depth=0.006, location=C0 + Vector((0, 0, 0.072))); vid = bpy.context.object
mv = bpy.data.materials.new('vidrio_brujula'); bv = mv.node_tree.nodes['Principled BSDF']; bv.inputs['Transmission Weight'].default_value = 1.0; bv.inputs['Roughness'].default_value = 0.02; bv.inputs['IOR'].default_value = 1.5
vid.data.materials.append(mv); vid.visible_shadow = False   # sin sombra de cristal (Cycles no hace cáusticas): la esfera se ve
ag = bpy.data.objects.new('aguja', None); sc.collection.objects.link(ag); ag.location = C0 + Vector((0, 0, 0.06))
for signo, col in ((1, (0.75, 0.04, 0.03, 1)), (-1, (0.08, 0.10, 0.16, 1))):            # aguja de dos colores: norte rojo, sur oscuro
    bpy.ops.mesh.primitive_cone_add(vertices=4, radius1=0.016, depth=0.15, location=(0, 0, 0), rotation=(0, signo * math.pi / 2, 0)); mt = bpy.context.object
    mt.scale = (1, 1, 1); mt.location = (signo * 0.075, 0, 0); mt.parent = ag
    mm = bpy.data.materials.new('aguja%d' % signo); bn = mm.node_tree.nodes['Principled BSDF']; bn.inputs['Base Color'].default_value = col; bn.inputs['Roughness'].default_value = 0.3; bn.inputs['Metallic'].default_value = 0.4
    mt.data.materials.append(mm)
bpy.ops.mesh.primitive_cylinder_add(radius=0.012, depth=0.01, location=(0, 0, 0.004)); eje_ = bpy.context.object; eje_.parent = ag; eje_.data.materials.append(lat)
for k, (f, a) in enumerate([(1, 0.9), (F(0.8), -0.5), (F(1.6), 0.35), (F(2.4), 0.15), (F(3.2), 0.24), (F(4.0), 0.20)]):
    ag.rotation_euler = (0, 0, a); ag.keyframe_insert('rotation_euler', frame=f)
cam, mira = K.camara((0.2, -1.7, 0.9), (0.0, 0.0, 0.0), lente=50)
K.key(cam, 'location', [(1, (-0.5, -1.55, 0.75)), (F(6.4), (0.55, -1.35, 0.62))])
K.key(mira, 'location', [(1, tuple(A + Vector((0.3, 0.05, 0)))), (F(5.0), tuple(B - dirv * 0.35)), (F(6.4), tuple(B - dirv * 0.3))])
K.cine(sc, cam_foco=[(cam, piv, 2.2)], niebla_fuerza=0.0, glare=0.4)
if UNO: sc.frame_set(UNO); sc.render.filepath = os.path.join(OUT, 'p%05d.jpg' % UNO); bpy.ops.render.render(write_still=True)
else:
    sc.render.filepath = os.path.join(OUT, ''); sc.render.use_overwrite = False; sc.frame_step = int(os.environ.get('PASO', 1 if bpy.app.version >= (5, 0, 0) else 2))
    bpy.ops.render.render(animation=True)
