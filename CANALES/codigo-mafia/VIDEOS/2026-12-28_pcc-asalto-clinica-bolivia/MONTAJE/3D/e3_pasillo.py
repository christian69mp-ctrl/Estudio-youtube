"""E3 · Pasillo de hospital GENÉRICO de noche: luz fría de techo, un fluorescente que parpadea, puerta de habitación al fondo con
una silla de guardia y una gorra/linterna encima (presencia policial sin figuras humanas). Suelo de vinilo con reflejos.
Uso: python3 e3_pasillo.py PCT SPP SALIDA(.png | carpeta) [FRAMES]
"""
import bpy, math, random, sys, os
from mathutils import Vector
A = sys.argv[1:]
PCT = int(A[0]) if A else 50; SPP = int(A[1]) if len(A) > 1 else 16
OUT = A[2] if len(A) > 2 else 'e3.png'; NF = int(A[3]) if len(A) > 3 else 1
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.abspath(os.path.join(HERE, '../../../../../../ESTUDIO/herramientas/cine3d')))
import cine3d as C
random.seed(5)
bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene
def mat(n, col, rough=0.5, metal=0.0, emis=None, es=0.0, coat=0.0):
    m = bpy.data.materials.new(n); m.use_nodes = True; b = m.node_tree.nodes['Principled BSDF']
    b.inputs['Base Color'].default_value = (*col, 1); b.inputs['Roughness'].default_value = rough; b.inputs['Metallic'].default_value = metal
    if emis: b.inputs['Emission Color'].default_value = (*emis, 1); b.inputs['Emission Strength'].default_value = es
    if coat: b.inputs['Coat Weight'].default_value = coat; b.inputs['Coat Roughness'].default_value = 0.05
    return m
def caja(n, size, loc, m, bev=0.0):
    bpy.ops.mesh.primitive_cube_add(size=1, location=loc); o = bpy.context.object; o.name = n
    o.scale = size; bpy.ops.object.transform_apply(scale=True)
    if bev: C.bisel(o, bev, 3)
    o.data.materials.append(m); return o
L, W, H = 40.0, 2.6, 2.9      # pasillo a lo largo de +Y
suelo = mat('vinilo', (0.42, 0.47, 0.48), 0.22, coat=0.6)
nt = suelo.node_tree; N = nt.nodes; b = N['Principled BSDF']
tc = N.new('ShaderNodeTexCoord'); ns = N.new('ShaderNodeTexNoise'); ns.inputs['Scale'].default_value = 3.0; ns.inputs['Detail'].default_value = 10
nt.links.new(tc.outputs['Object'], ns.inputs['Vector']); cr = N.new('ShaderNodeValToRGB'); cr.color_ramp.elements[0].color = (0.33, 0.37, 0.38, 1); cr.color_ramp.elements[1].color = (0.47, 0.52, 0.53, 1)
nt.links.new(ns.outputs['Fac'], cr.inputs['Fac']); nt.links.new(cr.outputs['Color'], b.inputs['Base Color'])
pared = mat('pared', (0.55, 0.62, 0.6), 0.7)
zocalo = mat('zocalo', (0.25, 0.34, 0.36), 0.4)
techo = mat('techo', (0.8, 0.8, 0.78), 0.85)
madera = mat('puerta', (0.55, 0.6, 0.62), 0.45)
metal = mat('metal', (0.6, 0.62, 0.65), 0.3, 1.0)
tubo = mat('tubo', (1, 1, 1), 0.3, emis=(0.85, 0.93, 1.0), es=6)
tubo_off = mat('tubo_off', (0.7, 0.7, 0.7), 0.3, emis=(0.85, 0.93, 1.0), es=0.3)
negro = mat('negro', (0.02, 0.02, 0.025), 0.5)
salida = mat('salida', (0.1, 0.8, 0.3), 0.4, emis=(0.1, 1.0, 0.35), es=6)
caja('suelo', (W, L, 0.1), (0, L / 2, -0.05), suelo)
caja('techo', (W, L, 0.1), (0, L / 2, H + 0.05), techo)
for sx in (-1, 1):
    caja('pared', (0.1, L, H), (sx * (W / 2 + 0.05), L / 2, H / 2), pared)
    caja('zocalo', (0.04, L, 0.15), (sx * (W / 2 - 0.02), L / 2, 0.075), zocalo)
    caja('pasamanos', (0.06, L, 0.05), (sx * (W / 2 - 0.05), L / 2, 0.9), metal, 0.01)
    for k in range(6):                                   # puertas de habitaciones a ambos lados
        y = 4 + k * 6.0 + (1.5 if sx > 0 else 0)
        caja('marco', (0.06, 1.25, 2.15), (sx * (W / 2 - 0.02), y, 1.075), metal, 0.01)
        caja('puerta', (0.05, 1.1, 2.05), (sx * (W / 2 - 0.03), y, 1.03), madera, 0.01)
        caja('ventanuco', (0.055, 0.25, 0.5), (sx * (W / 2 - 0.035), y + 0.3, 1.5), mat('vtn', (0.6, 0.7, 0.75), 0.05, emis=(0.6, 0.75, 0.9), es=0.6 if random.random() < 0.4 else 0.02))
# puerta del fondo (la habitación custodiada) con luz bajo la puerta
caja('pared_fondo', (W + 0.2, 0.1, H), (0, L + 0.05, H / 2), pared)
caja('marco_fondo', (1.45, 0.08, 2.2), (0, L - 0.04, 1.1), metal, 0.01)
caja('puerta_fondo', (1.3, 0.06, 2.1), (0, L - 0.1, 1.05), madera, 0.01)
caja('rendija', (1.2, 0.04, 0.02), (0, L - 0.14, 0.01), mat('rendija', (1, 1, 1), 0.5, emis=(0.8, 0.9, 1), es=25))
bpy.ops.object.light_add(type='POINT', location=(0, L - 0.6, 0.15)); bpy.context.object.data.energy = 15; bpy.context.object.data.color = (0.8, 0.9, 1)
caja('salida', (0.5, 0.04, 0.18), (0, L - 0.15, 2.5), salida)
# silla de guardia junto a la puerta del fondo y una linterna encima
s = caja('asiento', (0.45, 0.45, 0.05), (0.85, L - 1.4, 0.46), negro, 0.02)
caja('respaldo', (0.45, 0.04, 0.45), (0.85, L - 1.2, 0.72), negro, 0.02)
for dx in (-0.2, 0.2):
    for dy in (-0.2, 0.2): caja('pata', (0.025, 0.025, 0.45), (0.85 + dx, L - 1.4 + dy, 0.22), metal)
bpy.ops.mesh.primitive_cylinder_add(vertices=24, radius=0.03, depth=0.26, location=(0.8, L - 1.42, 0.52), rotation=(0, math.radians(90), 0.3))
bpy.context.object.data.materials.append(negro)
# luminarias de techo: cada 4 m; una parpadea
tubos = []
for i in range(10):
    y = 2 + i * 4.0
    caja('pantalla', (0.5, 1.3, 0.06), (0, y, H - 0.02), metal, 0.01)
    on = i in (1, 4, 6, 9)                               # de noche: solo algunas encendidas
    t = caja('tubo', (0.4, 1.2, 0.02), (0, y, H - 0.06), tubo if on else tubo_off); tubos.append(t)
    if not on: continue
    bpy.ops.object.light_add(type='AREA', location=(0, y, H - 0.1), rotation=(0, 0, 0)); l = bpy.context.object
    l.data.size = 0.5; l.data.size_y = 1.2; l.data.shape = 'RECTANGLE'; l.data.energy = 35; l.data.color = (0.8, 0.9, 1.0)
    t['luz'] = l.name
parpadeo = tubos[6]   # encendido; parpadea
w = bpy.data.worlds.new('w'); sc.world = w; w.use_nodes = True; w.node_tree.nodes['Background'].inputs['Strength'].default_value = 0.0
bpy.ops.object.camera_add(location=(0.35, 1.0, 1.55)); cam = bpy.context.object; sc.camera = cam; cam.data.lens = 28
def apuntar(c, t): c.rotation_euler = (Vector(t) - c.location).to_track_quat('-Z', 'Y').to_euler()
apuntar(cam, (0, L, 1.3))
sc.frame_start = 1; sc.frame_end = NF; sc.render.fps = 30
if NF > 1:
    cam.keyframe_insert('location', frame=1); cam.keyframe_insert('rotation_euler', frame=1)
    cam.location = (0.2, 7.0, 1.5); apuntar(cam, (0, L, 1.25)); cam.keyframe_insert('location', frame=NF); cam.keyframe_insert('rotation_euler', frame=NF)
    lp = bpy.data.objects[parpadeo['luz']]
    for f in range(1, NF + 1, 3):                       # parpadeo irregular del fluorescente
        on = random.random() > 0.35
        lp.data.energy = 35 if on else 1; lp.data.keyframe_insert('energy', frame=f)
for ob in bpy.data.objects:
    if ob.type == 'LIGHT': ob.visible_camera = False
C.cine(sc, niebla_fuerza=0.0, glare=0.4, umbral=1.5, look='AgX - Medium High Contrast', exposicion=-0.6, mblur=True)
cam.data.dof.use_dof = True; cam.data.dof.focus_distance = L - 2.0; cam.data.dof.aperture_fstop = 2.2
r = sc.render; r.engine = 'CYCLES'; r.resolution_x = 1920; r.resolution_y = 1080; r.resolution_percentage = PCT
sc.cycles.samples = SPP; sc.cycles.device = 'CPU'; r.image_settings.file_format = 'PNG'
if NF > 1:
    os.makedirs(OUT, exist_ok=True); r.filepath = os.path.join(OUT, 'f_'); bpy.ops.render.render(animation=True)
else:
    r.filepath = OUT; bpy.ops.render.render(write_still=True)
print('RENDER OK', OUT)
