"""Haneda · plano 3D n.º 2 (PLANOS_3D.md, prioridad 1): pasillo izquierdo de un avión de dos pasillos (3-3-3) a oscuras,
resplandor naranja que entra por las ventanillas del lado izquierdo (fuego fuera), humo en la cabina y una capa baja junto al suelo.
Pasajeros sentados en silueta (cabeza y hombros, metaballs), de espaldas, sin caras. RECREACIÓN (se rotula en el montaje).
Sin librea ni logos. Medidas aproximadas e ilustrativas, no planos del fabricante.
Blender 5.3 como módulo de Python (pip install bpy==5.3.1), Cycles CPU + OIDN, acabado cine3d.
Uso: python pasillo_humo.py salida_dir [f_ini f_fin] [ancho alto muestras]
"""
import math, os, random, sys
import bpy

sys.path.insert(0, '/home/user/Estudio-youtube/ESTUDIO/herramientas/cine3d')
import cine3d as C

a = sys.argv[1:]
OUT = a[0] if a else '/tmp/pasillo'
F0 = int(a[1]) if len(a) > 1 else 1
F1 = int(a[2]) if len(a) > 2 else 90
RX = int(a[3]) if len(a) > 3 else 1280
RY = int(a[4]) if len(a) > 4 else 720
SPP = int(a[5]) if len(a) > 5 else 16
random.seed(516)

bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene
sc.render.engine = 'CYCLES'; sc.cycles.device = 'CPU'; sc.cycles.samples = SPP
sc.render.resolution_x, sc.render.resolution_y = RX, RY; sc.render.fps = 30
sc.frame_start, sc.frame_end = F0, F1


def principled(nombre, color, rough=0.5):
    m = bpy.data.materials.new(nombre); m.use_nodes = True
    b = m.node_tree.nodes['Principled BSDF']
    b.inputs['Base Color'].default_value = (*color, 1); b.inputs['Roughness'].default_value = rough
    return m


def tela(nombre, color):
    m = principled(nombre, color, 0.95)
    N = m.node_tree.nodes; L = m.node_tree.links; b = N['Principled BSDF']
    b.inputs['Sheen Weight'].default_value = 0.7; b.inputs['Sheen Tint'].default_value = (0.6, 0.6, 0.7, 1)
    wv = N.new('ShaderNodeTexWave'); wv.inputs['Scale'].default_value = 180; wv.wave_type = 'BANDS'
    bp = N.new('ShaderNodeBump'); bp.inputs['Strength'].default_value = 0.3
    L.new(wv.outputs['Fac'], bp.inputs['Height']); L.new(bp.outputs['Normal'], b.inputs['Normal'])
    return m


def cubo(nombre, loc, dim, mat, bisel=0.02, seg=3, sub=False):
    bpy.ops.mesh.primitive_cube_add(size=1, location=loc); o = bpy.context.object; o.name = nombre
    o.scale = dim; bpy.ops.object.transform_apply(scale=True)
    if bisel:
        bv = o.modifiers.new('b', 'BEVEL'); bv.width = bisel; bv.segments = seg
    if sub:
        o.modifiers.new('s', 'SUBSURF').levels = 1
    o.data.materials.append(mat); bpy.ops.object.shade_smooth()
    return o


def respaldo(nombre, loc, dim, mat, estrecha=0.88, incl=8):
    bpy.ops.mesh.primitive_cube_add(size=1, location=loc); o = bpy.context.object; o.name = nombre
    o.scale = dim; bpy.ops.object.transform_apply(scale=True)
    for v in o.data.vertices:
        if v.co.z > 0: v.co.y *= estrecha; v.co.x *= 0.8
    o.rotation_euler = (0, math.radians(incl), 0)
    bv = o.modifiers.new('b', 'BEVEL'); bv.width = min(dim) * 0.35; bv.segments = 3
    o.modifiers.new('s', 'SUBSURF').levels = 1
    o.data.materials.append(mat); bpy.ops.object.shade_smooth()
    return o


PANEL = principled('panel', (0.5, 0.49, 0.46), 0.5)
TELA = tela('tela', (0.03, 0.035, 0.05)); TELA2 = tela('tela2', (0.05, 0.055, 0.065)); FUNDA = tela('funda', (0.22, 0.22, 0.24))
SILUETA = principled('silueta', (0.01, 0.009, 0.009), 0.9)    # cabezas en contraluz, sin rasgos
_n = SILUETA.node_tree.nodes; _l = SILUETA.node_tree.links
_nz = _n.new('ShaderNodeTexNoise'); _nz.inputs['Scale'].default_value = 90; _nz.inputs['Detail'].default_value = 8
_bp = _n.new('ShaderNodeBump'); _bp.inputs['Strength'].default_value = 0.6
_l.new(_nz.outputs['Fac'], _bp.inputs['Height']); _l.new(_bp.outputs['Normal'], _n['Principled BSDF'].inputs['Normal'])
MOQUETA = principled('moqueta', (0.035, 0.04, 0.055), 0.95)

# ---------------- cabina (x = eje del avión, se mira hacia -x; y = ancho; z = altura)
XA, XB = -12.0, 2.5
L_ = XB - XA; XM = (XA + XB) / 2
cubo('suelo', (XM, 0, -0.01), (L_, 5.8, 0.02), MOQUETA, bisel=0)
cubo('techo', (XM, 0, 2.45), (L_, 3.6, 0.04), PANEL, bisel=0)
for sgn in (-1, 1):
    pa = cubo(f'pared_{sgn}', (XM, sgn * 2.85, 1.15), (L_, 0.06, 2.4), PANEL, bisel=0)
    pa.rotation_euler = (math.radians(-6 * sgn), 0, 0)           # la pared se cierra un poco hacia arriba (fuselaje)
    # cofres portaequipajes laterales
    cubo(f'cofre_{sgn}', (XM, sgn * 2.2, 2.0), (L_, 1.1, 0.5), PANEL, bisel=0.06, seg=4)
    cubo(f'cofre_borde_{sgn}', (XM, sgn * 1.66, 1.78), (L_, 0.03, 0.06), principled('borde', (0.2, 0.2, 0.2), 0.4), bisel=0.01)
cubo('cofre_central', (XM, 0, 2.05), (L_, 1.5, 0.45), PANEL, bisel=0.06, seg=4)

# ventanillas: emisivas; las de la izquierda con fuego fuera (parpadeo), las de la derecha negras
def mat_ventana(nombre, color, fuerza, fase):
    m = bpy.data.materials.new(nombre); m.use_nodes = True
    N = m.node_tree.nodes; L = m.node_tree.links
    for n in list(N): N.remove(n)
    out = N.new('ShaderNodeOutputMaterial'); em = N.new('ShaderNodeEmission'); em.inputs['Color'].default_value = (*color, 1)
    d = em.inputs['Strength'].driver_add('default_value'); d.driver.expression = f'{fuerza} * (1 + 0.45*sin(frame*0.8+{fase})*sin(frame*0.33+{fase*2}))'
    L.new(em.outputs['Emission'], out.inputs['Surface'])
    return m

NEGRO = principled('vent_noche', (0.003, 0.003, 0.005), 0.1)
xs_v = [XB - 0.4 - 0.53 * k for k in range(int((L_ - 0.8) / 0.53))]
for k, vx in enumerate(xs_v):
    for sgn in (-1, 1):
        bpy.ops.mesh.primitive_plane_add(size=1, location=(vx, sgn * 2.75, 1.25), rotation=(math.pi / 2 + math.radians(6 * sgn), 0, 0))
        v = bpy.context.object; v.scale = (0.3, 0.38, 1)
        bv = v.modifiers.new('b', 'BEVEL'); bv.width = 0.08; bv.segments = 8; bv.affect = 'VERTICES'
        if sgn < 0:
            arde = random.random() < 0.75
            v.data.materials.append(mat_ventana(f'v{k}', (1.0, 0.36, 0.06), random.uniform(6, 14) if arde else 0.6, random.uniform(0, 6)))
        else:
            v.data.materials.append(NEGRO)
    # luz que entra por cada dos ventanillas de la izquierda (proyecta el resplandor sobre asientos y pasillo)
    if k % 2 == 0:
        bpy.ops.object.light_add(type='AREA', location=(vx, -2.6, 1.25)); la = bpy.context.object
        la.rotation_euler = (math.radians(-90), 0, 0)   # emite hacia +y (hacia la cabina)
        la.data.shape = 'RECTANGLE'; la.data.size = 0.35; la.data.size_y = 0.45
        la.data.color = (1.0, 0.42, 0.1); en = random.uniform(30, 60); la.data.energy = en
        la.visible_camera = False; la.visible_glossy = False
        dd = la.data.driver_add('energy'); dd.driver.expression = f'{en:.1f} * (1 + 0.4*sin(frame*0.9+{k})*sin(frame*0.37+{k*0.7:.2f}))'

# ---------------- filas 3-3-3 (respaldos vistos por detrás) y pasajeros sentados en silueta
YS = [-2.37, -1.91, -1.45, -0.46, 0.0, 0.46, 1.45, 1.91, 2.37]
filas = [-0.6 - 0.81 * r for r in range(14)]
for r, fx in enumerate(filas):
    for j, sy in enumerate(YS):
        respaldo(f'resp_{r}_{j}', (fx, sy, 0.72), (0.13, 0.44, 0.78), TELA)
        respaldo(f'cab_{r}_{j}', (fx + 0.05, sy, 1.17), (0.13, 0.32, 0.2), TELA2, estrecha=0.92, incl=10)
        if r < 6:
            cubo(f'funda_{r}_{j}', (fx + 0.11, sy, 1.2), (0.02, 0.26, 0.12), FUNDA, bisel=0.008)
        cubo(f'asiento_{r}_{j}', (fx - 0.25, sy, 0.45), (0.45, 0.44, 0.12), TELA, bisel=0.04)
        if random.random() < 0.9:                          # pasajero sentado (vuelo casi lleno) (de espaldas): cabeza, cuello y hombros
            ox = fx - 0.2 + random.uniform(-0.03, 0.03); oy = sy + random.uniform(-0.06, 0.06) + (0.07 * (1 if sy > -0.95 else -1) if j in (2, 3) else 0); hz = random.uniform(1.29, 1.37)   # los de pasillo se inclinan hacia él
            k = random.uniform(0.92, 1.08)
            for nom, loc, esc in (('cabeza', (ox, oy, hz), (0.1 * k, 0.082 * k, 0.115 * k)),
                                  ('cuello', (ox + 0.01, oy, hz - 0.13), (0.055, 0.055, 0.07)),
                                  ('hombros', (ox + 0.02, oy, hz - 0.25), (0.11, 0.23 * k, 0.1))):
                bpy.ops.mesh.primitive_uv_sphere_add(segments=24, ring_count=16, location=loc); o = bpy.context.object
                o.name = f'{nom}_{r}_{j}'; o.scale = esc; o.data.materials.append(SILUETA); bpy.ops.object.shade_smooth()
            if random.random() < 0.5:                      # pelo: algo de volumen irregular encima
                bpy.ops.mesh.primitive_uv_sphere_add(segments=16, ring_count=10, location=(ox + 0.015, oy, hz + 0.03)); o = bpy.context.object
                o.scale = (0.105 * k, 0.088 * k, 0.1 * k); o.data.materials.append(SILUETA); bpy.ops.object.shade_smooth()

# ---------------- humo: neblina en toda la cabina (más densa arriba) y capa baja junto al suelo
def humo(nombre, loc, dim, color, dens, escala, z_peso, vel):
    bpy.ops.mesh.primitive_cube_add(size=1, location=loc); v = bpy.context.object; v.name = nombre; v.scale = dim
    m = bpy.data.materials.new(nombre); m.use_nodes = True
    N = m.node_tree.nodes; L = m.node_tree.links; N.remove(N['Principled BSDF'])
    pv = N.new('ShaderNodeVolumePrincipled'); pv.inputs['Color'].default_value = (*color, 1)
    tc = N.new('ShaderNodeTexCoord'); mp = N.new('ShaderNodeMapping'); nz = N.new('ShaderNodeTexNoise')
    nz.inputs['Scale'].default_value = escala; nz.inputs['Detail'].default_value = 2
    L.new(tc.outputs['Object'], mp.inputs['Vector']); L.new(mp.outputs['Vector'], nz.inputs['Vector'])
    d = mp.inputs['Location'].driver_add('default_value', 0); d.driver.expression = f'frame*{vel}'
    sx = N.new('ShaderNodeSeparateXYZ'); L.new(tc.outputs['Object'], sx.inputs['Vector'])
    gz = N.new('ShaderNodeMapRange'); gz.inputs['From Min'].default_value = -0.5; gz.inputs['From Max'].default_value = 0.5
    gz.inputs['To Min'].default_value = 1 - z_peso if z_peso > 0 else 1.0; gz.inputs['To Max'].default_value = 1.0 if z_peso > 0 else 1 + z_peso
    L.new(sx.outputs['Z'], gz.inputs['Value'])
    mr = N.new('ShaderNodeMapRange'); mr.inputs['From Min'].default_value = 0.35; mr.inputs['From Max'].default_value = 0.75; mr.inputs['To Max'].default_value = dens
    L.new(nz.outputs['Fac'], mr.inputs['Value'])
    mu = N.new('ShaderNodeMath'); mu.operation = 'MULTIPLY'; L.new(mr.outputs['Result'], mu.inputs[0]); L.new(gz.outputs['Result'], mu.inputs[1])
    L.new(mu.outputs[0], pv.inputs['Density'])
    L.new(pv.outputs['Volume'], N['Material Output'].inputs['Volume']); v.data.materials.append(m)
    return v

humo('humo_cabina', (XM, 0, 1.3), (L_, 5.6, 2.3), (0.5, 0.47, 0.45), float(os.environ.get('DENS', '0.22')), 0.6, 0.85, 0.006)
if not os.environ.get('DBG'): humo('humo_suelo', (XM, 0, 0.2), (L_, 5.6, 0.4), (0.75, 0.73, 0.7), 3.2, 2.5, -0.9, 0.012)

# resplandor del fuego que cruza el pasillo y dibuja los respaldos y cabezas del bloque central (rasante desde la izquierda)
for k, gx in enumerate((0.0, -2.5, -5.0, -7.5)):
    bpy.ops.object.light_add(type='AREA', location=(gx, -0.95, 1.9)); lg = bpy.context.object
    lg.rotation_euler = (math.radians(-35), 0, 0)   # desde el pasillo izquierdo, hacia abajo y hacia el bloque central; lg.data.shape = 'RECTANGLE'; lg.data.size = 2.4; lg.data.size_y = 0.5
    lg.data.color = (1.0, 0.4, 0.1); eg = 14 - 2 * k; lg.data.energy = eg; lg.visible_camera = False; lg.visible_glossy = False
    dg = lg.data.driver_add('energy'); dg.driver.expression = f'{eg} * (1 + 0.3*sin(frame*0.7+{k*1.7:.1f})*sin(frame*0.29+{k}))'
# luz de emergencia fría y débil desde el techo sobre el bloque central (separa algunas cabezas)
bpy.ops.object.light_add(type='AREA', location=(XM, 0.0, 1.78)); le = bpy.context.object
le.data.shape = 'RECTANGLE'; le.data.size = L_; le.data.size_y = 0.5; le.data.color = (0.6, 0.75, 1.0); le.data.energy = 13
le.visible_camera = False; le.visible_glossy = False
# naranja rasante a ras de suelo desde las ventanillas: hace visible la capa de humo bajo
bpy.ops.object.light_add(type='AREA', location=(XA + 0.5, -0.95, 0.25)); ls_ = bpy.context.object
ls_.rotation_euler = (0, math.radians(-90), 0); ls_.data.shape = 'RECTANGLE'; ls_.data.size = 0.5; ls_.data.size_y = 0.3   # desde el fondo del pasillo hacia la cámara
ls_.data.color = (1.0, 0.4, 0.1); ls_.data.energy = 50; ls_.visible_camera = False; ls_.visible_glossy = False
dls = ls_.data.driver_add('energy'); dls.driver.expression = '50 * (1 + 0.3*sin(frame*0.6)*sin(frame*0.23+1))'
# tiras de luz del pasillo (genéricas, muy tenues)
TIRA = bpy.data.materials.new('tira'); TIRA.use_nodes = True
_tn = TIRA.node_tree.nodes; _tn.remove(_tn['Principled BSDF']); _te = _tn.new('ShaderNodeEmission')
_te.inputs['Color'].default_value = (1.0, 0.85, 0.6, 1); _te.inputs['Strength'].default_value = 0.6
TIRA.node_tree.links.new(_te.outputs['Emission'], _tn['Material Output'].inputs['Surface'])
for ty in (-1.19, -0.71):
    cubo(f'tira_{ty}', (XM, ty, 0.006), (L_, 0.012, 0.006), TIRA, bisel=0)
# relleno frío muy bajo (noche por las ventanillas de la derecha)
bpy.ops.object.light_add(type='AREA', location=(0, 2.4, 1.3)); lr = bpy.context.object
lr.data.color = (0.35, 0.5, 0.9); lr.data.energy = 6; lr.data.size = 3.0; lr.rotation_euler = (math.radians(90), 0, 0)
w = bpy.data.worlds.new('noche'); sc.world = w; w.use_nodes = True
w.node_tree.nodes['Background'].inputs['Color'].default_value = (0.3, 0.3, 0.3, 1) if os.environ.get('DBG') else (0.001, 0.0015, 0.003, 1)

# ---------------- cámara: de pie en el pasillo izquierdo, al fondo, mirando hacia delante; avance lento con algo de mano
bpy.ops.object.camera_add(location=(1.6, -0.95, 1.45)); cam = bpy.context.object; sc.camera = cam; cam.data.lens = 28
bpy.ops.object.empty_add(location=(-9.0, -0.8, 1.3)); foco = bpy.context.object
t = cam.constraints.new('TRACK_TO'); t.target = foco; t.track_axis = 'TRACK_NEGATIVE_Z'; t.up_axis = 'UP_Y'
cam.keyframe_insert('location', frame=1); cam.location = (1.15, -0.95, 1.43); cam.keyframe_insert('location', frame=90)
# temblor de cámara en mano: se mueve el punto al que apunta
for i in (1, 2):
    dv = foco.driver_add('location', i); dv.driver.expression = f'{foco.location[i]} + 0.025*sin(frame*0.21+{i})*sin(frame*0.13)'
bpy.ops.object.empty_add(location=(-3.5, -1.0, 1.2)); pf = bpy.context.object

C.cine(sc, niebla=(0.08, 0.05, 0.04), niebla_ini=1.0, niebla_prof=14.0, niebla_fuerza=0.2, glare=0.5, umbral=0.9,
       dispersion=0.004, cam_foco=[(cam, pf, 4.0)], exposicion=float(os.environ.get('EXPO', '0.2')))
sc.cycles.samples = SPP; sc.cycles.volume_step_rate = 1.0   # el grano se quita con menos detalle en el ruido del humo + OIDN
sc.render.image_settings.file_format = 'JPEG'; sc.render.image_settings.quality = 94
os.makedirs(OUT, exist_ok=True); sc.render.filepath = os.path.join(OUT, 'p_')
bpy.ops.render.render(animation=True)
