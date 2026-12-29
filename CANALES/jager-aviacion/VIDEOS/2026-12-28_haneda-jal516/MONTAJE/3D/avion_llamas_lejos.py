"""Haneda · plano 3D n.º 4 (PLANOS_3D.md; Operaciones 29/12: SOLO como plano general nocturno muy lejano):
silueta de un bimotor de fuselaje ancho, sin librea ni detalle, a contraluz de su propio fuego, deslizándose por la pista de noche,
con lluvia de chispas y humo. Teleobjetivo desde lejos y a ras de suelo. Si no parece real, se descarta (Operaciones).
RECREACIÓN (se rotula en el montaje). Formas aproximadas e ilustrativas; no es un modelo del fabricante.
Blender 5.3 como módulo de Python (pip install bpy==5.3.1), Cycles CPU + OIDN, acabado cine3d.
Uso: python avion_llamas_lejos.py salida_dir [f_ini f_fin] [ancho alto muestras]
"""
import math, os, random, sys
import bpy, bmesh

sys.path.insert(0, '/home/user/Estudio-youtube/ESTUDIO/herramientas/cine3d')
import cine3d as C

a = sys.argv[1:]
OUT = a[0] if a else '/tmp/avion'
F0 = int(a[1]) if len(a) > 1 else 1
F1 = int(a[2]) if len(a) > 2 else 120
RX = int(a[3]) if len(a) > 3 else 1280
RY = int(a[4]) if len(a) > 4 else 720
SPP = int(a[5]) if len(a) > 5 else 16
B3D = '/tmp/claude-0/s/681878284490/scratchpad/haneda/b3d'
FUEGO = os.environ.get('FUEGO_SEQ', f'{B3D}/seq_fuego/f_0001.jpg')   # llamas sobre fondo negro (sin recortar)
NFR = 165
random.seed(4)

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


def emisivo(nombre, color, fuerza):
    m = bpy.data.materials.new(nombre); m.use_nodes = True
    N = m.node_tree.nodes; N.remove(N['Principled BSDF']); e = N.new('ShaderNodeEmission')
    e.inputs['Color'].default_value = (*color, 1); e.inputs['Strength'].default_value = fuerza
    m.node_tree.links.new(e.outputs['Emission'], N['Material Output'].inputs['Surface'])
    return m


def mat_llamas(nombre, fuerza, desfase):
    """Llamas reales con transparencia por luminancia (el negro del vídeo desaparece)."""
    m = bpy.data.materials.new(nombre); m.use_nodes = True
    N = m.node_tree.nodes; L = m.node_tree.links
    for n in list(N): N.remove(n)
    out = N.new('ShaderNodeOutputMaterial'); em = N.new('ShaderNodeEmission'); tr = N.new('ShaderNodeBsdfTransparent'); mx = N.new('ShaderNodeMixShader')
    tx = N.new('ShaderNodeTexImage'); img = bpy.data.images.load(FUEGO); img.source = 'SEQUENCE'; tx.image = img
    tx.image_user.frame_duration = NFR; tx.image_user.use_auto_refresh = True; tx.image_user.use_cyclic = True; tx.image_user.frame_offset = desfase
    bw = N.new('ShaderNodeRGBToBW'); cr = N.new('ShaderNodeValToRGB'); r = cr.color_ramp
    r.elements[0].position = 0.1; r.elements[0].color = (0.3, 0.02, 0, 1); r.elements[1].position = 0.95; r.elements[1].color = (1, 0.9, 0.7, 1)
    e2 = r.elements.new(0.5); e2.color = (1.0, 0.3, 0.03, 1)
    al = N.new('ShaderNodeMapRange'); al.inputs['From Min'].default_value = 0.1; al.inputs['From Max'].default_value = 0.4
    # bordes del plano suaves
    tc = N.new('ShaderNodeTexCoord'); gr = N.new('ShaderNodeTexGradient'); gr.gradient_type = 'SPHERICAL'
    mp = N.new('ShaderNodeMapping'); mp.inputs['Location'].default_value = (-0.5, -0.5, 0); mp.inputs['Scale'].default_value = (2, 2, 1)
    L.new(tc.outputs['UV'], mp.inputs['Vector']); L.new(mp.outputs['Vector'], gr.inputs['Vector'])
    mu = N.new('ShaderNodeMath'); mu.operation = 'MULTIPLY'
    fz = N.new('ShaderNodeMath'); fz.operation = 'MULTIPLY'; fz.inputs[1].default_value = fuerza
    L.new(tx.outputs['Color'], bw.inputs['Color']); L.new(bw.outputs['Val'], cr.inputs['Fac']); L.new(bw.outputs['Val'], al.inputs['Value'])
    L.new(al.outputs['Result'], mu.inputs[0]); L.new(gr.outputs['Fac'], mu.inputs[1])
    L.new(cr.outputs['Color'], em.inputs['Color']); L.new(bw.outputs['Val'], fz.inputs[0]); L.new(fz.outputs[0], em.inputs['Strength'])
    L.new(mu.outputs[0], mx.inputs['Fac']); L.new(tr.outputs['BSDF'], mx.inputs[1]); L.new(em.outputs['Emission'], mx.inputs[2])
    L.new(mx.outputs['Shader'], out.inputs['Surface'])
    return m


NEGRO = principled('silueta', (0.008, 0.008, 0.009), 0.45, 0.3)
avion = bpy.data.objects.new('avion', None); bpy.context.collection.objects.link(avion)

# ---------------- silueta del avión (eje +x = morro). Longitud ~66 m, envergadura ~65 m. Sin ventanillas ni detalle.
bpy.ops.mesh.primitive_cylinder_add(vertices=48, radius=3.0, depth=66, location=(0, 0, 4.2), rotation=(0, math.pi / 2, 0)); fus = bpy.context.object
bm = bmesh.new(); bm.from_mesh(fus.data)
largas = [e for e in bm.edges if abs(e.verts[0].co.z - e.verts[1].co.z) > 1]
bmesh.ops.subdivide_edges(bm, edges=largas, cuts=40, use_grid_fill=False)   # anillos a lo largo para poder afilar morro y cola
for v in bm.verts:
    x = v.co.z                                     # el eje del cilindro es z local (girado a x)
    if x > 26: k = max(0.08, 1 - ((x - 26) / 7) ** 2.6); v.co.x *= k; v.co.y *= k; v.co.x -= (1 - k) * 0.9
    if x < -22: k = max(0.15, 1 - ((-22 - x) / 11) ** 1.3); v.co.x *= k; v.co.y *= k; v.co.x += (1 - k) * -1.6
bm.to_mesh(fus.data); bm.free()
fus.data.materials.append(NEGRO); bpy.ops.object.shade_smooth(); fus.parent = avion


def ala(nombre, raiz, punta, cuerda_r, cuerda_p, z, espesor, flecha, diedro, lado):
    bm = bmesh.new()
    pts = [(raiz, 0), (raiz - cuerda_r, 0), (raiz - flecha - cuerda_p, punta), (raiz - flecha, punta)]
    vs = []
    for dz in (-espesor / 2, espesor / 2):
        vs.append([bm.verts.new((px, lado * py, z + dz + py * math.tan(math.radians(diedro)))) for px, py in pts])
    bm.faces.new(vs[0][::-1]); bm.faces.new(vs[1])
    for i in range(4):
        j = (i + 1) % 4; bm.faces.new((vs[0][i], vs[0][j], vs[1][j], vs[1][i]))
    me = bpy.data.meshes.new(nombre); bm.to_mesh(me); bm.free()
    o = bpy.data.objects.new(nombre, me); bpy.context.collection.objects.link(o); o.data.materials.append(NEGRO); o.parent = avion
    return o

for lado in (1, -1):
    ala(f'ala_{lado}', 8, 32, 14, 3, 2.6, 0.9, 17, 5, lado)
    ala(f'est_{lado}', -24, 10, 7, 2.2, 5.0, 0.35, 7, 4, lado)
    bpy.ops.mesh.primitive_cylinder_add(vertices=32, radius=1.6, depth=6.5, location=(6.5, lado * 9.5, 1.3), rotation=(0, math.pi / 2, 0))
    mo = bpy.context.object; mo.data.materials.append(NEGRO); bpy.ops.object.shade_smooth(); mo.parent = avion
bm = bmesh.new()
deriva = [(-21, 6.5), (-31, 6.5), (-33.5, 17), (-29.5, 17)]
vs = [[bm.verts.new((px, dy, pz)) for px, pz in deriva] for dy in (-0.25, 0.25)]
bm.faces.new(vs[0][::-1]); bm.faces.new(vs[1])
for i in range(4):
    j = (i + 1) % 4; bm.faces.new((vs[0][i], vs[0][j], vs[1][j], vs[1][i]))
me = bpy.data.meshes.new('deriva'); bm.to_mesh(me); bm.free()
o = bpy.data.objects.new('deriva', me); bpy.context.collection.objects.link(o); o.data.materials.append(NEGRO); o.parent = avion
# morro hundido (sin tren delantero): todo el avión cabecea un poco hacia delante
avion.rotation_euler = (0, math.radians(2.5), 0)

# ---------------- fuego: planos de llamas reales en el lado de la cámara y detrás (contraluz), estela y chispas
for i in range(0 if os.environ.get('DBG') or os.environ.get('NOFL') else 10):
    px = random.uniform(-24, 12); lado = 1 if i < 6 else -1; h = random.uniform(16, 28) if lado > 0 else random.uniform(6, 11)   # detrás: contraluz grande; delante: llamas bajas
    bpy.ops.mesh.primitive_plane_add(size=1, location=(px, lado * random.uniform(2, 9), h * 0.5 - 1), rotation=(math.pi / 2, 0, 0))
    p = bpy.context.object; p.scale = (h * 0.9, h, 1); p.data.materials.append(mat_llamas(f'll{i}', random.uniform(10, 22), random.randint(0, 40)))
    p.parent = avion
    con = p.constraints.new('TRACK_TO'); con.track_axis = 'TRACK_Z'; con.up_axis = 'UP_Y'   # mira a la cámara (se fija abajo)
    p['mira'] = 1
for i in range(0 if os.environ.get('DBG') else 10):                                   # estela de fuego en la pista, detrás del avión
    bpy.ops.mesh.primitive_plane_add(size=1, location=(-40 - i * 14 + random.uniform(-4, 4), random.uniform(-6, 6), 2.5), rotation=(math.pi / 2, 0, 0))
    p = bpy.context.object; s_ = random.uniform(4, 8) * (1 - i / 14); p.scale = (s_ * 1.4, s_, 1)
    p.data.materials.append(mat_llamas(f'es{i}', random.uniform(6, 12), random.randint(0, 40))); p.parent = avion; p['mira'] = 1
    con = p.constraints.new('TRACK_TO'); con.track_axis = 'TRACK_Z'; con.up_axis = 'UP_Y'
# luz del fuego (ilumina el humo, la pista mojada y recorta la silueta)
for i, (px, py, en) in enumerate(((-6, 6, 4e4), (-15, -5, 3e4), (5, 8, 2e4), (-30, 3, 2e4))):
    bpy.ops.object.light_add(type='POINT', location=(px, py, 6)); l = bpy.context.object; l.parent = avion
    l.data.color = (1.0, 0.4, 0.1); l.data.energy = en; l.data.shadow_soft_size = 4; l.visible_camera = False; l.visible_glossy = False
    d = l.data.driver_add('energy'); d.driver.expression = f'{en} * (1 + 0.35*sin(frame*0.7+{i})*sin(frame*0.27+{i*1.3:.1f}))'
# chispas: partículas pequeñas emisivas que salen del fuego, caen y quedan atrás (motion blur = estelas)
bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=1, radius=0.05, location=(0, 0, -50)); chispa = bpy.context.object
chispa.data.materials.append(emisivo('chispa', (1.0, 0.55, 0.15), 120))
bpy.ops.mesh.primitive_plane_add(size=1, location=(-8, 0, 3)); em_ = bpy.context.object; em_.scale = (36, 10, 1); em_.parent = avion
ps = em_.modifiers.new('chispas', 'PARTICLE_SYSTEM').particle_system.settings
ps.count = 1800; ps.frame_start = -60; ps.frame_end = F1; ps.lifetime = 45; ps.lifetime_random = 0.6
ps.normal_factor = 9; ps.factor_random = 8; ps.object_align_factor = (-6, 0, 4)
ps.render_type = 'OBJECT'; ps.instance_object = chispa; ps.particle_size = 1.0; ps.size_random = 0.7
ps.effector_weights.gravity = 0.6
em_.show_instancer_for_render = False
# humo: columna oscura que sube e inclina con el viento, iluminada por abajo
bpy.ops.mesh.primitive_cube_add(size=1, location=(-25, 0, 40)); hv = bpy.context.object; hv.scale = (110, 50, 80)
mv = bpy.data.materials.new('humo'); mv.use_nodes = True
Nv = mv.node_tree.nodes; Lv = mv.node_tree.links; Nv.remove(Nv['Principled BSDF'])
pv = Nv.new('ShaderNodeVolumePrincipled'); pv.inputs['Color'].default_value = (0.25, 0.23, 0.22, 1)
tc = Nv.new('ShaderNodeTexCoord'); mp = Nv.new('ShaderNodeMapping'); nz = Nv.new('ShaderNodeTexNoise')
nz.inputs['Scale'].default_value = 2.5; nz.inputs['Detail'].default_value = 4
Lv.new(tc.outputs['Object'], mp.inputs['Vector']); Lv.new(mp.outputs['Vector'], nz.inputs['Vector'])
dm = mp.inputs['Location'].driver_add('default_value', 2); dm.driver.expression = '-frame*0.003'
sx = Nv.new('ShaderNodeSeparateXYZ'); Lv.new(tc.outputs['Object'], sx.inputs['Vector'])
# columna: densidad alta cerca del eje x-z inclinado, baja fuera
cx = Nv.new('ShaderNodeMath'); cx.operation = 'MULTIPLY_ADD'; cx.inputs[1].default_value = -0.35; Lv.new(sx.outputs['Z'], cx.inputs[0]); Lv.new(sx.outputs['X'], cx.inputs[2])
ab = Nv.new('ShaderNodeMath'); ab.operation = 'ABSOLUTE'; Lv.new(cx.outputs[0], ab.inputs[0])
ay = Nv.new('ShaderNodeMath'); ay.operation = 'ABSOLUTE'; Lv.new(sx.outputs['Y'], ay.inputs[0])
sm = Nv.new('ShaderNodeMath'); sm.operation = 'ADD'; Lv.new(ab.outputs[0], sm.inputs[0]); Lv.new(ay.outputs[0], sm.inputs[1])
co = Nv.new('ShaderNodeMapRange'); co.inputs['From Min'].default_value = 0.35; co.inputs['From Max'].default_value = 0.05
Lv.new(sm.outputs[0], co.inputs['Value'])
mr = Nv.new('ShaderNodeMapRange'); mr.inputs['From Min'].default_value = 0.3; mr.inputs['From Max'].default_value = 0.7; mr.inputs['To Max'].default_value = 0.06
Lv.new(nz.outputs['Fac'], mr.inputs['Value'])
mu = Nv.new('ShaderNodeMath'); mu.operation = 'MULTIPLY'; Lv.new(mr.outputs['Result'], mu.inputs[0]); Lv.new(co.outputs['Result'], mu.inputs[1])
Lv.new(mu.outputs[0], pv.inputs['Density']); Lv.new(pv.outputs['Volume'], Nv['Material Output'].inputs['Volume']); hv.data.materials.append(mv)
hv.parent = avion

# ---------------- pista mojada de noche, luces de borde y de eje, hierba oscura
PISTA = principled('pista', (0.02, 0.02, 0.022), 0.12)
cubo_ = bpy.ops.mesh.primitive_plane_add(size=1, location=(0, 0, 0)); pista = bpy.context.object; pista.scale = (4000, 60, 1); pista.data.materials.append(PISTA)
bpy.ops.mesh.primitive_plane_add(size=1, location=(0, 0, -0.05)); hz = bpy.context.object; hz.scale = (6000, 6000, 1)
hz.data.materials.append(principled('hierba', (0.006, 0.008, 0.005), 0.9))
LB = emisivo('luz_borde', (1.0, 0.85, 0.6), 40); LE = emisivo('luz_eje', (0.9, 0.95, 1.0), 25)
bpy.ops.mesh.primitive_uv_sphere_add(segments=8, ring_count=6, radius=0.35, location=(0, 0, -10)); lb = bpy.context.object; lb.data.materials.append(LB)
for k in range(-60, 61):
    x = k * 60
    for yy in (-30, 30):
        o = lb.copy(); o.location = (x, yy, 0.35); bpy.context.collection.objects.link(o)
for k in range(-200, 201):
    o = lb.copy(); o.data = lb.data.copy(); o.data.materials[0] = LE; o.location = (k * 15, 0, 0.05); o.scale = (0.6, 0.6, 0.3)
    bpy.context.collection.objects.link(o)
w = bpy.data.worlds.new('noche'); sc.world = w; w.use_nodes = True
w.node_tree.nodes['Background'].inputs['Color'].default_value = (0.5, 0.5, 0.5, 1) if os.environ.get('DBG') else (0.004, 0.006, 0.012, 1)
# brillo urbano lejano en el horizonte
bpy.ops.object.light_add(type='AREA', location=(0, 3000, 50)); lu = bpy.context.object; lu.data.size = 3000; lu.data.color = (0.6, 0.55, 0.7)
lu.data.energy = 3e7; lu.rotation_euler = (math.radians(90), 0, 0)

# ---------------- movimiento: el avión se desliza hacia la izquierda del cuadro y frena
avion.location = (60, 0, 0); avion.keyframe_insert('location', frame=F0)
avion.location = (10, 0, 0); avion.keyframe_insert('location', frame=F1)
for fc in avion.animation_data.action.fcurves if hasattr(avion.animation_data.action, 'fcurves') else []:
    for kp in fc.keyframe_points: kp.interpolation = 'SINE'; kp.easing = 'EASE_OUT'

# ---------------- cámara: muy lejos (≈ 900 m), a ras de suelo, teleobjetivo largo; foco en el avión
bpy.ops.object.camera_add(location=(-150, -900, 2.0)); cam = bpy.context.object; sc.camera = cam; cam.data.lens = float(os.environ.get('LENTE', '200'))
cam.data.clip_end = 20000
bpy.ops.object.empty_add(location=(0, 0, 14)); mira = bpy.context.object; mira.parent = avion   # el avión queda en el tercio inferior
t = cam.constraints.new('TRACK_TO'); t.target = mira; t.track_axis = 'TRACK_NEGATIVE_Z'; t.up_axis = 'UP_Y'
for o in bpy.data.objects:
    if o.get('mira'):
        o.constraints[0].target = cam
bpy.ops.object.empty_add(location=(0, 0, 8)); pf = bpy.context.object; pf.parent = avion

C.cine(sc, niebla=(0.05, 0.04, 0.05), niebla_ini=200, niebla_prof=2500, niebla_fuerza=0.35, glare=0.7, umbral=0.8,
       dispersion=0.005, cam_foco=[(cam, pf, 5.6)], exposicion=float(os.environ.get('EXPO', '0.0')))
sc.cycles.samples = SPP
sc.render.image_settings.file_format = 'JPEG'; sc.render.image_settings.quality = 94
os.makedirs(OUT, exist_ok=True); sc.render.filepath = os.path.join(OUT, 'a_')
bpy.ops.render.render(animation=True)
