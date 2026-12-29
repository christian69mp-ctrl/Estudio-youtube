"""Shapira · planos 3D «calidad cine» (D-ESTUDIO-087) · la estela de Mesha en el desierto (RECREACIÓN 3D).
La inscripción son TRAZOS ABSTRACTOS generados (no el texto moabita real). Sin personas.
Uso: blender -b --python estela.py -- <modo> <carpeta_salida> [ini fin]
modos: calco (A5, atardecer, un papel húmedo apretado contra las letras) · rota (A6, de noche: brasas, la piedra se raja y se parte)
Texturas CC0 (Poly Haven) en ~/polyhaven: dark_rock_02, dry_ground_rocks, burned_ground_01, leather_white; HDRI dikhololo_sunset, kiara_9_dusk."""
import bpy, bmesh, sys, math, random, os
from mathutils import Vector
sys.path.insert(0, '/home/user/Estudio-youtube/ESTUDIO/herramientas/cine3d')
import cine3d as C

arg = sys.argv[sys.argv.index('--') + 1:]
MODO, OUT = arg[0], arg[1]
FPS = 24
DUR = {'calco': 5.6, 'rota': 8.3, 'rota2': 8.3}[MODO]
NF = int(DUR * FPS)
INI, FIN = (int(arg[2]), int(arg[3])) if len(arg) > 3 else (1, NF)
R = random.Random(11)
os.makedirs(OUT, exist_ok=True)

bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene
sc.render.engine = 'CYCLES'; sc.cycles.device = 'CPU'
sc.cycles.samples = int(os.environ.get('MUESTRAS', 24)); sc.cycles.use_denoising = True   # bpy 5.3.1 de PyPI: con OpenImageDenoise
try: sc.cycles.denoiser = 'OPENIMAGEDENOISE'
except Exception: pass
sc.render.resolution_x, sc.render.resolution_y = (640, 360) if os.environ.get('PREVIA') else (1280, 720)
sc.render.fps = FPS; sc.frame_start, sc.frame_end = 1, NF
sc.render.use_motion_blur = True; sc.render.motion_blur_shutter = 0.5
try: sc.view_settings.view_transform = 'AgX'; sc.view_settings.look = 'AgX - Medium High Contrast'
except Exception: pass
sc.cycles.max_bounces = 4; sc.cycles.diffuse_bounces = 2; sc.cycles.glossy_bounces = 2

def pbr_uv(nombre, base, rep=(1, 1), bump=0.5, tinte=(1, 1, 1), extra_bump=None):
    m = bpy.data.materials.new(nombre); m.use_nodes = True; nt = m.node_tree; Nn = nt.nodes; Ln = nt.links; b = Nn['Principled BSDF']
    tc = Nn.new('ShaderNodeTexCoord'); mp = Nn.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value = (rep[0], rep[1], 1)
    Ln.new(tc.outputs['UV'], mp.inputs['Vector'])
    def tex(suf, col=True):
        t = Nn.new('ShaderNodeTexImage'); t.image = bpy.data.images.load(f'{C.PH}{base}_{suf}_2k.jpg', check_existing=True)
        if not col: t.image.colorspace_settings.name = 'Non-Color'
        Ln.new(mp.outputs['Vector'], t.inputs['Vector']); return t
    d = tex('diff'); r = tex('rough', False); n = tex('nor_gl', False)
    mul = Nn.new('ShaderNodeMixRGB'); mul.blend_type = 'MULTIPLY'; mul.inputs['Fac'].default_value = 1.0; mul.inputs['Color2'].default_value = (*tinte, 1)
    Ln.new(d.outputs['Color'], mul.inputs['Color1']); Ln.new(mul.outputs['Color'], b.inputs['Base Color']); Ln.new(r.outputs['Color'], b.inputs['Roughness'])
    nm = Nn.new('ShaderNodeNormalMap'); nm.inputs['Strength'].default_value = bump; Ln.new(n.outputs['Color'], nm.inputs['Color'])
    if extra_bump:   # letras grabadas: relieve propio encima del mapa de normales
        ti = Nn.new('ShaderNodeTexImage'); ti.image = bpy.data.images.load(extra_bump, check_existing=True); ti.image.colorspace_settings.name = 'Non-Color'
        ti.extension = 'CLIP'
        # coordenadas de la cara frontal: u = (x + 0,355) / 0,71 · v = z / 1,26 (objeto), sin depender del desplegado UV
        sx = Nn.new('ShaderNodeSeparateXYZ'); Ln.new(tc.outputs['Object'], sx.inputs[0])
        mu = Nn.new('ShaderNodeMath'); mu.operation = 'MULTIPLY_ADD'; mu.inputs[1].default_value = 1 / 0.71; mu.inputs[2].default_value = 0.5
        mv_ = Nn.new('ShaderNodeMath'); mv_.operation = 'MULTIPLY'; mv_.inputs[1].default_value = 1 / 1.26
        Ln.new(sx.outputs['X'], mu.inputs[0]); Ln.new(sx.outputs['Z'], mv_.inputs[0])
        cb = Nn.new('ShaderNodeCombineXYZ'); Ln.new(mu.outputs[0], cb.inputs['X']); Ln.new(mv_.outputs[0], cb.inputs['Y'])
        Ln.new(cb.outputs[0], ti.inputs['Vector'])
        bu = Nn.new('ShaderNodeBump'); bu.inputs['Strength'].default_value = 1.0; bu.invert = True
        Ln.new(ti.outputs['Color'], bu.inputs['Height']); Ln.new(nm.outputs['Normal'], bu.inputs['Normal']); Ln.new(bu.outputs['Normal'], b.inputs['Normal'])
        dk = Nn.new('ShaderNodeMixRGB'); dk.blend_type = 'MULTIPLY'; dk.inputs['Color2'].default_value = (0.3, 0.3, 0.3, 1)
        Ln.new(ti.outputs['Color'], dk.inputs['Fac']); Ln.new(mul.outputs['Color'], dk.inputs['Color1']); Ln.new(dk.outputs['Color'], b.inputs['Base Color'])
    else:
        Ln.new(nm.outputs['Normal'], b.inputs['Normal'])
    return m

# --- inscripción ABSTRACTA (líneas de trazos cortos, no escritura real) como mapa de relieve
from PIL import Image as PI, ImageDraw as PD, ImageFilter as PF
TW, TH = 1400, 2400; im = PI.new('L', (TW, TH), 0); d = PD.Draw(im); rr = random.Random(5)
def glifo(x, y, s):
    """glifo ABSTRACTO al modo de una escritura lineal incisa: rayas, ángulos y algún círculo pequeño, misma anchura y profundidad"""
    for _ in range(rr.choice((2, 2, 3))):
        k = rr.choice((0, 0, 1, 1, 2, 3)); j = lambda: rr.randint(-s // 2, s // 2)
        if k == 0: d.line((x + j() // 2, y - s, x + j() // 2, y + s), fill=255, width=4)                  # raya
        elif k == 1:                                                                                     # ángulo
            px, py = x + j(), y + j(); d.line((px, py, x + j(), y - s), fill=255, width=4); d.line((px, py, x + j(), y + s), fill=255, width=4)
        elif k == 2: r_ = rr.randint(4, 7); d.ellipse((x - r_, y - r_ + j() // 2, x + r_, y + r_ + j() // 2), outline=255, width=4)   # círculo pequeño
        else: d.line((x - s // 2, y + j() // 2, x + s // 2, y + j() // 2), fill=255, width=4)               # travesaño
for fila in range(34):
    y0 = 240 + fila * 62 + rr.randint(-4, 4); incl = rr.uniform(-0.008, 0.008)
    d.line((90, y0 + 30, TW - 90, y0 + 30 + int(incl * TW)), fill=34, width=2)   # línea guía muy tenue
    x = 100 + rr.randint(0, 40)
    while x < TW - 110 - rr.randint(0, 150):
        s_ = rr.randint(12, 20); glifo(x, int(y0 + incl * x), s_); x += s_ + rr.randint(12, 26)
        if rr.random() < 0.12: d.ellipse((x - 3, y0 - 3, x + 3, y0 + 3), fill=255); x += 18   # separador de palabras
# perfil en V: profundidad = distancia al borde del trazo (bordes nítidos, fondo en punta)
import numpy as _np, cv2 as _cv
_m = (_np.asarray(im) > 128).astype(_np.uint8)
_dt = _cv.distanceTransform(_m, _cv.DIST_L2, 3); _v = _np.clip(_dt / 2.2, 0, 1)
_guia = (_np.asarray(im) > 20) & (_m == 0)
_out = _v * 255 + _guia * 18
im = PI.fromarray(_out.clip(0, 255).astype(_np.uint8))
im = im.filter(PF.GaussianBlur(1.2)); RUTA_INS = os.path.join(OUT, '_inscripcion_abstracta.png'); im.save(RUTA_INS)

# --- la estela: losa de basalto con la parte de arriba redondeada, ~1,24 × 0,71 × 0,36 m
def contorno(n=40):
    pts = [(-0.355, 0.0), (0.355, 0.0), (0.355, 0.95)]
    for i in range(1, n):
        a = math.pi * i / n; pts.append((0.355 * math.cos(a), 0.95 + 0.29 * math.sin(a)))
    pts.append((-0.355, 0.95)); return pts
def losa(pts, grosor, nombre, mat):
    me = bpy.data.meshes.new(nombre); bm = bmesh.new()
    vs = [bm.verts.new((x, -grosor / 2, z)) for x, z in pts]; f = bm.faces.new(vs)
    ext = bmesh.ops.extrude_face_region(bm, geom=[f]); vv = [e for e in ext['geom'] if isinstance(e, bmesh.types.BMVert)]
    bmesh.ops.translate(bm, vec=(0, grosor, 0), verts=vv); bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    bm.to_mesh(me); bm.free(); o = bpy.data.objects.new(nombre, me); bpy.context.collection.objects.link(o)
    bpy.context.view_layer.objects.active = o; o.select_set(True)
    bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.mesh.select_all(action='SELECT'); bpy.ops.uv.cube_project(cube_size=1.3); bpy.ops.object.mode_set(mode='OBJECT')
    bv = o.modifiers.new('bisel', 'BEVEL'); bv.width = 0.02; bv.segments = 3
    o.data.materials.append(mat); return o

PIEDRA_VIEJA = None
def basalto(uv_frente=True):
    """basalto negro mate, con grano y vesículas, y la inscripción incisa (A5 aprobado)"""
    mb = bpy.data.materials.new('basalto_pulido'); mb.use_nodes = True; nb_ = mb.node_tree; bb = nb_.nodes['Principled BSDF']
    tcb = nb_.nodes.new('ShaderNodeTexCoord'); tib = nb_.nodes.new('ShaderNodeTexImage'); tib.image = bpy.data.images.load(f'{C.PH}dark_rock_02_diff_2k.jpg')
    mpb = nb_.nodes.new('ShaderNodeMapping'); mpb.inputs['Scale'].default_value = (2.5, 4.0, 1); nb_.links.new(tcb.outputs['UV'], mpb.inputs['Vector']); nb_.links.new(mpb.outputs['Vector'], tib.inputs['Vector'])
    osc = nb_.nodes.new('ShaderNodeMixRGB'); osc.blend_type = 'MULTIPLY'; osc.inputs['Fac'].default_value = 1; osc.inputs['Color2'].default_value = (0.085, 0.083, 0.08, 1)
    nb_.links.new(tib.outputs['Color'], osc.inputs['Color1'])
    tii = nb_.nodes.new('ShaderNodeTexImage'); tii.image = bpy.data.images.load(RUTA_INS); tii.image.colorspace_settings.name = 'Non-Color'; nb_.links.new(tcb.outputs['UV'], tii.inputs['Vector'])
    surco = nb_.nodes.new('ShaderNodeMixRGB'); surco.inputs['Color2'].default_value = (0.02, 0.018, 0.016, 1)
    nb_.links.new(tii.outputs['Color'], surco.inputs['Fac']); nb_.links.new(osc.outputs['Color'], surco.inputs['Color1']); nb_.links.new(surco.outputs['Color'], bb.inputs['Base Color'])
    rgh = nb_.nodes.new('ShaderNodeMapRange'); rgh.inputs['To Min'].default_value = 0.72; rgh.inputs['To Max'].default_value = 0.88
    nb_.links.new(tii.outputs['Color'], rgh.inputs['Value']); nb_.links.new(rgh.outputs['Result'], bb.inputs['Roughness'])   # pulido por el uso; el surco, mate
    vz = nb_.nodes.new('ShaderNodeTexVoronoi'); vz.inputs['Scale'].default_value = 260; nb_.links.new(tcb.outputs['UV'], vz.inputs['Vector'])
    vr = nb_.nodes.new('ShaderNodeMapRange'); vr.inputs['From Min'].default_value = 0.0; vr.inputs['From Max'].default_value = 0.18; vr.clamp = True
    nb_.links.new(vz.outputs['Distance'], vr.inputs['Value'])
    gz = nb_.nodes.new('ShaderNodeTexNoise'); gz.inputs['Scale'].default_value = 900; nb_.links.new(tcb.outputs['UV'], gz.inputs['Vector'])
    hb = nb_.nodes.new('ShaderNodeMath'); hb.operation = 'MULTIPLY_ADD'; hb.inputs[1].default_value = 0.25
    nb_.links.new(gz.outputs['Fac'], hb.inputs[0]); nb_.links.new(vr.outputs['Result'], hb.inputs[2])
    bvz = nb_.nodes.new('ShaderNodeBump'); bvz.inputs['Strength'].default_value = 0.5; bvz.inputs['Distance'].default_value = 0.0006
    nb_.links.new(hb.outputs[0], bvz.inputs['Height']); nb_.links.new(bvz.outputs['Normal'], bb.inputs['Normal'])   # grano y vesículas pequeñas
    return mb

piedra = pbr_uv('basalto', 'dark_rock_02', rep=(2.2, 2.2), bump=0.5, tinte=(0.5, 0.48, 0.46), extra_bump=RUTA_INS)

if MODO == 'calco':
    # detalle, no la estela entera: placa de basalto negro pulido con la inscripción INCISA en geometría real (desplazamiento),
    # y encima un papel húmedo, oscuro y arrugado que toma la forma del relieve. Cámara baja y rasante. Sin suelo.
    def placa(nombre, ancho, alto, cortes, z0=0.0):
        bpy.ops.mesh.primitive_grid_add(x_subdivisions=cortes, y_subdivisions=int(cortes * alto / ancho), size=1, location=(0, 0, z0))
        o = bpy.context.object; o.name = nombre; o.scale = (ancho, alto, 1); bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
        o.data.polygons.foreach_set('use_smooth', [True] * len(o.data.polygons)); return o
    tx_ins = bpy.data.textures.new('ins', 'IMAGE'); tx_ins.image = bpy.data.images.load(RUTA_INS); tx_ins.extension = 'EXTEND'
    est = placa('estela_frente', 0.70, 0.95, 640)
    d1 = est.modifiers.new('incision', 'DISPLACE'); d1.texture = tx_ins; d1.texture_coords = 'UV'; d1.strength = -0.004; d1.mid_level = 0.0
    tx_r = bpy.data.textures.new('rugos', 'CLOUDS'); tx_r.noise_scale = 0.25
    d2 = est.modifiers.new('rugosidad', 'DISPLACE'); d2.texture = tx_r; d2.strength = 0.004
    mb = basalto(uv_frente=True)
    est.data.materials.append(mb)
    est.rotation_euler[0] = math.radians(90); est.location = (0, 0, 0.475)
    cuerpo = losa(contorno(), 0.36, 'estela_cuerpo', mb); cuerpo.location.y = 0.183   # el bloque de piedra detrás de la cara inscrita
    bpy.ops.mesh.primitive_plane_add(size=30); suelo = bpy.context.object
    bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.uv.unwrap(); bpy.ops.object.mode_set(mode='OBJECT')
    suelo.data.materials.append(pbr_uv('suelo', 'dry_ground_rocks', rep=(10, 10), bump=1.0, tinte=(0.9, 0.75, 0.6)))
    # papel húmedo: la mitad de abajo, 2 mm por delante, con la misma incisión (algo suavizada) + arrugas; oscuro y brillante de agua
    pap = placa('papel', 0.46, 0.50, 300)
    pap.rotation_euler[2] = 0.0
    # sus UV deben coincidir con la zona de la piedra que cubre: zona u ∈ [0,177; 0,823], v ∈ [0,10; 0,50]
    uvl = pap.data.uv_layers.active.data
    for lp in pap.data.loops:
        u, v = uvl[lp.index].uv; uvl[lp.index].uv = (0.177 + u * 0.646, 0.10 + v * 0.40)
    import bmesh as _bm
    bmp = _bm.new(); bmp.from_mesh(pap.data); rr2 = random.Random(3)
    fuera = [v for v in bmp.verts if (abs(v.co.x) > 0.23 - 0.005 * (1 + math.sin(v.co.y * 90 + 6 * rr2.random()) + math.sin(v.co.y * 31))) or (abs(v.co.y) > 0.25 - 0.005 * (1 + math.sin(v.co.x * 83) + math.sin(v.co.x * 27)))]
    _bm.ops.delete(bmp, geom=fuera, context='VERTS'); bmp.to_mesh(pap.data); bmp.free()
    d3 = pap.modifiers.new('relieve', 'DISPLACE'); d3.texture = tx_ins; d3.texture_coords = 'UV'; d3.strength = 0.0024; d3.mid_level = 0.0   # el calco saca las letras en relieve (crestas)
    tx_a = bpy.data.textures.new('arrugas', 'CLOUDS'); tx_a.noise_scale = 0.05; tx_a.noise_depth = 3
    d4 = pap.modifiers.new('arrugas', 'DISPLACE'); d4.texture = tx_a; d4.strength = 0.006
    sm = pap.modifiers.new('suave', 'SMOOTH'); sm.factor = 0.6; sm.iterations = 4
    mp_ = bpy.data.materials.new('papel_mojado'); mp_.use_nodes = True; bp = mp_.node_tree.nodes['Principled BSDF']
    bp.inputs['Base Color'].default_value = (0.06, 0.058, 0.054, 1); bp.inputs['Roughness'].default_value = 0.4
    try: bp.inputs['Subsurface Weight'].default_value = 0.15; bp.inputs['Coat Weight'].default_value = 0.25; bp.inputs['Coat Roughness'].default_value = 0.2
    except Exception: pass
    pap.data.materials.append(mp_)
    pap.rotation_euler = (math.radians(90), math.radians(-2.5), 0); pap.location = (0.02, -0.0035, 0.62 - 0.62 + 0.10 * 1.24 + 0.25 * 1.24 - 0.0)
    pap.location.z = (0.10 + 0.20) * 0.95   # centro vertical de la zona cubierta
    # el papel se pega: llega separado 4 cm y se aprieta contra la piedra en el primer 40 %
    for f, y in ((1, -0.04), (int(NF * 0.4), -0.0035)):
        pap.location.y = y; pap.keyframe_insert('location', frame=f)
    # luz: sol rasante de atardecer desde la izquierda (realza el relieve) + cielo de atardecer muy tenue
    w = bpy.data.worlds.new('mundo'); sc.world = w; w.use_nodes = True
    env = w.node_tree.nodes.new('ShaderNodeTexEnvironment'); env.image = bpy.data.images.load(C.PH + 'industrial_sunset_02_puresky_2k.hdr')
    w.node_tree.links.new(env.outputs['Color'], w.node_tree.nodes['Background'].inputs['Color']); w.node_tree.nodes['Background'].inputs['Strength'].default_value = 0.18
    bpy.ops.object.light_add(type='SUN'); sol = bpy.context.object; sol.data.energy = 7.0; sol.data.color = (1.0, 0.58, 0.28)
    sol.rotation_euler = (math.radians(87), 0, math.radians(-82)); sol.data.angle = math.radians(0.8)
    # luz de recorte cálida, rasante desde el otro lado: dibuja los bordes de los surcos
    bpy.ops.object.light_add(type='AREA', location=(0.9, 0.25, 0.55)); rec = bpy.context.object; rec.data.energy = 60; rec.data.size = 0.3
    rec.data.color = (1.0, 0.55, 0.25); bpy.ops.object.empty_add(location=(0, 0, 0.35)); tgt = bpy.context.object
    ctr = rec.constraints.new('TRACK_TO'); ctr.target = tgt; ctr.track_axis = 'TRACK_NEGATIVE_Z'; ctr.up_axis = 'UP_Y'
    foco_pt, f_stop = (0.0, 0.0, 0.40), 2.8
    def camino(u): return (-0.66 + 0.22 * u, -0.70 + 0.04 * u, 0.80 - 0.12 * u)   # baja la vista desde las letras al papel, de lado (luz rasante)   # baja y rasante, recorre las letras hacia el papel

elif MODO == 'rota2':
    # A6 v2: la estela ENTERA de basalto oscuro con la inscripción en relieve real, que se raja y se abre poco.
    # Fractura: 9 piezas por Voronoi perturbado con ruido (bordes vivos e irregulares, sin bisel); caras de rotura más claras y rugosas.
    import numpy as np
    ANCHO, ALTO = 0.71, 1.24
    bpy.ops.mesh.primitive_grid_add(x_subdivisions=470, y_subdivisions=820, size=1, location=(0, 0, 0)); g = bpy.context.object
    g.scale = (ANCHO, ALTO, 1); g.rotation_euler[0] = math.radians(90); bpy.ops.object.transform_apply(location=False, rotation=True, scale=True)
    g.location = (0, 0, ALTO / 2); bpy.ops.object.transform_apply(location=True, rotation=False, scale=False)   # cara en el plano y = 0, mirando a -y
    nf = len(g.data.polygons); cen = np.zeros(nf * 3); g.data.polygons.foreach_get('center', cen); cen = cen.reshape(-1, 3)
    X, Z = cen[:, 0], cen[:, 2]
    fuera = (Z > 0.95) & (X ** 2 / 0.355 ** 2 + (Z - 0.95) ** 2 / 0.29 ** 2 > 1.0)   # remate en arco
    rs = np.random.RandomState(7)
    semillas = [(-0.20, 0.18), (0.17, 0.12), (-0.05, 0.45), (0.22, 0.52), (-0.24, 0.66), (0.05, 0.82), (-0.15, 1.02), (0.18, 1.00), (0.30, 0.30)]
    def ruido(xx, zz, k):
        r_ = np.random.RandomState(100 + k); out = 0
        for fr, am in ((9, 0.035), (23, 0.014), (61, 0.006), (150, 0.0025)):
            for _ in range(2):
                a = r_.uniform(0, 2 * math.pi); out = out + am * np.sin(fr * (xx * math.cos(a) + zz * math.sin(a)) + r_.uniform(0, 6))
        return out
    dist = np.stack([np.hypot(X - sx, Z - sz) + ruido(X, Z, k) for k, (sx, sz) in enumerate(semillas)])
    etiqueta = np.argmin(dist, axis=0); etiqueta[fuera] = -1
    mb = basalto()
    # A6 v2 (Operaciones): gris negruzco, no pardo, y grano fino que se note al acercarse
    nt_ = mb.node_tree
    tib_ = next(n for n in nt_.nodes if n.type == 'TEX_IMAGE' and 'dark_rock' in n.image.name)
    osc_ = next(n for n in nt_.nodes if n.type == 'MIX_RGB' and n.blend_type == 'MULTIPLY')
    hs_ = nt_.nodes.new('ShaderNodeHueSaturation'); hs_.inputs['Saturation'].default_value = 0.15
    nt_.links.new(tib_.outputs['Color'], hs_.inputs['Color']); nt_.links.new(hs_.outputs['Color'], osc_.inputs['Color1'])
    osc_.inputs['Color2'].default_value = (0.06, 0.06, 0.062, 1)
    for n in nt_.nodes:
        if n.type == 'BUMP': n.inputs['Strength'].default_value = 1.0; n.inputs['Distance'].default_value = 0.0012
    mfr = bpy.data.materials.new('fractura'); mfr.use_nodes = True; bf = mfr.node_tree.nodes['Principled BSDF']
    bf.inputs['Base Color'].default_value = (0.085, 0.085, 0.088, 1)   # rotura fresca: gris, más clara que la cara; bf.inputs['Roughness'].default_value = 0.95
    nzf = mfr.node_tree.nodes.new('ShaderNodeTexNoise'); nzf.inputs['Scale'].default_value = 140; nzf.inputs['Detail'].default_value = 10
    bmpf = mfr.node_tree.nodes.new('ShaderNodeBump'); bmpf.inputs['Strength'].default_value = 1.0; bmpf.inputs['Distance'].default_value = 0.004
    mfr.node_tree.links.new(nzf.outputs['Fac'], bmpf.inputs['Height']); mfr.node_tree.links.new(bmpf.outputs['Normal'], bf.inputs['Normal'])
    tx_ins = bpy.data.textures.new('ins', 'IMAGE'); tx_ins.image = bpy.data.images.load(RUTA_INS); tx_ins.extension = 'EXTEND'
    tx_r = bpy.data.textures.new('rugos', 'CLOUDS'); tx_r.noise_scale = 0.25
    tx_b = bpy.data.textures.new('borde', 'CLOUDS'); tx_b.noise_scale = 0.012; tx_b.noise_depth = 4
    piezas, centros = [], []
    for k in range(len(semillas)):
        o = g.copy(); o.data = g.data.copy(); o.name = f'pieza{k}'; bpy.context.collection.objects.link(o)
        bm = bmesh.new(); bm.from_mesh(o.data); bm.faces.ensure_lookup_table()
        bmesh.ops.delete(bm, geom=[bm.faces[i] for i in np.nonzero(etiqueta != k)[0]], context='FACES')
        c = sum((v.co for v in bm.verts), Vector()) / max(1, len(bm.verts))
        for v in bm.verts: v.co -= c
        bm.to_mesh(o.data); bm.free(); o.location = c; centros.append(c)
        o.data.polygons.foreach_set('use_smooth', [True] * len(o.data.polygons))
        o.data.materials.append(mb); o.data.materials.append(mfr)
        o.vertex_groups.new(name='borde')
        so = o.modifiers.new('grosor', 'SOLIDIFY'); so.thickness = 0.36; so.offset = -1.0; so.use_rim = True; so.material_offset_rim = 1; so.rim_vertex_group = 'borde'
        d1 = o.modifiers.new('incision', 'DISPLACE'); d1.texture = tx_ins; d1.texture_coords = 'UV'; d1.strength = -0.004; d1.mid_level = 0.0
        d2 = o.modifiers.new('rugosidad', 'DISPLACE'); d2.texture = tx_r; d2.texture_coords = 'UV'; d2.strength = 0.003   # UV comunes: las juntas casan antes de romperse
        piezas.append(o)
    bpy.data.objects.remove(g)
    bpy.ops.mesh.primitive_plane_add(size=40); suelo = bpy.context.object
    bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.uv.unwrap(); bpy.ops.object.mode_set(mode='OBJECT')
    suelo.data.materials.append(pbr_uv('suelo', 'burned_ground_01', rep=(16, 16), bump=1.0, tinte=(0.8, 0.7, 0.6)))
    # luz: fuego bajo a la izquierda, rasante sobre la cara (saca el relieve) + relleno frío muy tenue
    bpy.ops.object.light_add(type='POINT', location=(-0.62, -0.40, 0.16)); fuego = bpy.context.object; fuego.data.color = (1.0, 0.55, 0.28); fuego.data.shadow_soft_size = 0.08
    bpy.ops.object.light_add(type='POINT', location=(-0.35, -0.6, 0.06)); brasa_l = bpy.context.object; brasa_l.data.color = (1.0, 0.35, 0.1); brasa_l.data.shadow_soft_size = 0.2
    bpy.ops.object.light_add(type='AREA', location=(0.9, -0.4, 1.4)); luna = bpy.context.object; luna.data.energy = 14; luna.data.size = 1.5; luna.data.color = (0.6, 0.7, 1.0)
    bpy.ops.object.empty_add(location=(0, 0, 0.6)); tgt = bpy.context.object
    ctr = luna.constraints.new('TRACK_TO'); ctr.target = tgt; ctr.track_axis = 'TRACK_NEGATIVE_Z'; ctr.up_axis = 'UP_Y'
    w = bpy.data.worlds.new('mundo'); sc.world = w; w.use_nodes = True
    env = w.node_tree.nodes.new('ShaderNodeTexEnvironment'); env.image = bpy.data.images.load(C.PH + 'kiara_9_dusk_2k.hdr')
    w.node_tree.links.new(env.outputs['Color'], w.node_tree.nodes['Background'].inputs['Color']); w.node_tree.nodes['Background'].inputs['Strength'].default_value = 0.05
    for f in range(1, NF + 1):
        t = f / FPS; fl = 1 + 0.16 * math.sin(2 * math.pi * 4.7 * t) + 0.08 * math.sin(2 * math.pi * 2.9 * t + 1)
        fuego.data.energy = 40 * fl; fuego.data.keyframe_insert('energy', frame=f)
        brasa_l.data.energy = 6 * (2 - fl); brasa_l.data.keyframe_insert('energy', frame=f)
    # rotura: intacta hasta el 50 %; chasquido (3 mm) y, del 58 % al 75 %, se abre 1-3 cm y se asienta
    f_raja, f_abre, f_fin = int(NF * 0.50), int(NF * 0.58), int(NF * 0.75)
    cm = Vector((0, 0.18, ALTO * 0.45))
    for k, o in enumerate(piezas):
        c = centros[k]; dirv = Vector((c.x - cm.x, 0, c.z - cm.z)); dirv = dirv.normalized() if dirv.length > 1e-4 else Vector((0, 0, 1))
        base = c.copy(); o.location = base; o.rotation_euler = (0, 0, 0)
        for f in (1, f_raja): o.keyframe_insert('location', frame=f); o.keyframe_insert('rotation_euler', frame=f)
        o.location = base + dirv * 0.003; o.keyframe_insert('location', frame=f_raja + 2)
        o.keyframe_insert('location', frame=f_abre); o.keyframe_insert('rotation_euler', frame=f_abre)
        hueco = R.uniform(0.010, 0.028); cae = 0.004 + 0.012 * (c.z / ALTO)
        o.location = base + dirv * hueco + Vector((0, R.uniform(0.0, 0.002), -cae))   # nunca hacia la cámara: sin «láminas»
        o.rotation_euler = (R.uniform(-0.008, 0.008), R.uniform(-0.03, 0.03), R.uniform(-0.006, 0.006))
        o.keyframe_insert('location', frame=f_fin); o.keyframe_insert('rotation_euler', frame=f_fin)
    foco_pt, f_stop = (0.0, 0.0, 0.62), 4.0
    def camino(u): return (-0.55 + 0.25 * u, -2.05 + 0.35 * u, 0.70 - 0.03 * u)   # plano cerrado a la altura de la piedra, se acerca despacio

else:
    # piezas: el contorno partido en 8 fragmentos (cortes rectos), juntos al principio
    cortes = [[(-0.355, 0.0), (0.02, 0.0), (-0.03, 0.42), (-0.355, 0.38)], [(0.02, 0.0), (0.355, 0.0), (0.355, 0.33), (-0.03, 0.42)],
              [(-0.355, 0.38), (-0.03, 0.42), (0.06, 0.80), (-0.355, 0.74)], [(-0.03, 0.42), (0.355, 0.33), (0.355, 0.78), (0.06, 0.80)]]
    top = contorno(); arco = [p for p in top if p[1] >= 0.95]
    cortes += [[(-0.355, 0.74), (0.06, 0.80), (0.0, 1.05)] + [p for p in arco if p[0] < 0][::-1][:0] + [(-0.355, 0.95)],
               [(0.06, 0.80), (0.355, 0.78), (0.355, 0.95), (0.0, 1.05)]]
    izq = [(-0.355, 0.95), (0.0, 1.05)] + [p for p in sorted(arco, key=lambda q: -q[0]) if p[0] <= 0.0 and p[1] > 0.95]
    der = [(0.0, 1.05), (0.355, 0.95)] + [p for p in sorted(arco, key=lambda q: -q[0]) if p[0] >= 0.0 and p[1] > 0.95]
    cortes += [izq, der]
    piezas = [losa(pc, 0.36, f'pieza{i}', basalto()) for i, pc in enumerate(cortes)]
    bpy.ops.mesh.primitive_plane_add(size=40); suelo = bpy.context.object
    bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.uv.unwrap(); bpy.ops.object.mode_set(mode='OBJECT')
    suelo.data.materials.append(pbr_uv('suelo', 'burned_ground_01', rep=(16, 16), bump=1.0, tinte=(0.8, 0.7, 0.6)))
    # brasas: esferitas emisivas alrededor de la base, con brillo que respira
    me_ = bpy.data.materials.new('brasa'); me_.use_nodes = True; nb = me_.node_tree.nodes; nb.remove(nb['Principled BSDF'])
    eb = nb.new('ShaderNodeEmission'); eb.inputs['Color'].default_value = (1.0, 0.25, 0.04, 1); eb.inputs['Strength'].default_value = 3.5
    me_.node_tree.links.new(eb.outputs[0], nb['Material Output'].inputs['Surface'])
    for i in range(260):
        a = R.uniform(0, 2 * math.pi); rad = R.uniform(0.28, 0.9)
        bpy.ops.mesh.primitive_ico_sphere_add(radius=R.uniform(0.002, 0.008), subdivisions=1, location=(rad * math.cos(a), rad * math.sin(a) * 0.8, 0.01))
        bpy.context.object.data.materials.append(me_)
    luces = []
    for i, (x, y) in enumerate(((-0.45, -0.35), (0.45, -0.3), (0.0, 0.5))):
        bpy.ops.object.light_add(type='POINT', location=(x, y, 0.15)); l = bpy.context.object; l.data.energy = 30; l.data.color = (1.0, 0.45, 0.15); l.data.shadow_soft_size = 0.15; luces.append(l)
    w = bpy.data.worlds.new('mundo'); sc.world = w; w.use_nodes = True
    env = w.node_tree.nodes.new('ShaderNodeTexEnvironment'); env.image = bpy.data.images.load(C.PH + 'kiara_9_dusk_2k.hdr')
    w.node_tree.links.new(env.outputs['Color'], w.node_tree.nodes['Background'].inputs['Color']); w.node_tree.nodes['Background'].inputs['Strength'].default_value = 0.08
    # grietas encendidas: emisión naranja en las juntas → planos finos entre piezas que se encienden y luego la piedra se separa
    f_raja, f_parte = int(NF * 0.30), int(NF * 0.55)
    for f in range(1, NF + 1):
        t = f / FPS
        fl = 1 + 0.18 * math.sin(2 * math.pi * 5.3 * t) + 0.1 * math.sin(2 * math.pi * 3.1 * t + 1)
        for i, l in enumerate(luces): l.data.energy = 30 * fl * (1 + 0.1 * i); l.data.keyframe_insert('energy', frame=f)
        eb.inputs['Strength'].default_value = 3.5 * fl; eb.inputs['Strength'].keyframe_insert('default_value', frame=f)
    for i, o in enumerate(piezas):
        cx = sum(p[0] for p in cortes[i]) / len(cortes[i]); cz = sum(p[1] for p in cortes[i]) / len(cortes[i])
        o.keyframe_insert('location', frame=1); o.keyframe_insert('rotation_euler', frame=1)
        o.keyframe_insert('location', frame=f_parte)
        o.keyframe_insert('rotation_euler', frame=f_parte)
        o.location = (cx * 0.14, R.uniform(-0.03, 0.03), -cz * 0.12 + (0.0 if cz < 0.5 else -0.03))
        o.rotation_euler = (R.uniform(-0.07, 0.07), R.uniform(0.04, 0.12) * (1 if cx > 0 else -1), R.uniform(-0.06, 0.06))
        o.keyframe_insert('location', frame=min(NF, f_parte + int(1.1 * FPS))); o.keyframe_insert('rotation_euler', frame=min(NF, f_parte + int(1.1 * FPS)))
    # vapor: volumen ligero en la base (agua fría sobre la piedra caliente), solo con VOLUMEN=1
    if os.environ.get('VOLUMEN'):
        bpy.ops.mesh.primitive_cube_add(size=1, location=(0, 0, 0.6)); v = bpy.context.object; v.scale = (1.6, 1.2, 1.2)
        mv = bpy.data.materials.new('vapor'); mv.use_nodes = True; nv = mv.node_tree.nodes; nv.remove(nv['Principled BSDF'])
        pv = nv.new('ShaderNodeVolumePrincipled'); pv.inputs['Density'].default_value = 0.25; mv.node_tree.links.new(pv.outputs[0], nv['Material Output'].inputs['Volume']); v.data.materials.append(mv)
    foco_pt, f_stop = (0.0, 0.0, 0.55), 2.8
    def camino(u): return (-1.3 + 0.45 * u, -2.7 + 0.5 * u, 0.75 + 0.1 * u)

bpy.ops.object.empty_add(location=foco_pt); foco = bpy.context.object
bpy.ops.object.camera_add(); cam = bpy.context.object; sc.camera = cam
cam.data.lens = 50 if MODO in ('calco', 'rota2') else 40; cam.data.dof.use_dof = True; cam.data.dof.focus_object = foco; cam.data.dof.aperture_fstop = f_stop
ct = cam.constraints.new('TRACK_TO'); ct.target = foco; ct.track_axis = 'TRACK_NEGATIVE_Z'; ct.up_axis = 'UP_Y'
def ease(x): return x * x * (3 - 2 * x)
for f in range(1, NF + 1):
    cam.location = camino(ease((f - 1) / max(1, NF - 1))); cam.keyframe_insert('location', frame=f)

C.cine(sc, exposicion={'calco': 1.0, 'rota2': -0.2}.get(MODO, 0.0), niebla_fuerza=0.0, glare=0.5, umbral=1.2, dispersion=0.004, cam_foco=[(cam, foco, cam.data.dof.aperture_fstop)], bounces=(4, 2, 2, 2))   # acabado cine3d (bloom y lente)
sc.render.image_settings.file_format = 'PNG'
sc.render.use_persistent_data = True; sc.render.use_overwrite = False; sc.render.use_placeholder = True   # no recalcula la escena en cada fotograma
sc.frame_start, sc.frame_end = INI, FIN
sc.render.filepath = os.path.join(OUT, 'f_####')
bpy.ops.render.render(animation=True)
