"""Haneda · plano 3D n.º 1 v3 (retoques de Operaciones 29/12: respaldos curvos a un tercio, ventanilla mayor, segunda ventanilla con fuego tenue)\nBase v2 (PLANOS_3D.md): desde el asiento de pasillo, mirando a la ventanilla de un A350 de noche,
con llamas reales fuera, humo oscuro que tapa parte del cristal y humo dentro de la cabina iluminado por el fuego.
Primer plano: respaldo de la fila delantera (tela, reposacabezas y pantalla apagada) desenfocado y un reposabrazos.
RECREACIÓN (se rotula en el montaje). Sin librea ni logos.
Blender 5.3 como módulo de Python (pip install bpy==5.3.1), Cycles CPU + OIDN, acabado cine3d (ESTUDIO/herramientas/cine3d).
Uso: python ventanilla_fuego_v2.py salida_dir [f_ini f_fin] [ancho alto muestras]
Llamas: vídeo real de archivo (Pixabay v21531) en secuencia de imágenes, recoloreado por luminancia (rojo→naranja→amarillo→blanco).
"""
import math, os, sys
import bpy, bmesh

sys.path.insert(0, '/home/user/Estudio-youtube/ESTUDIO/herramientas/cine3d')
import cine3d as C

a = sys.argv[1:]
OUT = a[0] if a else '/tmp/ventanilla_v2'
F0 = int(a[1]) if len(a) > 1 else 1
F1 = int(a[2]) if len(a) > 2 else 125
RX = int(a[3]) if len(a) > 3 else 1920
RY = int(a[4]) if len(a) > 4 else 1080
SPP = int(a[5]) if len(a) > 5 else 32
B3D = '/tmp/claude-0/s/681878284490/scratchpad/haneda/b3d'
FUEGO = os.environ.get('FUEGO_SEQ', f'{B3D}/seq_fuego2/f_0001.jpg')
HUMO = os.environ.get('HUMO_SEQ', f'{B3D}/seq_humo/h_0001.jpg')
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


def panel_cabina():
    m = principled('panel', (0.56, 0.54, 0.5), 0.5)
    N = m.node_tree.nodes; L = m.node_tree.links; b = N['Principled BSDF']
    nz = N.new('ShaderNodeTexNoise'); nz.inputs['Scale'].default_value = 1200; nz.inputs['Detail'].default_value = 6
    bp = N.new('ShaderNodeBump'); bp.inputs['Strength'].default_value = 0.06
    L.new(nz.outputs['Fac'], bp.inputs['Height']); L.new(bp.outputs['Normal'], b.inputs['Normal'])
    sm = N.new('ShaderNodeTexNoise'); sm.inputs['Scale'].default_value = 4; mr = N.new('ShaderNodeMapRange')
    mr.inputs['To Min'].default_value = 0.4; mr.inputs['To Max'].default_value = 0.65
    L.new(sm.outputs['Fac'], mr.inputs['Value']); L.new(mr.outputs['Result'], b.inputs['Roughness'])
    return m


def tela(nombre='tela', color=(0.025, 0.03, 0.045)):
    m = principled(nombre, color, 0.95)
    N = m.node_tree.nodes; L = m.node_tree.links; b = N['Principled BSDF']
    b.inputs['Sheen Weight'].default_value = 0.7; b.inputs['Sheen Tint'].default_value = (0.6, 0.6, 0.7, 1)
    wv = N.new('ShaderNodeTexWave'); wv.inputs['Scale'].default_value = 180; wv.wave_type = 'BANDS'
    vo = N.new('ShaderNodeTexVoronoi'); vo.inputs['Scale'].default_value = 600
    mx = N.new('ShaderNodeMath'); mx.operation = 'ADD'
    L.new(wv.outputs['Fac'], mx.inputs[0]); L.new(vo.outputs['Distance'], mx.inputs[1])
    bp = N.new('ShaderNodeBump'); bp.inputs['Strength'].default_value = 0.3
    L.new(mx.outputs[0], bp.inputs['Height']); L.new(bp.outputs['Normal'], b.inputs['Normal'])
    return m


def secuencia(ruta, nfr):
    img = bpy.data.images.load(ruta); img.source = 'SEQUENCE'
    return img


def mat_llamas(fuerza=12.0, desfase=0):
    """Llamas reales recoloreadas por luminancia: negro→rojo oscuro→naranja→amarillo→casi blanco (núcleo)."""
    m = bpy.data.materials.new(f'llamas_{desfase}'); m.use_nodes = True
    N = m.node_tree.nodes; L = m.node_tree.links
    for n in list(N): N.remove(n)
    out = N.new('ShaderNodeOutputMaterial'); em = N.new('ShaderNodeEmission'); tx = N.new('ShaderNodeTexImage')
    tx.image = secuencia(FUEGO, NFR); tx.image_user.frame_duration = NFR; tx.image_user.use_auto_refresh = True; tx.image_user.use_cyclic = True; tx.image_user.frame_offset = desfase
    bw = N.new('ShaderNodeRGBToBW'); cr = N.new('ShaderNodeValToRGB'); r = cr.color_ramp
    r.elements[0].position = 0.08; r.elements[0].color = (0, 0, 0, 1)
    r.elements[1].position = 0.95; r.elements[1].color = (1.0, 0.92, 0.75, 1)
    for p, c in ((0.25, (0.35, 0.03, 0.0, 1)), (0.5, (1.0, 0.25, 0.02, 1)), (0.75, (1.0, 0.62, 0.12, 1))):
        e = r.elements.new(p); e.color = c
    fz = N.new('ShaderNodeMath'); fz.operation = 'MULTIPLY'; fz.inputs[1].default_value = fuerza
    L.new(tx.outputs['Color'], bw.inputs['Color']); L.new(bw.outputs['Val'], cr.inputs['Fac'])
    L.new(cr.outputs['Color'], em.inputs['Color']); L.new(bw.outputs['Val'], fz.inputs[0]); L.new(fz.outputs[0], em.inputs['Strength'])
    L.new(em.outputs['Emission'], out.inputs['Surface'])
    return m


def mat_humo_oscuro():
    """Humo negro que tapa parte del cristal: opaco donde el vídeo de humo es claro, transparente donde es negro."""
    m = bpy.data.materials.new('humo_oscuro'); m.use_nodes = True
    N = m.node_tree.nodes; L = m.node_tree.links
    for n in list(N): N.remove(n)
    out = N.new('ShaderNodeOutputMaterial'); tx = N.new('ShaderNodeTexImage')
    tx.image = secuencia(HUMO, NFR); tx.image_user.frame_duration = NFR; tx.image_user.use_auto_refresh = True; tx.image_user.use_cyclic = True
    bw = N.new('ShaderNodeRGBToBW'); mr = N.new('ShaderNodeMapRange'); mr.inputs['From Min'].default_value = float(os.environ.get('HUMO_MIN', '0.45')); mr.inputs['From Max'].default_value = 1.0
    tr = N.new('ShaderNodeBsdfTransparent'); df = N.new('ShaderNodeBsdfDiffuse'); df.inputs['Color'].default_value = (0.012, 0.01, 0.01, 1)
    mx = N.new('ShaderNodeMixShader')
    L.new(tx.outputs['Color'], bw.inputs['Color']); L.new(bw.outputs['Val'], mr.inputs['Value'])
    # bordes suaves: el humo se desvanece hacia los bordes del plano (sin línea dura en el cristal)
    tg = N.new('ShaderNodeTexCoord'); sg = N.new('ShaderNodeSeparateXYZ'); L.new(tg.outputs['Generated'], sg.inputs['Vector'])
    fy = N.new('ShaderNodeMapRange'); fy.inputs['From Min'].default_value = 0.0; fy.inputs['From Max'].default_value = 0.45; fy.interpolation_type = 'SMOOTHSTEP'
    L.new(sg.outputs['Y'], fy.inputs['Value'])
    mk = N.new('ShaderNodeMath'); mk.operation = 'MULTIPLY'; L.new(mr.outputs['Result'], mk.inputs[0]); L.new(fy.outputs['Result'], mk.inputs[1])
    L.new(mk.outputs[0], mx.inputs['Fac']); L.new(tr.outputs['BSDF'], mx.inputs[1]); L.new(df.outputs['BSDF'], mx.inputs[2])
    L.new(mx.outputs['Shader'], out.inputs['Surface'])
    return m


def cubo(nombre, loc, dim, mat, bisel=0.02, seg=3):
    bpy.ops.mesh.primitive_cube_add(size=1, location=loc); o = bpy.context.object; o.name = nombre
    o.scale = dim; bpy.ops.object.transform_apply(scale=True)
    if bisel:
        bv = o.modifiers.new('b', 'BEVEL'); bv.width = bisel; bv.segments = seg
    o.data.materials.append(mat)
    bpy.ops.object.shade_smooth()
    return o


PANEL = panel_cabina(); TELA = tela(); TELA2 = tela('tela_gris', (0.05, 0.055, 0.065))
NEGRO_BRILLO = principled('pantalla', (0.005, 0.006, 0.008), 0.12)
PLASTICO_OSC = principled('plastico_osc', (0.04, 0.04, 0.045), 0.45)
JUNTA = principled('junta', (0.08, 0.075, 0.07), 0.8)
CRIST = bpy.data.materials.new('cristal'); CRIST.use_nodes = True
cb = CRIST.node_tree.nodes['Principled BSDF']; cb.inputs['Transmission Weight'].default_value = 1.0; cb.inputs['Roughness'].default_value = 0.03; cb.inputs['IOR'].default_value = 1.49
PERSIANA = principled('persiana', (0.62, 0.6, 0.56), 0.55)
pN = PERSIANA.node_tree.nodes; pL = PERSIANA.node_tree.links
wv = pN.new('ShaderNodeTexWave'); wv.inputs['Scale'].default_value = 60; wv.bands_direction = 'Z'
bpp = pN.new('ShaderNodeBump'); bpp.inputs['Strength'].default_value = 0.2
pL.new(wv.outputs['Fac'], bpp.inputs['Height']); pL.new(bpp.outputs['Normal'], pN['Principled BSDF'].inputs['Normal'])

# ---------------- pared de cabina (eje x = eje del avión; la pared en y = 0, la cabina en y < 0)
pared = cubo('pared', (0, 0.03, 1.2), (4.0, 0.06, 2.0), PANEL, bisel=0)
VENT = [-0.53, 0.0, 0.53]
VW, VH, VR = 0.44, 0.5, 0.11                  # hueco: rectángulo redondeado casi cuadrado (1:1,14 real; en pantalla, oblicuo, ≈1:1,6)                      # paso entre ventanillas ≈ 0,53 m
for vx in VENT:
    bpy.ops.mesh.primitive_cube_add(size=1, location=(vx, 0.03, 1.12)); h = bpy.context.object
    h.scale = (VW, 0.4, VH); bpy.ops.object.transform_apply(scale=True)
    # rectángulo redondeado: solo se redondean las 4 aristas paralelas a Y (sin labio de arco en las caras)
    bmc = bmesh.new(); bmc.from_mesh(h.data)
    ed = [e for e in bmc.edges if abs((e.verts[0].co - e.verts[1].co).normalized().y) > 0.99]
    bmesh.ops.bevel(bmc, geom=ed, offset=VR, segments=12, affect='EDGES', profile=0.5); bmc.to_mesh(h.data); bmc.free()
    bo = pared.modifiers.new('h', 'BOOLEAN'); bo.object = h; bo.operation = 'DIFFERENCE'
    bpy.context.view_layer.objects.active = pared; bpy.ops.object.modifier_apply(modifier='h')
    e = h.copy(); e.data = h.data.copy(); bpy.context.collection.objects.link(e); e.location = (vx, 0.13, 1.12); e.scale = (1, 0.4, 1)
    bmm = bmesh.new(); bmm.from_mesh(e.data)
    bmesh.ops.delete(bmm, geom=[f for f in bmm.faces if abs(f.normal.y) > 0.95], context='FACES'); bmm.to_mesh(e.data); bmm.free()
    e.modifiers.new('g', 'SOLIDIFY').thickness = 0.012; e.data.materials.append(PANEL)
    for pg in e.data.polygons: pg.use_smooth = True
    for yy in (0.17, 0.205):
        g = h.copy(); g.data = h.data.copy(); bpy.context.collection.objects.link(g); g.location = (vx, yy, 1.12); g.scale = (0.94, 0.01, 0.95)
        g.data.materials.append(CRIST)
    # persiana medio subida (la de la ventanilla central, a un tercio)
    # persiana bajando por dentro del marco (queda recortada por el túnel del hueco)
    baja = 0.14 if vx == 0.0 else 0.05
    cubo(f'persiana_{vx}', (vx, 0.075, 1.12 + VH / 2 - baja / 2 + 0.05), (VW + 0.08, 0.006, baja + 0.1), PERSIANA, bisel=0)
    h.hide_render = True
# juntas de panel y moldura inferior (marco de ventanillas)
for jx in (-0.265, 0.265, 0.795, -0.795):
    cubo(f'junta_{jx}', (jx, -0.001, 1.2), (0.004, 0.004, 2.0), JUNTA, bisel=0)
cubo('moldura', (0, -0.03, 0.72), (4.0, 0.08, 0.06), PANEL, bisel=0.015)
cubo('reposabrazos_pared', (0, -0.12, 0.62), (4.0, 0.18, 0.05), PANEL, bisel=0.02)
cubo('suelo', (0, -1.5, 0.0), (5.0, 3.5, 0.02), principled('moqueta', (0.04, 0.045, 0.06), 0.95), bisel=0)

# ---------------- fila delantera en primer plano (v3): respaldos curvos con funda en el reposacabezas, solo en el tercio izquierdo
FX = 0.62
def respaldo(nombre, loc, dim, mat, estrecha=0.86, incl=8):
    """Respaldo acolchado: caja con la parte alta más estrecha, inclinada hacia atrás, bisel + subdivisión (contorno curvo)."""
    bpy.ops.mesh.primitive_cube_add(size=1, location=loc); o = bpy.context.object; o.name = nombre
    o.scale = dim; bpy.ops.object.transform_apply(scale=True)
    for v in o.data.vertices:
        if v.co.z > 0: v.co.y *= estrecha; v.co.x *= 0.8
    o.rotation_euler = (0, math.radians(incl), 0)
    bv = o.modifiers.new('b', 'BEVEL'); bv.width = min(dim) * 0.35; bv.segments = 4
    ss = o.modifiers.new('s', 'SUBSURF'); ss.levels = 2; ss.render_levels = 2
    o.data.materials.append(mat); bpy.ops.object.shade_smooth()
    return o
FUNDA = tela('funda', (0.55, 0.56, 0.58))
for i, sy in enumerate((-0.68, -1.16)):
    respaldo(f'respaldo_{i}', (FX, sy, 0.72), (0.14, 0.46, 0.78), TELA)
    respaldo(f'reposacab_{i}', (FX + 0.05, sy, 1.17), (0.14, 0.34, 0.2), TELA2, estrecha=0.92, incl=10)
    respaldo(f'funda_{i}', (FX + 0.1, sy, 1.2), (0.025, 0.28, 0.13), FUNDA, estrecha=0.95, incl=10)
    cubo(f'pantalla_{i}', (FX + 0.075, sy, 0.88), (0.006, 0.24, 0.15), NEGRO_BRILLO, bisel=0.004)
    cubo(f'bandeja_{i}', (FX + 0.058, sy, 0.64), (0.01, 0.34, 0.2), PLASTICO_OSC, bisel=0.008)
cubo('reposabrazos_0', (FX - 0.2, -0.92, 0.55), (0.42, 0.05, 0.06), PLASTICO_OSC, bisel=0.02)
# luz de recorte: el fuego dibuja el borde de los respaldos (no se ve en cámara)
bpy.ops.object.light_add(type='SPOT', location=(FX - 0.3, 0.0, 1.3)); lc = bpy.context.object
lc.data.color = (1.0, 0.42, 0.1); lc.data.energy = 15; lc.data.spot_size = math.radians(45); lc.data.shadow_soft_size = 0.04
bpy.ops.object.empty_add(location=(FX, -0.71, 1.05)); obj_rec = bpy.context.object
tr = lc.constraints.new('TRACK_TO'); tr.target = obj_rec; tr.track_axis = 'TRACK_NEGATIVE_Z'; tr.up_axis = 'UP_Y'
lc.visible_camera = False
# luz rasante desde la ventanilla de la fila de la cámara: deja ver la tela del respaldo y le dibuja el borde derecho
for nom, pos, en in (('rasante', (1.15, 0.0, 1.32), 5.0), ('cenital', (FX - 0.2, -0.2, 1.6), 6.0)):
    bpy.ops.object.light_add(type='SPOT', location=pos); lx = bpy.context.object; lx.name = nom
    lx.data.color = (1.0, 0.45, 0.12); lx.data.energy = en; lx.data.spot_size = math.radians(40); lx.data.shadow_soft_size = 0.05
    tx_ = lx.constraints.new('TRACK_TO'); tx_.target = obj_rec; tx_.track_axis = 'TRACK_NEGATIVE_Z'; tx_.up_axis = 'UP_Y'
    lx.visible_camera = False
    dx_ = lx.data.driver_add('energy'); dx_.driver.expression = f'{en} * (1 + 0.3*sin(frame*0.7+1.3)*sin(frame*0.29))'
dc = lc.data.driver_add('energy'); dc.driver.expression = '15 * (1 + 0.3*sin(frame*0.8)*sin(frame*0.31+2))'

# ---------------- fuera: llamas (plano emisivo) y humo oscuro delante; humo dentro de la cabina (volumen)
bpy.ops.mesh.primitive_plane_add(size=1, location=(0.25, 0.4, 1.12), rotation=(math.pi / 2, 0, 0)); fu = bpy.context.object
fu.scale = (1.0, 1.0, 1); fu.data.materials.append(mat_llamas(16.0))
# ventanilla de la izquierda: otro tramo de llamas, más tenue y desfasado (se lee «hay fuego en varias ventanillas»)
bpy.ops.mesh.primitive_plane_add(size=1, location=(-0.42, 0.4, 1.08), rotation=(math.pi / 2, 0, 0)); fu2 = bpy.context.object
fu2.scale = (1.0, 1.0, 1); fu2.data.materials.append(mat_llamas(3.5, 60))
bpy.ops.mesh.primitive_plane_add(size=1, location=(-0.1, 0.3, 1.35), rotation=(math.pi / 2, 0, 0)); hu = bpy.context.object
hu.scale = (1.8, 0.8, 1); hu.data.materials.append(mat_humo_oscuro())
bpy.ops.mesh.primitive_cube_add(size=1, location=(0.1, -0.6, 1.35)); vol = bpy.context.object
vol.scale = (2.4, 1.2, 0.9); mv = bpy.data.materials.new('humo_cabina'); mv.use_nodes = True
Nv = mv.node_tree.nodes; Lv = mv.node_tree.links; Nv.remove(Nv['Principled BSDF'])
pv = Nv.new('ShaderNodeVolumePrincipled'); pv.inputs['Color'].default_value = (0.55, 0.52, 0.5, 1)
nz = Nv.new('ShaderNodeTexNoise'); nz.inputs['Scale'].default_value = 2.2; nz.inputs['Detail'].default_value = 6
mr = Nv.new('ShaderNodeMapRange'); mr.inputs['From Min'].default_value = 0.45; mr.inputs['From Max'].default_value = 0.75; mr.inputs['To Max'].default_value = 1.6
Lv.new(nz.outputs['Fac'], mr.inputs['Value']); Lv.new(mr.outputs['Result'], pv.inputs['Density'])
Lv.new(pv.outputs['Volume'], Nv['Material Output'].inputs['Volume']); vol.data.materials.append(mv)
# el humo se mueve despacio (la textura se desplaza con los fotogramas)
mp = Nv.new('ShaderNodeMapping'); tc = Nv.new('ShaderNodeTexCoord'); Lv.new(tc.outputs['Object'], mp.inputs['Vector']); Lv.new(mp.outputs['Vector'], nz.inputs['Vector'])
d = mp.inputs['Location'].driver_add('default_value', 2); d.driver.expression = 'frame*0.004'

# ---------------- luz del fuego (entra por las ventanillas, parpadea) y relleno frío muy bajo
for vx, en in ((-0.53, 1.5), (0.0, 3.0), (0.53, 7.0)):
    bpy.ops.object.light_add(type='AREA', location=(vx, -0.25, 1.12)); la = bpy.context.object
    la.rotation_euler = (math.pi / 2, 0, 0); la.data.shape = 'RECTANGLE'; la.data.size = 0.32; la.data.size_y = 0.46
    la.data.color = (1.0, 0.45, 0.12); la.data.energy = en
    la.visible_camera = False; la.visible_glossy = False; la.visible_transmission = False
    dd = la.data.driver_add('energy'); dd.driver.expression = f'{en} * (1 + 0.35*sin(frame*0.9+{vx*7:.2f})*sin(frame*0.37+1))'
bpy.ops.object.light_add(type='AREA', location=(1.6, -2.4, 2.3)); lr = bpy.context.object
lr.data.color = (0.35, 0.5, 0.9); lr.data.energy = 2; lr.data.size = 2.0; lr.rotation_euler = (math.radians(55), 0, math.radians(125))
w = bpy.data.worlds.new('noche'); sc.world = w; w.use_nodes = True
w.node_tree.nodes['Background'].inputs['Color'].default_value = (0.002, 0.003, 0.006, 1)

# ---------------- cámara: asiento de pasillo, oblicua hacia la ventanilla; 32 mm; foco en la ventanilla central
CAMP = tuple(map(float, os.environ.get('CAM', '1.62,-1.05,1.26').split(',')))
FOCP = tuple(map(float, os.environ.get('FOCO', '0.22,0.15,1.08').split(',')))
bpy.ops.object.camera_add(location=CAMP); cam = bpy.context.object; sc.camera = cam; cam.data.lens = float(os.environ.get('LENTE', '50'))
bpy.ops.object.empty_add(location=FOCP); foco = bpy.context.object
t = cam.constraints.new('TRACK_TO'); t.target = foco; t.track_axis = 'TRACK_NEGATIVE_Z'; t.up_axis = 'UP_Y'
cam.keyframe_insert('location', frame=1); cam.location = (CAMP[0] - 0.1, CAMP[1] + 0.06, CAMP[2] - 0.01); cam.keyframe_insert('location', frame=125)

C.cine(sc, niebla=(0.06, 0.045, 0.04), niebla_ini=0.5, niebla_prof=6.0, niebla_fuerza=0.15, glare=0.5, umbral=0.9,
       dispersion=0.004, cam_foco=[(cam, foco, 2.8)])
sc.cycles.samples = SPP
sc.render.image_settings.file_format = 'JPEG'; sc.render.image_settings.quality = 94
os.makedirs(OUT, exist_ok=True); sc.render.filepath = os.path.join(OUT, 'f_')
bpy.ops.render.render(animation=True)
