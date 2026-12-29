"""Plano 3 (D-087): «Puedes comprobarlo en casa» → globo terráqueo realista sobre una mesa de madera con un hilo rojo tenso
de Madrid a Tokio que sube por el norte (geodésica: círculo máximo; los mismos extremos MAD-NRT de calculos.py).
Uso: blender -b --python p3_globo_hilo.py -- carpeta_salida [frame_unico]"""
import bpy, math, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import comun as K
from mathutils import Vector, Matrix
arg = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else sys.argv[1:]   # blender -b --python … -- args  |  python3 (pip bpy) … args
OUT = arg[0] if arg else '/tmp/p3/'; UNO = int(arg[1]) if len(arg) > 1 else None
sc = K.escena(frames=130, muestras=int(os.environ.get('MUESTRAS', 24)))
K.hdri(sc, 'brown_photostudio_02_1k.hdr', fuerza=0.9, rot=1.2)
# mesa
bpy.ops.mesh.primitive_plane_add(size=14, location=(0, 0, -1.62)); mesa = bpy.context.object
mesa.data.materials.append(K.C.pbr('madera', 'wood_table_001', escala=0.35, res='2k'))
# luz de ventana cálida (contraluz lateral) + relleno frío
bpy.ops.object.light_add(type='AREA', location=(-4.5, 3.0, 3.2)); v = bpy.context.object; v.data.energy = 900; v.data.size = 3.0; v.data.color = (1.0, 0.86, 0.68)
v.rotation_euler = (Vector((0, 0, 0)) - v.location).to_track_quat('-Z', 'Y').to_euler()
bpy.ops.object.light_add(type='AREA', location=(4.0, -3.5, 1.5)); r = bpy.context.object; r.data.energy = 120; r.data.size = 4.0; r.data.color = (0.75, 0.85, 1.0)
r.rotation_euler = (Vector((0, 0, 0)) - r.location).to_track_quat('-Z', 'Y').to_euler()
# soporte: base de latón, vástago y medio meridiano
lat = K.C.metal_cepillado('laton', color=(0.78, 0.58, 0.30), rough=0.28, aniso=0.5)
bpy.ops.mesh.primitive_cylinder_add(radius=0.55, depth=0.12, location=(0, 0, -1.56)); b = bpy.context.object; b.data.materials.append(lat); K.C.bisel(b, 0.02)
bpy.ops.mesh.primitive_cylinder_add(radius=0.05, depth=0.5, location=(0, 0, -1.3)); s = bpy.context.object; s.data.materials.append(lat)
eje = bpy.data.objects.new('eje', None); sc.collection.objects.link(eje); eje.rotation_euler = (0, 23.4 * K.D2R, 0)
bpy.ops.mesh.primitive_torus_add(major_radius=1.07, minor_radius=0.022, major_segments=96, minor_segments=12, location=(0, 0, 0), rotation=(math.pi / 2, 0, math.pi / 2))
anillo = bpy.context.object; anillo.data.materials.append(lat); anillo.parent = eje
# globo: Blue Marble (NASA, dominio público) en una esfera con coordenadas equirectangulares calculadas en el shader
bpy.ops.mesh.primitive_uv_sphere_add(segments=128, ring_count=64, radius=1.0); g = bpy.context.object; bpy.ops.object.shade_smooth(); g.parent = eje
m = bpy.data.materials.new('tierra'); m.use_nodes = True; N = m.node_tree.nodes; L = m.node_tree.links; bs = N['Principled BSDF']
tc = N.new('ShaderNodeTexCoord'); sep = N.new('ShaderNodeSeparateXYZ'); L.new(tc.outputs['Object'], sep.inputs[0])
at = N.new('ShaderNodeMath'); at.operation = 'ARCTAN2'; L.new(sep.outputs['Y'], at.inputs[0]); L.new(sep.outputs['X'], at.inputs[1])
u = N.new('ShaderNodeMath'); u.operation = 'MULTIPLY_ADD'; u.inputs[1].default_value = 1 / (2 * math.pi); u.inputs[2].default_value = 0.5; L.new(at.outputs[0], u.inputs[0])
asn = N.new('ShaderNodeMath'); asn.operation = 'ARCSINE'; L.new(sep.outputs['Z'], asn.inputs[0])
vv = N.new('ShaderNodeMath'); vv.operation = 'MULTIPLY_ADD'; vv.inputs[1].default_value = 1 / math.pi; vv.inputs[2].default_value = 0.5; L.new(asn.outputs[0], vv.inputs[0])
cmb = N.new('ShaderNodeCombineXYZ'); L.new(u.outputs[0], cmb.inputs[0]); L.new(vv.outputs[0], cmb.inputs[1])
ti = N.new('ShaderNodeTexImage'); ti.image = bpy.data.images.load(K.TEX + 'tierra_nasa.jpg'); ti.interpolation = 'Cubic'; ti.extension = 'REPEAT'
L.new(cmb.outputs[0], ti.inputs['Vector']); L.new(ti.outputs['Color'], bs.inputs['Base Color'])
bs.inputs['Roughness'].default_value = 0.32
try: bs.inputs['Coat Weight'].default_value = 0.3; bs.inputs['Coat Roughness'].default_value = 0.18   # barniz de globo escolar
except Exception: pass
g.data.materials.append(m)
# hilo: geodésica MAD→NRT (slerp), un poco por encima de la superficie; chinchetas en los extremos
MAD, NRT = (40.4934, -3.5722), (35.7686, 140.3887)
A, B = Vector(K.esf_xyz(*MAD)), Vector(K.esf_xyz(*NRT)); om = A.angle(B)
pts = [(A * math.sin((1 - t) * om) + B * math.sin(t * om)) / math.sin(om) for t in [k / 120 for k in range(121)]]
cu = bpy.data.curves.new('hilo', 'CURVE'); cu.dimensions = '3D'; sp = cu.splines.new('POLY'); sp.points.add(len(pts) - 1)
for p, q in zip(sp.points, pts): p.co = (*(q * 1.012), 1)
cu.bevel_depth = 0.0075; cu.bevel_resolution = 4; cu.use_fill_caps = True
hilo = bpy.data.objects.new('hilo', cu); sc.collection.objects.link(hilo); hilo.parent = eje
mh = bpy.data.materials.new('hilo'); mh.use_nodes = True; bh = mh.node_tree.nodes['Principled BSDF']; bh.inputs['Base Color'].default_value = (0.75, 0.02, 0.02, 1); bh.inputs['Roughness'].default_value = 0.55
try: bh.inputs['Sheen Weight'].default_value = 0.6
except Exception: pass
cu.materials.append(mh)
cu.bevel_factor_end = 0.0; cu.keyframe_insert('bevel_factor_end', frame=1); cu.bevel_factor_end = 1.0; cu.keyframe_insert('bevel_factor_end', frame=38)
for q in (A, B):
    bpy.ops.mesh.primitive_uv_sphere_add(radius=0.028, location=q * 1.03); pin = bpy.context.object; pin.parent = eje
    pc = bpy.data.materials.new('pin'); pc.use_nodes = True; pb = pc.node_tree.nodes['Principled BSDF']; pb.inputs['Base Color'].default_value = (0.85, 0.05, 0.04, 1); pb.inputs['Roughness'].default_value = 0.2
    pin.data.materials.append(pc)
# orientación: la ruta de cara a la cámara (centro de la ruta ≈ 60° N, 70° E) y giro lento del globo
g.rotation_euler = (0, 0, 0); eje_rot = eje.rotation_euler.copy()
rotz = bpy.data.objects.new('giro', None); sc.collection.objects.link(rotz); eje.parent = rotz
for o in (g, hilo): pass
# girar el contenido del eje: aplicamos el giro sobre un empty hijo del eje
gir = bpy.data.objects.new('giro_globo', None); sc.collection.objects.link(gir); gir.parent = eje
for o in [g, hilo] + [o for o in sc.objects if o.name.startswith('Sphere') and o is not g]: o.parent = gir
K.key(gir, 'rotation_euler', [(1, (0, 0, (-70 - 25) * K.D2R)), (130, (0, 0, (-70 - 5) * K.D2R))])
cam, mira = K.camara((5.6, -1.9, 0.75), (0, 0, 0.05), lente=45)
K.key(cam, 'location', [(1, (5.6, -1.9, 0.75)), (130, (4.7, -0.6, 1.05))])
K.cine(sc, cam_foco=[(cam, mira, 2.8)], niebla_fuerza=0.0, glare=0.35)
if UNO: sc.frame_set(UNO); sc.render.filepath = os.path.join(OUT, 'p%05d.jpg' % UNO); bpy.ops.render.render(write_still=True)
else:
    sc.render.filepath = os.path.join(OUT, ''); sc.render.use_overwrite = False; sc.frame_step = int(os.environ.get('PASO', 1 if bpy.app.version >= (5, 0, 0) else 2))   # cada 2 fotogramas; el montaje interpola
    bpy.ops.render.render(animation=True)
