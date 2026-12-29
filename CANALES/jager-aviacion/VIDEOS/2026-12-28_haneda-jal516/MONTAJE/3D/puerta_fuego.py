"""Haneda · plano 3D n.º 6 (PLANOS_3D.md, reordenado por Operaciones 29/12): una puerta de pasaje vista desde DENTRO de la cabina,
a oscuras y con humo; por el ojo de buey de la puerta se ve fuego naranja justo fuera (se entiende por qué no se puede abrir).
Sin librea, sin logos, sin textos legibles. RECREACIÓN (se rotula en el montaje). Medidas aproximadas e ilustrativas.
Blender 5.3 como módulo de Python (pip install bpy==5.3.1), Cycles CPU + OIDN, acabado cine3d.
Uso: python puerta_fuego.py salida_dir [f_ini f_fin] [ancho alto muestras]
"""
import math, os, sys
import bpy, bmesh

sys.path.insert(0, '/home/user/Estudio-youtube/ESTUDIO/herramientas/cine3d')
import cine3d as C

a = sys.argv[1:]
OUT = a[0] if a else '/tmp/puerta'
F0 = int(a[1]) if len(a) > 1 else 1
F1 = int(a[2]) if len(a) > 2 else 100
RX = int(a[3]) if len(a) > 3 else 1280
RY = int(a[4]) if len(a) > 4 else 720
SPP = int(a[5]) if len(a) > 5 else 16
B3D = '/tmp/claude-0/s/681878284490/scratchpad/haneda/b3d'
FUEGO = os.environ.get('FUEGO_SEQ', f'{B3D}/seq_fuego2/f_0001.jpg')
NFR = 165

bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene
sc.render.engine = 'CYCLES'; sc.cycles.device = 'CPU'; sc.cycles.samples = SPP
sc.render.resolution_x, sc.render.resolution_y = RX, RY; sc.render.fps = 30
sc.frame_start, sc.frame_end = F0, F1


def principled(nombre, color, rough=0.5, metal=0.0):
    m = bpy.data.materials.new(nombre); m.use_nodes = True
    b = m.node_tree.nodes['Principled BSDF']
    b.inputs['Base Color'].default_value = (*color, 1); b.inputs['Roughness'].default_value = rough; b.inputs['Metallic'].default_value = metal
    return m


def panel(nombre, color):
    m = principled(nombre, color, 0.5)
    N = m.node_tree.nodes; L = m.node_tree.links; b = N['Principled BSDF']
    nz = N.new('ShaderNodeTexNoise'); nz.inputs['Scale'].default_value = 900; nz.inputs['Detail'].default_value = 6
    bp = N.new('ShaderNodeBump'); bp.inputs['Strength'].default_value = 0.05
    L.new(nz.outputs['Fac'], bp.inputs['Height']); L.new(bp.outputs['Normal'], b.inputs['Normal'])
    sm = N.new('ShaderNodeTexNoise'); sm.inputs['Scale'].default_value = 3; mr = N.new('ShaderNodeMapRange')
    mr.inputs['To Min'].default_value = 0.35; mr.inputs['To Max'].default_value = 0.65
    L.new(sm.outputs['Fac'], mr.inputs['Value']); L.new(mr.outputs['Result'], b.inputs['Roughness'])
    return m


def caja_redondeada(nombre, loc, w, d, h, r, mat, eje='Y'):
    """Rectángulo redondeado extruido: solo se redondean las 4 aristas paralelas al eje de profundidad."""
    bpy.ops.mesh.primitive_cube_add(size=1, location=loc); o = bpy.context.object; o.name = nombre
    o.scale = (w, d, h); bpy.ops.object.transform_apply(scale=True)
    bm = bmesh.new(); bm.from_mesh(o.data)
    i = 'XYZ'.index(eje)
    ed = [e for e in bm.edges if abs((e.verts[0].co - e.verts[1].co).normalized()[i]) > 0.99]
    bmesh.ops.bevel(bm, geom=ed, offset=r, segments=12, affect='EDGES', profile=0.5); bm.to_mesh(o.data); bm.free()
    if mat: o.data.materials.append(mat)
    for p in o.data.polygons: p.use_smooth = True
    return o


def cubo(nombre, loc, dim, mat, bisel=0.01, seg=3):
    bpy.ops.mesh.primitive_cube_add(size=1, location=loc); o = bpy.context.object; o.name = nombre
    o.scale = dim; bpy.ops.object.transform_apply(scale=True)
    if bisel:
        bv = o.modifiers.new('b', 'BEVEL'); bv.width = bisel; bv.segments = seg
    o.data.materials.append(mat); bpy.ops.object.shade_smooth()
    return o


def booleano(obj, cortador):
    bo = obj.modifiers.new('h', 'BOOLEAN'); bo.object = cortador; bo.operation = 'DIFFERENCE'
    bpy.context.view_layer.objects.active = obj; bpy.ops.object.modifier_apply(modifier='h')


def mat_llamas(fuerza=5.0):
    m = bpy.data.materials.new('llamas'); m.use_nodes = True
    N = m.node_tree.nodes; L = m.node_tree.links
    for n in list(N): N.remove(n)
    out = N.new('ShaderNodeOutputMaterial'); em = N.new('ShaderNodeEmission'); tx = N.new('ShaderNodeTexImage')
    img = bpy.data.images.load(FUEGO); img.source = 'SEQUENCE'; tx.image = img
    tx.image_user.frame_duration = NFR; tx.image_user.use_auto_refresh = True; tx.image_user.use_cyclic = True
    bw = N.new('ShaderNodeRGBToBW'); cr = N.new('ShaderNodeValToRGB'); r = cr.color_ramp
    r.elements[0].position = 0.08; r.elements[0].color = (0.05, 0.005, 0, 1)
    r.elements[1].position = 0.95; r.elements[1].color = (1.0, 0.92, 0.75, 1)
    for p, c in ((0.25, (0.35, 0.03, 0.0, 1)), (0.5, (1.0, 0.25, 0.02, 1)), (0.75, (1.0, 0.62, 0.12, 1))):
        e = r.elements.new(p); e.color = c
    fz = N.new('ShaderNodeMath'); fz.operation = 'MULTIPLY'; fz.inputs[1].default_value = fuerza
    ad = N.new('ShaderNodeMath'); ad.operation = 'ADD'; ad.inputs[1].default_value = 0.15     # nunca negro del todo: fuego detrás
    L.new(tx.outputs['Color'], bw.inputs['Color']); L.new(bw.outputs['Val'], cr.inputs['Fac'])
    L.new(cr.outputs['Color'], em.inputs['Color']); L.new(bw.outputs['Val'], fz.inputs[0]); L.new(fz.outputs[0], ad.inputs[0])
    L.new(ad.outputs[0], em.inputs['Strength']); L.new(em.outputs['Emission'], out.inputs['Surface'])
    return m


PANEL = panel('panel', (0.55, 0.53, 0.49)); PUERTA = panel('puerta', (0.6, 0.58, 0.54))
GRIS = principled('gris', (0.18, 0.18, 0.19), 0.35, 0.6); JUNTA = principled('junta', (0.04, 0.04, 0.04), 0.8)
CRIST = bpy.data.materials.new('cristal'); CRIST.use_nodes = True
cb = CRIST.node_tree.nodes['Principled BSDF']; cb.inputs['Transmission Weight'].default_value = 1.0; cb.inputs['Roughness'].default_value = 0.05; cb.inputs['IOR'].default_value = 1.49
MOQ = principled('moqueta', (0.035, 0.04, 0.055), 0.95)
PLACA = principled('placa', (0.35, 0.34, 0.32), 0.6)

# ---------------- pared lateral con el hueco de la puerta (x = eje del avión; pared en y = 0; cabina en y < 0)
DW, DH, DZ = 1.07, 1.93, 1.0                                      # hueco de puerta aprox. 1,07 × 1,93 m
pared = cubo('pared', (0, 0.05, 1.25), (5.0, 0.1, 2.6), PANEL, bisel=0)
hueco = caja_redondeada('hueco', (0, 0.05, DZ), DW, 0.4, DH, 0.2, None)
booleano(pared, hueco); hueco.hide_render = True; hueco.hide_viewport = True
# marco (junta negra + moldura) alrededor del hueco
marco = caja_redondeada('marco', (0, -0.005, DZ), DW + 0.14, 0.03, DH + 0.14, 0.26, PANEL)
corte = caja_redondeada('corte', (0, -0.005, DZ), DW + 0.01, 0.2, DH + 0.01, 0.2, None)
booleano(marco, corte); corte.hide_render = True
bv = marco.modifiers.new('b', 'BEVEL'); bv.width = 0.008; bv.segments = 3
# hoja de la puerta, algo hundida respecto a la pared
hoja = caja_redondeada('hoja', (0, 0.07, DZ), DW - 0.02, 0.06, DH - 0.02, 0.19, PUERTA)
junta = caja_redondeada('junta', (0, 0.095, DZ), DW + 0.005, 0.04, DH + 0.005, 0.2, JUNTA)
cj = caja_redondeada('cj', (0, 0.095, DZ), DW - 0.05, 0.2, DH - 0.05, 0.17, None); booleano(junta, cj); cj.hide_render = True   # la junta es solo el contorno
# ojo de buey de la puerta (redondo), con marco
OZ = DZ + 0.52
bpy.ops.mesh.primitive_cylinder_add(vertices=64, radius=0.115, depth=0.4, location=(0, 0.07, OZ), rotation=(math.pi / 2, 0, 0)); ojo = bpy.context.object
booleano(hoja, ojo); ojo.hide_render = True
bpy.ops.mesh.primitive_torus_add(major_radius=0.13, minor_radius=0.025, location=(0, 0.035, OZ), rotation=(math.pi / 2, 0, 0)); aro = bpy.context.object
aro.data.materials.append(PANEL); bpy.ops.object.shade_smooth()
bpy.ops.mesh.primitive_cylinder_add(vertices=64, radius=0.118, depth=0.008, location=(0, 0.09, OZ), rotation=(math.pi / 2, 0, 0)); vid = bpy.context.object
vid.data.materials.append(CRIST)
# palanca de apertura (barra con su pivote) y placa de instrucciones sin texto; asidero junto a la puerta
cubo('pivote', (0.18, 0.025, DZ + 0.05), (0.12, 0.05, 0.12), GRIS, bisel=0.02)
bpy.ops.mesh.primitive_cylinder_add(vertices=24, radius=0.02, depth=0.62, location=(-0.08, 0.0, DZ + 0.0), rotation=(0, math.radians(80), 0)); pal = bpy.context.object
pal.data.materials.append(GRIS); bpy.ops.object.shade_smooth()
cubo('placa', (0, 0.035, DZ - 0.42), (0.34, 0.01, 0.22), PLACA, bisel=0.005)
cubo('ventana_aviso', (0.3, 0.035, DZ + 0.32), (0.12, 0.012, 0.07), principled('aviso', (0.03, 0.03, 0.03), 0.2), bisel=0.004)
bpy.ops.mesh.primitive_cylinder_add(vertices=24, radius=0.016, depth=0.9, location=(-0.72, -0.05, DZ + 0.25)); asa = bpy.context.object
asa.data.materials.append(GRIS); bpy.ops.object.shade_smooth()
cubo('suelo', (0, -1.6, -0.01), (6.0, 3.4, 0.02), MOQ, bisel=0)
cubo('techo', (0, -1.6, 2.45), (6.0, 3.4, 0.04), PANEL, bisel=0)
# asiento plegable de tripulante en el mamparo de al lado (plegado)
cubo('asiento_tcp', (1.05, -0.12, 1.05), (0.42, 0.14, 0.55), principled('tela_tcp', (0.03, 0.035, 0.05), 0.95), bisel=0.04)

# ---------------- fuera: fuego justo debajo y delante de la puerta (se ve por el ojo de buey)
bpy.ops.mesh.primitive_plane_add(size=1, location=(-1.1, 2.0, OZ - 0.2), rotation=(math.pi / 2, 0, 0)); fu = bpy.context.object
fu.scale = (2.6, 2.6, 1); fu.data.materials.append(mat_llamas())

# ---------------- luz: el naranja entra por el ojo de buey (cono sobre el suelo y la pared), relleno frío de emergencia, humo
bpy.ops.object.light_add(type='SPOT', location=(0, -0.02, OZ)); lo = bpy.context.object
lo.rotation_euler = (math.radians(-62), 0, 0); lo.data.spot_size = math.radians(70); lo.data.spot_blend = 0.6
lo.data.color = (1.0, 0.42, 0.1); lo.data.energy = 90; lo.data.shadow_soft_size = 0.11; lo.visible_camera = False
d = lo.data.driver_add('energy'); d.driver.expression = '90 * (1 + 0.45*sin(frame*0.85)*sin(frame*0.33+1))'
bpy.ops.object.light_add(type='AREA', location=(1.2, -1.6, 2.3)); le = bpy.context.object
le.data.color = (0.55, 0.7, 1.0); le.data.energy = 5; le.data.size = 1.2; le.rotation_euler = (math.radians(25), 0, math.radians(35))
le.visible_camera = False
w = bpy.data.worlds.new('noche'); sc.world = w; w.use_nodes = True
w.node_tree.nodes['Background'].inputs['Color'].default_value = (0.001, 0.0015, 0.003, 1)
bpy.ops.mesh.primitive_cube_add(size=1, location=(0, -1.5, 1.25)); vol = bpy.context.object; vol.scale = (5.5, 2.9, 2.4)
mv = bpy.data.materials.new('humo'); mv.use_nodes = True
Nv = mv.node_tree.nodes; Lv = mv.node_tree.links; Nv.remove(Nv['Principled BSDF'])
pv = Nv.new('ShaderNodeVolumePrincipled'); pv.inputs['Color'].default_value = (0.55, 0.52, 0.5, 1)
tc = Nv.new('ShaderNodeTexCoord'); mp = Nv.new('ShaderNodeMapping'); nz = Nv.new('ShaderNodeTexNoise')
nz.inputs['Scale'].default_value = 0.8; nz.inputs['Detail'].default_value = 2
Lv.new(tc.outputs['Object'], mp.inputs['Vector']); Lv.new(mp.outputs['Vector'], nz.inputs['Vector'])
dm = mp.inputs['Location'].driver_add('default_value', 2); dm.driver.expression = 'frame*0.004'
mr = Nv.new('ShaderNodeMapRange'); mr.inputs['From Min'].default_value = 0.3; mr.inputs['From Max'].default_value = 0.75
mr.inputs['To Max'].default_value = float(os.environ.get('DENS', '0.5'))
Lv.new(nz.outputs['Fac'], mr.inputs['Value']); Lv.new(mr.outputs['Result'], pv.inputs['Density'])
Lv.new(pv.outputs['Volume'], Nv['Material Output'].inputs['Volume']); vol.data.materials.append(mv)

# ---------------- cámara: de pie en la zona de puerta, algo oblicua; acercamiento lento al ojo de buey
bpy.ops.object.camera_add(location=(1.25, -2.1, 1.5)); cam = bpy.context.object; sc.camera = cam; cam.data.lens = 45
bpy.ops.object.empty_add(location=(0.0, 0.05, DZ + 0.3)); foco = bpy.context.object
t = cam.constraints.new('TRACK_TO'); t.target = foco; t.track_axis = 'TRACK_NEGATIVE_Z'; t.up_axis = 'UP_Y'
cam.keyframe_insert('location', frame=1); cam.location = (1.0, -1.75, 1.5); cam.keyframe_insert('location', frame=100)
for i in (1, 2):
    dv = foco.driver_add('location', i); dv.driver.expression = f'{foco.location[i]} + 0.012*sin(frame*0.19+{i})*sin(frame*0.11)'
bpy.ops.object.empty_add(location=(0, 0.06, OZ)); pf = bpy.context.object

C.cine(sc, niebla=(0.08, 0.05, 0.04), niebla_ini=0.8, niebla_prof=6.0, niebla_fuerza=0.15, glare=0.6, umbral=0.9,
       dispersion=0.004, cam_foco=[(cam, pf, 2.8)], exposicion=float(os.environ.get('EXPO', '0.5')))
sc.cycles.samples = SPP
sc.render.image_settings.file_format = 'JPEG'; sc.render.image_settings.quality = 94
os.makedirs(OUT, exist_ok=True); sc.render.filepath = os.path.join(OUT, 'd_')
bpy.ops.render.render(animation=True)
