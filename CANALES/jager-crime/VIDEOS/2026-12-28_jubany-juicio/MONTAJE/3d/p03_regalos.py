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
bpy.ops.mesh.primitive_plane_add(size=4, location=(0, 0.6, 1.0), rotation=(math.radians(90), 0, 0)); bpy.context.object.data.materials.append(pared)
# botella de horchata: perfil girado (screw), cristal + líquido blanco cremoso
def torno(nombre, perfil, mat, loc):
    me = bpy.data.meshes.new(nombre); bm = bmesh.new(); vs = [bm.verts.new((r, 0, z)) for r, z in perfil]
    for a, b_ in zip(vs, vs[1:]): bm.edges.new((a, b_))
    bm.to_mesh(me); bm.free(); o = bpy.data.objects.new(nombre, me); bpy.context.collection.objects.link(o); o.location = loc
    sc_ = o.modifiers.new('torno', 'SCREW'); sc_.steps = 64; sc_.render_steps = 96; sc_.use_merge_vertices = True
    so = o.modifiers.new('sol', 'SOLIDIFY'); so.thickness = 0.003
    o.modifiers.new('sub', 'SUBSURF').levels = 2; o.data.materials.append(mat); return o
perfil_bot = [(0.0, 0.0), (0.036, 0.0), (0.040, 0.01), (0.040, 0.16), (0.034, 0.19), (0.016, 0.225), (0.014, 0.255), (0.016, 0.262)]
crist = B.cristal_hueco('cristal')
liquido = B.mat_simple('horchata', (0.93, 0.89, 0.80), rough=0.35)
X1 = -0.12 if modo != 'brik' else -0.6
torno('botella', perfil_bot, crist, (X1, 0.05, 0.0))
bpy.ops.mesh.primitive_cylinder_add(radius=0.0355, depth=0.145, location=(X1, 0.05, 0.078)); lq = bpy.context.object; lq.data.materials.append(liquido)
lq.modifiers.new('b', 'BEVEL').width = 0.004
bpy.ops.mesh.primitive_cylinder_add(radius=0.017, depth=0.02, location=(X1, 0.05, 0.268)); bpy.context.object.data.materials.append(B.mat_simple('tapon', (0.85, 0.84, 0.80), rough=0.3, metal=0.6))
# brik de zumo sin marca (cartón mate color melocotón apagado) con pajita
X2 = 0.16 if modo != 'botella' else 0.8
brik = caja('brik', (X2, 0.06, 0.075), (0.065, 0.042, 0.15), C.pbr('carton', 'plastered_wall_04', escala=6.0, tinte=(0.95, 0.62, 0.36), rough_mult=1.0, bump=0.15), 0.004, 3)
carton2 = B.mat_simple('carton2', (0.80, 0.70, 0.55), rough=0.75)
for s_ in (-1, 1):
    bpy.ops.mesh.primitive_plane_add(size=1, location=(X2, 0.06 + s_ * 0.0105, 0.1615), rotation=(math.radians(s_ * 62), 0, 0)); g = bpy.context.object; g.scale = (0.065, 0.024, 1); g.data.materials.append(carton2)
    g.modifiers.new('so', 'SOLIDIFY').thickness = 0.001
caja('cresta', (X2, 0.06, 0.172), (0.066, 0.004, 0.012), carton2)
caja('costura', (X2 + 0.0326, 0.06, 0.075), (0.0012, 0.044, 0.148), carton2)
# notas dobladas (papel) junto a cada objeto
papel = B.mat_simple('papel', (0.88, 0.85, 0.78), rough=0.85)
def nota(loc, rot_z, ang=18):
    for i, s in enumerate((-1, 1)):
        bpy.ops.mesh.primitive_plane_add(size=1, location=(loc[0], loc[1] + s * 0.018, loc[2] + 0.004), rotation=(math.radians(s * -ang), 0, 0))
        o = bpy.context.object; o.scale = (0.085, 0.037, 1); o.data.materials.append(papel); o.rotation_euler.z = rot_z
        o.modifiers.new('so', 'SOLIDIFY').thickness = 0.0008
nota((X1 + 0.08, -0.02, 0.0), math.radians(-12))
nota((X2 + 0.03, -0.03, 0.0), math.radians(15))
# luz: lámpara tungsteno lateral + recorte frío desde atrás
B.luz_area('lampara', (-0.7, -0.35, 0.55), (math.radians(65), 0, math.radians(-62)), 32, color=(1.0, 0.66, 0.38), tam=0.3)
B.luz_area('recorte', (0.5, 0.45, 0.35), (math.radians(75), 0, math.radians(140)), 14, color=(0.75, 0.82, 1.0), tam=0.4)
foco_obj = bpy.data.objects['botella'] if modo != 'brik' else brik
lookx = {'botella': X1 + 0.03, 'brik': X2}.get(modo, 0.02)
cam, _ = B.camara((lookx + 0.10, -0.72, 0.30), (lookx, 0.02, 0.12), lente=50 if modo == '' or modo == 'previa' else 65)
B.acabado(sc, cam, foco=foco_obj, fstop=2.8, exposicion=-0.7, muestras=64 if modo == 'previa' else 320, res=(640, 360) if modo == 'previa' else (1920, 1080))
B.render(sc, args[0])
