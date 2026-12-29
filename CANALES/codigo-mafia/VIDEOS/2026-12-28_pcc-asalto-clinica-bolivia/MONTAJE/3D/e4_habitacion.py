"""E4 · Habitación de hospital GENÉRICA de noche: paciente de espaldas con la cabeza vendada (sin cara) bajo la manta,
monitor de constantes sin marca, gotero, ventana con lluvia. Travelling lento desde la puerta.
Uso: python3 e4_habitacion.py PCT SPP SALIDA(.png | carpeta) [FRAMES]
"""
import bpy, math, random, sys, os
from mathutils import Vector
A = sys.argv[1:]
PCT = int(A[0]) if A else 50; SPP = int(A[1]) if len(A) > 1 else 16
OUT = A[2] if len(A) > 2 else 'e4.png'; NF = int(A[3]) if len(A) > 3 else 1
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.abspath(os.path.join(HERE, '../../../../../../ESTUDIO/herramientas/cine3d')))
import cine3d as C
random.seed(9)
bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene
def mat(n, col, rough=0.5, metal=0.0, emis=None, es=0.0, coat=0.0):
    m = bpy.data.materials.new(n); m.use_nodes = True; b = m.node_tree.nodes['Principled BSDF']
    b.inputs['Base Color'].default_value = (*col, 1); b.inputs['Roughness'].default_value = rough; b.inputs['Metallic'].default_value = metal
    if emis: b.inputs['Emission Color'].default_value = (*emis, 1); b.inputs['Emission Strength'].default_value = es
    if coat: b.inputs['Coat Weight'].default_value = coat; b.inputs['Coat Roughness'].default_value = 0.05
    return m
def caja(n, size, loc, m, bev=0.0, rot=(0, 0, 0)):
    bpy.ops.mesh.primitive_cube_add(size=1, location=loc, rotation=rot); o = bpy.context.object; o.name = n
    o.scale = size; bpy.ops.object.transform_apply(scale=True)
    if bev: C.bisel(o, bev, 3)
    o.data.materials.append(m); return o
def tela(n, size, loc, m, fuerza=0.08, sub=5):
    """Manta/sábana: plano subdividido con desplazamiento de ruido (pliegues) y suavizado."""
    bpy.ops.mesh.primitive_grid_add(x_subdivisions=60, y_subdivisions=40, size=1, location=loc); o = bpy.context.object; o.name = n
    o.scale = (size[0], size[1], 1); bpy.ops.object.transform_apply(scale=True)
    tx = bpy.data.textures.new(n + '_t', 'CLOUDS'); tx.noise_scale = 0.35
    dm = o.modifiers.new('d', 'DISPLACE'); dm.texture = tx; dm.strength = fuerza
    o.modifiers.new('s', 'SUBSURF').render_levels = 2; bpy.ops.object.shade_smooth(); o.data.materials.append(m); return o
X, Y, Z = 4.2, 5.0, 2.8
suelo = mat('suelo', (0.38, 0.42, 0.42), 0.25, coat=0.5); pared = mat('pared', (0.55, 0.6, 0.58), 0.75)
caja('suelo', (X, Y, 0.1), (0, 0, -0.05), suelo); caja('techo', (X, Y, 0.1), (0, 0, Z + 0.05), pared)
caja('pared_f', (X, 0.1, Z), (0, Y / 2, Z / 2), pared); caja('pared_i', (0.1, Y, Z), (-X / 2, 0, Z / 2), pared)
caja('pared_d', (0.1, Y, Z), (X / 2, 0, Z / 2), pared)
# ventana con lluvia (pared derecha)
cristal_lluvia = mat('cristal_lluvia', (0.05, 0.08, 0.12), 0.1, emis=(0.18, 0.26, 0.4), es=0.8)
nt = cristal_lluvia.node_tree; N = nt.nodes; b = N['Principled BSDF']
tc = N.new('ShaderNodeTexCoord'); wv = N.new('ShaderNodeTexWave'); wv.wave_type = 'BANDS'; wv.bands_direction = 'Z'; wv.inputs['Scale'].default_value = 40; wv.inputs['Distortion'].default_value = 25
nt.links.new(tc.outputs['Object'], wv.inputs['Vector']); bu = N.new('ShaderNodeBump'); bu.inputs['Strength'].default_value = 0.4
nt.links.new(wv.outputs['Fac'], bu.inputs['Height']); nt.links.new(bu.outputs['Normal'], b.inputs['Normal'])
caja('ventana', (0.05, 1.6, 1.3), (X / 2 - 0.06, 0.6, 1.6), cristal_lluvia)
marco = mat('marco', (0.75, 0.77, 0.78), 0.4)
for dz in (-0.68, 0.68): caja('marco_h', (0.08, 1.7, 0.06), (X / 2 - 0.08, 0.6, 1.6 + dz), marco)
for dy in (-0.83, 0.83): caja('marco_v', (0.08, 0.06, 1.42), (X / 2 - 0.08, 0.6 + dy, 1.6), marco)
bpy.ops.object.light_add(type='AREA', location=(X / 2 - 0.3, 0.6, 1.6), rotation=(0, math.radians(-90), 0)); l = bpy.context.object
l.data.size = 1.5; l.data.energy = 60; l.data.color = (0.55, 0.7, 1.0)
# cama
metal = mat('metal', (0.65, 0.67, 0.7), 0.3, 1.0); colchon = mat('colchon', (0.75, 0.8, 0.82), 0.7)
caja('somier', (1.0, 2.1, 0.12), (-0.3, 0.6, 0.55), metal, 0.02)
for dx in (-0.48, 0.48):
    for dy in (-1.0, 1.0): caja('pata', (0.05, 0.05, 0.5), (-0.3 + dx, 0.6 + dy, 0.27), metal)
caja('cabecero', (1.05, 0.06, 0.55), (-0.3, 1.68, 0.9), metal, 0.03)
caja('colchon', (0.95, 2.0, 0.16), (-0.3, 0.6, 0.69), colchon, 0.06)
manta = mat('manta', (0.62, 0.7, 0.76), 0.85)
caja('almohada', (0.6, 0.38, 0.14), (-0.3, 1.42, 0.82), mat('almohada', (0.88, 0.9, 0.9), 0.8), 0.06)
# cuerpo bajo la manta: la manta se «encoge» sobre un volumen oculto (colchón + cuerpo) con Shrinkwrap -> caída real de tela
proxy = []
for (dy, sx, sz) in ((0.55, 0.46, 0.30), (0.05, 0.42, 0.26), (-0.45, 0.36, 0.2), (-0.85, 0.3, 0.16)):
    bpy.ops.mesh.primitive_uv_sphere_add(radius=1, location=(-0.32, 0.6 + dy, 0.77)); o = bpy.context.object
    o.scale = (sx * 0.5, 0.34, sz * 0.6); proxy.append(o)
bpy.ops.mesh.primitive_cube_add(size=1, location=(-0.3, 0.6, 0.69)); cp = bpy.context.object; cp.scale = (0.95, 2.0, 0.16); proxy.append(cp)
bpy.ops.object.select_all(action='DESELECT')
for o in proxy: o.select_set(True)
bpy.context.view_layer.objects.active = proxy[0]; bpy.ops.object.join(); vol = bpy.context.object; vol.hide_render = True
bpy.ops.mesh.primitive_grid_add(x_subdivisions=80, y_subdivisions=90, size=1, location=(-0.3, 0.45, 1.3)); mt = bpy.context.object
mt.scale = (1.25, 1.7, 1); bpy.ops.object.transform_apply(scale=True)
sw = mt.modifiers.new('sw', 'SHRINKWRAP'); sw.target = vol; sw.wrap_method = 'NEAREST_SURFACEPOINT'; sw.offset = 0.025
tx = bpy.data.textures.new('pliegues', 'CLOUDS'); tx.noise_scale = 0.18
dm = mt.modifiers.new('d', 'DISPLACE'); dm.texture = tx; dm.strength = 0.03
mt.modifiers.new('sm', 'SMOOTH').iterations = 6
mt.modifiers.new('s', 'SUBSURF').render_levels = 2; mt.modifiers.new('so', 'SOLIDIFY').thickness = 0.01
bpy.ops.object.shade_smooth(); mt.data.materials.append(manta)
bpy.ops.mesh.primitive_uv_sphere_add(radius=0.12, location=(-0.28, 1.33, 1.0)); cab = bpy.context.object; cab.scale = (0.85, 1.0, 0.92)
bpy.ops.object.shade_smooth(); vend = mat('venda', (0.92, 0.92, 0.9), 0.85); cab.data.materials.append(vend)
tv = bpy.data.textures.new('venda_t', 'STUCCI'); tv.noise_scale = 0.03; dm = cab.modifiers.new('d', 'DISPLACE'); dm.texture = tv; dm.strength = 0.006
# monitor de constantes sin marca, con pantalla generada
bpy.ops.mesh.primitive_cylinder_add(vertices=16, radius=0.02, depth=1.5, location=(0.55, 1.55, 0.75)); bpy.context.object.data.materials.append(metal)
caja('monitor', (0.42, 0.12, 0.32), (0.55, 1.5, 1.55), mat('carcasa', (0.18, 0.19, 0.2), 0.4), 0.02, rot=(0, 0, math.radians(18)))
pm = bpy.data.materials.new('pantalla'); pm.use_nodes = True; pn = pm.node_tree.nodes; pb = pn['Principled BSDF']
ti = pn.new('ShaderNodeTexImage')
SEQ = os.path.join(HERE, 'pantalla_seq', 'pant_0001.png')      # secuencia animada (pantalla_ecg.py): barrido + 72 -> 73
if os.path.exists(SEQ):
    ti.image = bpy.data.images.load(SEQ); ti.image.source = 'SEQUENCE'
    ti.image_user.frame_duration = max(NF, 1); ti.image_user.frame_start = 1; ti.image_user.frame_offset = 0; ti.image_user.use_auto_refresh = True
    if NF == 1: ti.image_user.frame_offset = 39
else:
    ti.image = bpy.data.images.load(os.path.join(HERE, 'monitor_pantalla.png'))
pm.node_tree.links.new(ti.outputs['Color'], pb.inputs['Emission Color']); pb.inputs['Emission Strength'].default_value = 2.0; pb.inputs['Base Color'].default_value = (0, 0, 0, 1)
bpy.ops.mesh.primitive_plane_add(size=1, location=(0.55, 1.5, 1.55), rotation=(math.radians(90), 0, math.radians(18))); pl = bpy.context.object
pl.scale = (0.36, 0.25, 1); bpy.ops.object.transform_apply(scale=True)
pl.location = Vector((math.sin(math.radians(18)), -math.cos(math.radians(18)), 0)) * 0.09
pl.data.materials.append(pm)
bpy.ops.object.light_add(type='AREA', location=Vector((0.55, 1.5, 1.55)) + pl.location * 3, rotation=(math.radians(-90), 0, math.radians(18))); lm = bpy.context.object
lm.data.size = 0.35; lm.data.energy = 6; lm.data.color = (0.4, 1.0, 0.6)
# gotero
bpy.ops.mesh.primitive_cylinder_add(vertices=16, radius=0.015, depth=1.9, location=(-1.0, 1.3, 0.95)); bpy.context.object.data.materials.append(metal)
caja('bolsa', (0.12, 0.04, 0.2), (-1.0, 1.3, 1.75), mat('bolsa', (0.85, 0.9, 0.92), 0.1, coat=1.0), 0.02)
# gotero en primer término (desenfocado): bolsa de suero, cámara de goteo y vía que cae fuera de cuadro
bolsa_m = mat('bolsa_fg', (0.9, 0.93, 0.95), 0.08, coat=1.0)
bpy.ops.mesh.primitive_uv_sphere_add(radius=1, location=(0.72, 0.62, 1.78)); bg = bpy.context.object; bg.scale = (0.07, 0.025, 0.13)
bpy.ops.object.transform_apply(scale=True); bpy.ops.object.shade_smooth(); bg.data.materials.append(bolsa_m)
bpy.ops.mesh.primitive_cylinder_add(vertices=16, radius=0.012, depth=0.09, location=(0.72, 0.62, 1.6)); bpy.context.object.data.materials.append(bolsa_m)
cv = bpy.data.curves.new('via', 'CURVE'); cv.dimensions = '3D'; cv.bevel_depth = 0.0035; sp = cv.splines.new('BEZIER'); sp.bezier_points.add(2)
for bp, co in zip(sp.bezier_points, [(0.72, 0.62, 1.55), (0.66, 0.6, 1.15), (0.78, 0.5, 0.7)]):
    bp.co = co; bp.handle_left_type = bp.handle_right_type = 'AUTO'
via = bpy.data.objects.new('via', cv); sc.collection.objects.link(via); via.data.materials.append(bolsa_m)
bpy.ops.mesh.primitive_cylinder_add(vertices=16, radius=0.012, depth=2.0, location=(0.62, 0.66, 1.0)); bpy.context.object.data.materials.append(metal)
caja('gancho', (0.12, 0.015, 0.015), (0.67, 0.64, 1.93), metal)
# luz tenue de pared sobre el cabecero (cálida, muy baja)
bpy.ops.object.light_add(type='AREA', location=(-0.3, 2.35, 1.9), rotation=(math.radians(-60), 0, 0)); l = bpy.context.object
l.data.size = 0.6; l.data.energy = 10; l.data.color = (1, 0.8, 0.6)
w = bpy.data.worlds.new('w'); sc.world = w; w.use_nodes = True; w.node_tree.nodes['Background'].inputs['Strength'].default_value = 0.0
# cámara desde la puerta (esquina opuesta), travelling lento hacia la cama; ve al paciente de espaldas
# v2 (29/12): la vista general delataba la cabeza (esfera) y la manta (losa) -> plano cerrado al monitor, cama desenfocada en primer término
bpy.ops.object.camera_add(location=(1.35, -0.3, 1.5)); cam = bpy.context.object; sc.camera = cam; cam.data.lens = 50
def apuntar(c, t): c.rotation_euler = (Vector(t) - c.location).to_track_quat('-Z', 'Y').to_euler()
objetivo = (0.62, 1.5, 1.42); apuntar(cam, objetivo)
sc.frame_start = 1; sc.frame_end = NF; sc.render.fps = 30
if NF > 1:
    cam.keyframe_insert('location', frame=1); cam.keyframe_insert('rotation_euler', frame=1)
    cam.location = (1.15, 0.2, 1.5); apuntar(cam, objetivo); cam.keyframe_insert('location', frame=NF); cam.keyframe_insert('rotation_euler', frame=NF)
for ob in bpy.data.objects:
    if ob.type == 'LIGHT': ob.visible_camera = False   # las luces de área no se ven en cámara
C.cine(sc, niebla_fuerza=0.0, glare=0.4, umbral=1.5, look='AgX - Medium High Contrast', exposicion=0.2, mblur=True)
cam.data.dof.use_dof = True; bpy.ops.object.empty_add(location=Vector((0.55, 1.5, 1.55)) + pl.location); foco = bpy.context.object
cam.data.dof.focus_object = foco; cam.data.dof.aperture_fstop = 1.6
r = sc.render; r.engine = 'CYCLES'; r.resolution_x = 1920; r.resolution_y = 1080; r.resolution_percentage = PCT
sc.cycles.samples = SPP; sc.cycles.device = 'CPU'; r.image_settings.file_format = 'PNG'
if NF > 1:
    os.makedirs(OUT, exist_ok=True); r.filepath = os.path.join(OUT, 'f_'); r.use_overwrite = False; bpy.ops.render.render(animation=True)
else:
    r.filepath = OUT; bpy.ops.render.render(write_still=True)
print('RENDER OK', OUT)
