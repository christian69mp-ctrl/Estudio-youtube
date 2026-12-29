"""#3/#10/#13 · Los dos «regalos» anónimos (RECREACIÓN): botella de horchata de cristal sin marca con una nota doblada, y brik de zumo sin marca
con otra nota, sobre un mostrador de madera de noche, lámpara tungsteno. Uso: blender -b --python p03_regalos.py -- salida.png [previa|botella|brik]"""
import bpy, bmesh, math, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import hp3d_base as B
args = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else ['p03.png']
modo = args[1] if len(args) > 1 else ''
sc = B.limpiar(); C = B.C
B.mundo_oscuro(sc, (0.006, 0.004, 0.003), 1.0)
def caja(nombre, loc, dim, mat, bev=0.0, seg=4, rot=(0, 0, 0)):
    bpy.ops.mesh.primitive_cube_add(size=1, location=loc, rotation=rot); o = bpy.context.object; o.name = nombre; o.scale = dim
    bpy.ops.object.transform_apply(scale=True)
    if bev: m = o.modifiers.new('bev', 'BEVEL'); m.width = bev; m.segments = seg
    o.data.materials.append(mat); return o
madera = C.pbr('madera', 'wood_table_001', escala=1.5, tinte=(0.85, 0.72, 0.58), rough_mult=0.9, bump=0.4)
caja('mostrador', (0, 0, -0.025), (2.0, 1.0, 0.05), madera, 0.006)
pared = C.pbr('pared', 'plastered_wall_04', escala=1.0, tinte=(0.55, 0.47, 0.40), rough_mult=1.0, bump=0.5)
bpy.ops.mesh.primitive_plane_add(size=4, location=(0, 0.6, 1.0), rotation=(math.radians(90), 0, 0)); bpy.context.object.scale = (3, 1, 1); bpy.context.object.data.materials.append(pared)
# botella de horchata: perfil girado (screw), cristal + líquido blanco cremoso
def torno(nombre, perfil, mat, loc, espesor=0.003):
    me = bpy.data.meshes.new(nombre); bm = bmesh.new(); vs = [bm.verts.new((r, 0, z)) for r, z in perfil]
    for a, b_ in zip(vs, vs[1:]): bm.edges.new((a, b_))
    bm.to_mesh(me); bm.free(); o = bpy.data.objects.new(nombre, me); bpy.context.collection.objects.link(o); o.location = loc
    sc_ = o.modifiers.new('torno', 'SCREW'); sc_.steps = 96; sc_.render_steps = 128; sc_.use_merge_vertices = True; sc_.use_smooth_shade = True
    if espesor: so = o.modifiers.new('sol', 'SOLIDIFY'); so.thickness = espesor
    o.modifiers.new('sub', 'SUBSURF').levels = 2; o.data.materials.append(mat); return o
perfil_bot = [(0.0, 0.0), (0.036, 0.0), (0.040, 0.01), (0.040, 0.16), (0.034, 0.19), (0.016, 0.225), (0.014, 0.255), (0.016, 0.262)]
crist = B.cristal_hueco('cristal')
liquido = B.mat_simple('horchata', (0.93, 0.89, 0.80), rough=0.35)
X1 = -0.12 if modo != 'brik' else -0.6
torno('botella', perfil_bot, crist, (X1, 0.05, 0.0))
bl = liquido.node_tree.nodes['Principled BSDF']; bl.inputs['Subsurface Weight'].default_value = 0.8; bl.inputs['Subsurface Radius'].default_value = (0.02, 0.015, 0.01); bl.inputs['Roughness'].default_value = 0.15
torno('liquido', [(0.0, 0.004), (0.0345, 0.004), (0.0358, 0.012), (0.0358, 0.146), (0.0352, 0.1495), (0.030, 0.1505), (0.0, 0.1505)], liquido, (X1, 0.05, 0.0), espesor=0)
# etiqueta de papel sin marca (banda abierta, UV cilíndrica)
bpy.ops.mesh.primitive_cylinder_add(vertices=128, radius=0.0408, depth=0.05, end_fill_type='NOTHING', location=(X1, 0.05, 0.085), rotation=(0, 0, math.radians(12)))
eti = bpy.context.object; B.suavizar(eti); eti.data.materials.append(B.mat_imagen('etiqueta', os.path.join(os.path.dirname(os.path.abspath(__file__)), 'tex_etiqueta.png'), rough=0.75))
bpy.ops.mesh.primitive_cylinder_add(vertices=64, radius=0.0172, depth=0.02, location=(X1, 0.05, 0.268)); tp = bpy.context.object; B.suavizar(tp); tp.modifiers.new('b', 'BEVEL').width = 0.0015
tp.data.materials.append(C.metal_cepillado('tapon', (0.80, 0.79, 0.76), rough=0.3, aniso=0.6))
# brik de zumo sin marca (cartón mate color melocotón apagado) con pajita
X2 = 0.16 if modo != 'botella' else 0.8
brik = caja('brik', (X2, 0.06, 0.075), (0.065, 0.042, 0.15), C.pbr('carton', 'plastered_wall_04', escala=6.0, tinte=(0.95, 0.62, 0.36), rough_mult=1.0, bump=0.15), 0.004, 3)
carton2 = B.mat_simple('carton2', (0.80, 0.70, 0.55), rough=0.75)
for s_ in (-1, 1):
    bpy.ops.mesh.primitive_plane_add(size=1, location=(X2, 0.06 + s_ * 0.0105, 0.1615), rotation=(math.radians(s_ * 62), 0, 0)); g = bpy.context.object; g.scale = (0.065, 0.024, 1); g.data.materials.append(carton2)
    g.modifiers.new('so', 'SOLIDIFY').thickness = 0.001
caja('cresta', (X2, 0.06, 0.172), (0.066, 0.004, 0.012), carton2)
TB = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'tex_brik.png'); mb = B.mat_imagen('brik_cara', TB, rough=0.55)
for nm, loc_, rot_, sc2 in (('cara_f', (X2, 0.06 - 0.0212, 0.075), (math.radians(90), 0, 0), (0.063, 0.146, 1)), ('cara_l', (X2 - 0.0327, 0.06, 0.075), (math.radians(90), 0, math.radians(-90)), (0.041, 0.146, 1))):
    bpy.ops.mesh.primitive_plane_add(size=1, location=loc_, rotation=rot_); cf = bpy.context.object; cf.scale = sc2; cf.data.materials.append(mb)
caja('costura', (X2 + 0.0326, 0.06, 0.075), (0.0012, 0.044, 0.148), carton2)
# notas dobladas (papel) junto a cada objeto
papel = B.mat_imagen('papel', os.path.join(os.path.dirname(os.path.abspath(__file__)), 'tex_nota.png'), rough=0.85, sss=0.15)
def nota(loc, rot_z, ang=38):
    for i, s in enumerate((-1, 1)):
        bpy.ops.mesh.primitive_plane_add(size=1, location=(loc[0], loc[1] + s * 0.018, loc[2] + 0.004), rotation=(math.radians(s * -ang), 0, 0))
        o = bpy.context.object; o.scale = (0.085, 0.037, 1); o.data.materials.append(papel); o.rotation_euler.z = rot_z
        sd = o.modifiers.new('sd', 'SUBSURF'); sd.levels = 3; sd.subdivision_type = 'SIMPLE'
        bd = o.modifiers.new('bd', 'SIMPLE_DEFORM'); bd.deform_method = 'BEND'; bd.angle = math.radians(s * 14); bd.deform_axis = 'X'
        o.modifiers.new('so', 'SOLIDIFY').thickness = 0.0008
nota((X1 + 0.08, -0.02, 0.0), math.radians(-12))
nota((X2 + 0.03, -0.03, 0.0), math.radians(15))
# luz: lámpara tungsteno lateral + recorte frío desde atrás
B.luz_area('lampara', (-0.7, -0.35, 0.55), (math.radians(65), 0, math.radians(-62)), 32, color=(1.0, 0.66, 0.38), tam=0.3)
B.luz_area('recorte', (0.5, 0.45, 0.35), (math.radians(75), 0, math.radians(140)), 14, color=(0.75, 0.82, 1.0), tam=0.4)
foco_obj = bpy.data.objects['botella'] if modo != 'brik' else brik
lookx = {'botella': X1 + 0.03, 'brik': X2}.get(modo, 0.02)
cam, _ = B.camara((lookx + 0.10, -0.86, 0.36), (lookx, 0.02, 0.13), lente=50 if modo == '' or modo == 'previa' else 65)
B.acabado(sc, cam, foco=foco_obj, fstop=2.8, exposicion=-0.7, muestras=64 if modo == 'previa' else 320, res=(640, 360) if modo == 'previa' else (1920, 1080))
B.render(sc, args[0])
