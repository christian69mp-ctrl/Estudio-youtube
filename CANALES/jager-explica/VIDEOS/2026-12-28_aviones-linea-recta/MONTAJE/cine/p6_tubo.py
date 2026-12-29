"""Plano 6 (D-087): el tubo de papel de Mercator. Globo dibujado (Natural Earth) sobre la mesa; baja un tubo de papel que lo
toca por el ecuador; el mapa se «pinta» en el papel; se desenrolla (Simple Deform, Bend 360°→0°); y, al final, arriba y abajo se
estira hasta la proyección de Mercator (shape key: y = R·φ → y = R·ln tan(π/4+φ/2)). Línea roja = ecuador. Sin texto.
Tiempos (s) atados a las frases: 0-5,9 «Imagina…» · 5,9-7,6 «desenrolla» · 7,6-9,7 «en el ecuador, todo encaja» · 9,7-14,5 «estirar».
Uso: blender -b --python p6_tubo.py -- carpeta_salida [frame_unico]"""
import bpy, bmesh, math, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import comun as K
from mathutils import Vector
arg = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else sys.argv[1:]   # blender -b --python … -- args  |  python3 (pip bpy) … args
OUT = arg[0] if arg else '/tmp/p6/'; UNO = int(arg[1]) if len(arg) > 1 else None
FPS = 25; F = lambda s: int(round(s * FPS)) + 1
sc = K.escena(frames=F(14.5), muestras=int(os.environ.get('MUESTRAS', 32)))
K.hdri(sc, 'brown_photostudio_02_1k.hdr', fuerza=0.9, rot=1.2)
R = 1.0; RT = 1.012                                         # radio del globo y del tubo
bpy.ops.mesh.primitive_plane_add(size=30, location=(0, 0, -1.75)); mesa = bpy.context.object
mesa.data.materials.append(K.C.pbr('madera', 'wood_table_001', escala=0.3, res='2k'))
bpy.ops.object.light_add(type='AREA', location=(-5, -3.5, 4.5)); v = bpy.context.object; v.data.energy = 1400; v.data.size = 4; v.data.color = (1.0, 0.88, 0.72)
v.rotation_euler = (Vector((0, 1, 0)) - v.location).to_track_quat('-Z', 'Y').to_euler()
bpy.ops.object.light_add(type='AREA', location=(5, -4, 1.5)); r = bpy.context.object; r.data.energy = 300; r.data.size = 5; r.data.color = (0.8, 0.88, 1.0)
r.rotation_euler = (Vector((0, 1, 0)) - r.location).to_track_quat('-Z', 'Y').to_euler()
# globo dibujado (centro en y = RT, tangente al plano y = 0 del papel desenrollado)
GC = Vector((0, RT, 0))
bpy.ops.mesh.primitive_uv_sphere_add(segments=128, ring_count=64, radius=R, location=GC); g = bpy.context.object; bpy.ops.object.shade_smooth()
g.rotation_euler = (0, 0, -math.pi / 2)                      # lon 0 hacia −Y (la línea de contacto con el papel)
def mat_mapa(nombre, esfera):
    m = bpy.data.materials.new(nombre); m.use_nodes = True; N = m.node_tree.nodes; L = m.node_tree.links; b = N['Principled BSDF']
    ti = N.new('ShaderNodeTexImage'); ti.image = bpy.data.images.load(K.TEX + 'mapa_ecuador.png', check_existing=True); ti.interpolation = 'Cubic'
    if esfera:
        tc = N.new('ShaderNodeTexCoord'); sep = N.new('ShaderNodeSeparateXYZ'); L.new(tc.outputs['Object'], sep.inputs[0])
        at = N.new('ShaderNodeMath'); at.operation = 'ARCTAN2'; L.new(sep.outputs['Y'], at.inputs[0]); L.new(sep.outputs['X'], at.inputs[1])
        u = N.new('ShaderNodeMath'); u.operation = 'MULTIPLY_ADD'; u.inputs[1].default_value = 1 / (2 * math.pi); u.inputs[2].default_value = 0.5; L.new(at.outputs[0], u.inputs[0])
        a_ = N.new('ShaderNodeMath'); a_.operation = 'ARCSINE'; L.new(sep.outputs['Z'], a_.inputs[0])
        vv = N.new('ShaderNodeMath'); vv.operation = 'MULTIPLY_ADD'; vv.inputs[1].default_value = 1 / math.pi; vv.inputs[2].default_value = 0.5; L.new(a_.outputs[0], vv.inputs[0])
        cm = N.new('ShaderNodeCombineXYZ'); L.new(u.outputs[0], cm.inputs[0]); L.new(vv.outputs[0], cm.inputs[1]); L.new(cm.outputs[0], ti.inputs['Vector'])
    return m, N, L, b, ti
mg, N, L, b, ti = mat_mapa('globo', True); L.new(ti.outputs['Color'], b.inputs['Base Color']); b.inputs['Roughness'].default_value = 0.35
try: b.inputs['Coat Weight'].default_value = 0.25; b.inputs['Coat Roughness'].default_value = 0.2
except Exception: pass
g.data.materials.append(mg)
lat_ = K.C.metal_cepillado('laton', color=(0.78, 0.58, 0.30), rough=0.28, aniso=0.5)
bpy.ops.mesh.primitive_cylinder_add(radius=0.5, depth=0.1, location=(0, RT, -1.70)); bb = bpy.context.object; bb.data.materials.append(lat_); K.C.bisel(bb, 0.02)
bpy.ops.mesh.primitive_cylinder_add(radius=0.045, depth=0.66, location=(0, RT, -1.33)); st = bpy.context.object; st.data.materials.append(lat_)
# hoja de papel: rejilla lon × lat con UV equirectangular; shape key «mercator»
bm = bmesh.new(); NX, LATS = 180, list(range(-80, 81, 2)); vs = []
for j, la in enumerate(LATS):
    fila = []
    for i in range(NX + 1):
        lo = -180 + 360 * i / NX; fila.append(bm.verts.new((RT * lo * K.D2R, 0, RT * la * K.D2R)))
    vs.append(fila)
uvl = bm.loops.layers.uv.new()
for j in range(len(LATS) - 1):
    for i in range(NX):
        f = bm.faces.new((vs[j][i], vs[j][i + 1], vs[j + 1][i + 1], vs[j + 1][i]))
        for lp, (ii, jj) in zip(f.loops, ((i, j), (i + 1, j), (i + 1, j + 1), (i, j + 1))):
            lp[uvl].uv = (ii / NX, (LATS[jj] + 90) / 180)
me = bpy.data.meshes.new('papel'); bm.to_mesh(me); bm.free()
hoja = bpy.data.objects.new('papel', me); sc.collection.objects.link(hoja)
for p in me.polygons: p.use_smooth = True
hoja.shape_key_add(name='Basis'); km = hoja.shape_key_add(name='mercator')
for idx, vtx in enumerate(me.vertices):
    la = LATS[idx // (NX + 1)] * K.D2R; km.data[idx].co.z = RT * math.log(math.tan(math.pi / 4 + la / 2))
km.value = 0.0; km.keyframe_insert('value', frame=F(9.9)); km.value = 1.0; km.keyframe_insert('value', frame=F(13.6))
mod = hoja.modifiers.new('tubo', 'SIMPLE_DEFORM'); mod.deform_method = 'BEND'; mod.deform_axis = 'Z'
mod.angle = 2 * math.pi; mod.keyframe_insert('angle', frame=F(5.9)); mod.angle = 0.0; mod.keyframe_insert('angle', frame=F(7.5))
sol = hoja.modifiers.new('grosor', 'SOLIDIFY'); sol.thickness = 0.004
# material del papel: crema + mapa que se «pinta» (fade) + algo de translucidez; transparente al bajar
mp, N, L, b, ti = mat_mapa('papel', False)
crema = N.new('ShaderNodeRGB'); crema.outputs[0].default_value = (0.92, 0.88, 0.78, 1)
mx = N.new('ShaderNodeMix'); mx.data_type = 'RGBA'; L.new(crema.outputs[0], mx.inputs[6]); L.new(ti.outputs['Color'], mx.inputs[7]); L.new(mx.outputs[2], b.inputs['Base Color'])
mx.inputs[0].default_value = 0.0; mx.inputs[0].keyframe_insert('default_value', frame=F(3.4)); mx.inputs[0].default_value = 1.0; mx.inputs[0].keyframe_insert('default_value', frame=F(5.6))
b.inputs['Roughness'].default_value = 0.8
try: b.inputs['Subsurface Weight'].default_value = 0.15
except Exception: pass
nz = N.new('ShaderNodeTexNoise'); nz.inputs['Scale'].default_value = 300; bp = N.new('ShaderNodeBump'); bp.inputs['Strength'].default_value = 0.08
L.new(nz.outputs['Fac'], bp.inputs['Height']); L.new(bp.outputs['Normal'], b.inputs['Normal'])
tr = N.new('ShaderNodeBsdfTransparent'); mix = N.new('ShaderNodeMixShader'); out = N['Material Output']
L.new(tr.outputs[0], mix.inputs[1]); L.new(b.outputs[0], mix.inputs[2]); L.new(mix.outputs[0], out.inputs['Surface'])
mix.inputs[0].default_value = 0.12; mix.inputs[0].keyframe_insert('default_value', frame=F(1.4))
mix.inputs[0].default_value = 0.3; mix.inputs[0].keyframe_insert('default_value', frame=F(3.4))
mix.inputs[0].default_value = 1.0; mix.inputs[0].keyframe_insert('default_value', frame=F(5.6))
try: mp.blend_method = 'HASHED'
except Exception: pass
hoja.data.materials.append(mp)
K.key(hoja, 'location', [(F(1.3), (0, 0, 4.2)), (F(3.4), (0, 0, 0)), (F(9.8), (0, 0, 0)), (F(13.6), (0, 0, 0.75))])
# cámara: globo y tubo → retrocede al desenrollar → encuadra la hoja entera para el estiramiento
cam, mira = K.camara((2.6, -4.6, 1.6), (0, RT, 0.1), lente=40)
K.key(cam, 'location', [(1, (3.0, -4.9, 1.5)), (F(5.6), (1.2, -5.6, 0.9)), (F(7.6), (0, -9.0, 0.35)), (F(9.7), (0, -8.2, 0.25)), (F(14.5), (0, -10.4, 0.8))])
K.key(mira, 'location', [(1, (0, RT, 0.1)), (F(5.6), (0, RT * 0.6, 0.05)), (F(7.6), (0, 0, 0)), (F(9.8), (0, 0, 0)), (F(14.5), (0, 0, 0.7))])
K.cine(sc, cam_foco=[(cam, mira, 4.0)], niebla_fuerza=0.0, glare=0.3)
if UNO: sc.frame_set(UNO); sc.render.filepath = os.path.join(OUT, 'p%05d.jpg' % UNO); bpy.ops.render.render(write_still=True)
else:
    sc.render.filepath = os.path.join(OUT, ''); sc.render.use_overwrite = False; sc.frame_step = int(os.environ.get('PASO', 1 if bpy.app.version >= (5, 0, 0) else 2))   # cada 2 fotogramas; el montaje interpola
    bpy.ops.render.render(animation=True)
