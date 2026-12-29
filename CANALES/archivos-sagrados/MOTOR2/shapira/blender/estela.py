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
DUR = {'calco': 5.6, 'rota': 8.3}[MODO]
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
for fila in range(34):
    y = 260 + fila * 60; x = 120
    while x < TW - 140:
        k = rr.choice((0, 1, 2, 3)); s = rr.randint(18, 30)
        if k == 0: d.line((x, y - s, x, y + s), fill=255, width=5)
        elif k == 1: d.line((x - s // 2, y - s, x + s // 2, y + s), fill=255, width=5)
        elif k == 2: d.arc((x - s // 2, y - s // 2, x + s // 2, y + s // 2), rr.randint(0, 180), rr.randint(200, 360), fill=255, width=5)
        else: d.line((x - s // 2, y, x + s // 2, y), fill=255, width=5); d.line((x, y - s, x, y), fill=255, width=5)
        x += s + rr.randint(14, 30)
        if rr.random() < 0.06: d.ellipse((x - 5, y - 5, x + 5, y + 5), fill=255); x += 26   # separador de palabras
im = im.filter(PF.GaussianBlur(2)); RUTA_INS = os.path.join(OUT, '_inscripcion_abstracta.png'); im.save(RUTA_INS)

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

piedra = pbr_uv('basalto', 'dark_rock_02', rep=(2.2, 2.2), bump=0.5, tinte=(0.5, 0.48, 0.46), extra_bump=RUTA_INS)

if MODO == 'calco':
    est = losa(contorno(), 0.36, 'estela', piedra)
    # suelo de desierto
    bpy.ops.mesh.primitive_plane_add(size=40); suelo = bpy.context.object
    bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.uv.unwrap(); bpy.ops.object.mode_set(mode='OBJECT')
    suelo.data.materials.append(pbr_uv('suelo', 'dry_ground_rocks', rep=(14, 14), bump=1.0, tinte=(1.0, 0.85, 0.7)))
    # papel húmedo apretado contra la mitad de abajo: hoja algo translúcida con el mismo relieve de la inscripción
    bpy.ops.mesh.primitive_plane_add(size=1, location=(0.0, -0.183, 0.52)); pap = bpy.context.object
    pap.rotation_euler[0] = math.radians(90); pap.scale = (0.44, 0.40, 1)
    sub = pap.modifiers.new('sub', 'SUBSURF'); sub.levels = sub.render_levels = 3; sub.subdivision_type = 'SIMPLE'
    txp = bpy.data.textures.new('arrugas', 'CLOUDS'); txp.noise_scale = 0.08
    dpp = pap.modifiers.new('arrugas', 'DISPLACE'); dpp.texture = txp; dpp.strength = 0.012; dpp.direction = 'Z'
    mpp = bpy.data.materials.new('papel'); mpp.use_nodes = True; ntp = mpp.node_tree; bp = ntp.nodes['Principled BSDF']
    bp.inputs['Base Color'].default_value = (0.55, 0.50, 0.42, 1); bp.inputs['Roughness'].default_value = 0.5
    try: bp.inputs['Subsurface Weight'].default_value = 0.25; bp.inputs['Transmission Weight'].default_value = 0.08
    except Exception: pass
    tcp = ntp.nodes.new('ShaderNodeTexCoord'); tcp.object = est   # mismas coordenadas que la piedra: el calco coincide con las letras
    sxp = ntp.nodes.new('ShaderNodeSeparateXYZ'); ntp.links.new(tcp.outputs['Object'], sxp.inputs[0])
    mup = ntp.nodes.new('ShaderNodeMath'); mup.operation = 'MULTIPLY_ADD'; mup.inputs[1].default_value = 1 / 0.71; mup.inputs[2].default_value = 0.5
    mvp = ntp.nodes.new('ShaderNodeMath'); mvp.operation = 'MULTIPLY'; mvp.inputs[1].default_value = 1 / 1.26
    ntp.links.new(sxp.outputs['X'], mup.inputs[0]); ntp.links.new(sxp.outputs['Z'], mvp.inputs[0])
    mpn = ntp.nodes.new('ShaderNodeCombineXYZ'); ntp.links.new(mup.outputs[0], mpn.inputs['X']); ntp.links.new(mvp.outputs[0], mpn.inputs['Y'])
    tip = ntp.nodes.new('ShaderNodeTexImage'); tip.image = bpy.data.images.load(RUTA_INS); tip.image.colorspace_settings.name = 'Non-Color'
    ntp.links.new(mpn.outputs[0], tip.inputs['Vector'])
    bup = ntp.nodes.new('ShaderNodeBump'); bup.inputs['Strength'].default_value = 1.2; bup.invert = True
    dkp = ntp.nodes.new('ShaderNodeMixRGB'); dkp.inputs['Color1'].default_value = (0.24, 0.22, 0.19, 1); dkp.inputs['Color2'].default_value = (0.10, 0.095, 0.085, 1)
    ntp.links.new(tip.outputs['Color'], dkp.inputs['Fac']); ntp.links.new(dkp.outputs['Color'], bp.inputs['Base Color'])
    ntp.links.new(tip.outputs['Color'], bup.inputs['Height']); ntp.links.new(bup.outputs['Normal'], bp.inputs['Normal'])
    pap.data.materials.append(mpp); pap['vis'] = 1.0
    # el papel se va pegando: entra desde un poco separado (0 → apretado)
    for f in (1, int(NF * 0.45)):
        pap.location.y = -0.23 if f == 1 else -0.183; pap.keyframe_insert('location', frame=f)
    # luz: sol bajo de atardecer + HDRI
    w = bpy.data.worlds.new('mundo'); sc.world = w; w.use_nodes = True
    env = w.node_tree.nodes.new('ShaderNodeTexEnvironment'); env.image = bpy.data.images.load(C.PH + 'industrial_sunset_02_puresky_2k.hdr')
    w.node_tree.links.new(env.outputs['Color'], w.node_tree.nodes['Background'].inputs['Color']); w.node_tree.nodes['Background'].inputs['Strength'].default_value = 0.6
    bpy.ops.object.light_add(type='SUN'); sol = bpy.context.object; sol.data.energy = 3.5; sol.data.color = (1.0, 0.62, 0.32)
    sol.rotation_euler = (math.radians(80), 0, math.radians(-35)); sol.data.angle = math.radians(1.5)
    foco_pt, f_stop = (0.0, 0.0, 0.62), 3.2
    def camino(u): return (1.05 - 0.55 * u, -2.3 + 0.55 * u, 0.85 + 0.05 * u)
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
    piezas = [losa(pc, 0.36, f'pieza{i}', piedra) for i, pc in enumerate(cortes)]
    bpy.ops.mesh.primitive_plane_add(size=40); suelo = bpy.context.object
    bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.uv.unwrap(); bpy.ops.object.mode_set(mode='OBJECT')
    suelo.data.materials.append(pbr_uv('suelo', 'burned_ground_01', rep=(16, 16), bump=1.0, tinte=(0.8, 0.7, 0.6)))
    # brasas: esferitas emisivas alrededor de la base, con brillo que respira
    me_ = bpy.data.materials.new('brasa'); me_.use_nodes = True; nb = me_.node_tree.nodes; nb.remove(nb['Principled BSDF'])
    eb = nb.new('ShaderNodeEmission'); eb.inputs['Color'].default_value = (1.0, 0.32, 0.06, 1); eb.inputs['Strength'].default_value = 18
    me_.node_tree.links.new(eb.outputs[0], nb['Material Output'].inputs['Surface'])
    for i in range(70):
        a = R.uniform(0, 2 * math.pi); rad = R.uniform(0.3, 0.75)
        bpy.ops.mesh.primitive_ico_sphere_add(radius=R.uniform(0.012, 0.035), subdivisions=1, location=(rad * math.cos(a), rad * math.sin(a) * 0.8, 0.01))
        bpy.context.object.data.materials.append(me_)
    luces = []
    for i, (x, y) in enumerate(((-0.45, -0.35), (0.45, -0.3), (0.0, 0.5))):
        bpy.ops.object.light_add(type='POINT', location=(x, y, 0.15)); l = bpy.context.object; l.data.energy = 120; l.data.color = (1.0, 0.45, 0.15); l.data.shadow_soft_size = 0.15; luces.append(l)
    w = bpy.data.worlds.new('mundo'); sc.world = w; w.use_nodes = True
    env = w.node_tree.nodes.new('ShaderNodeTexEnvironment'); env.image = bpy.data.images.load(C.PH + 'kiara_9_dusk_2k.hdr')
    w.node_tree.links.new(env.outputs['Color'], w.node_tree.nodes['Background'].inputs['Color']); w.node_tree.nodes['Background'].inputs['Strength'].default_value = 0.08
    # grietas encendidas: emisión naranja en las juntas → planos finos entre piezas que se encienden y luego la piedra se separa
    f_raja, f_parte = int(NF * 0.30), int(NF * 0.55)
    for f in range(1, NF + 1):
        t = f / FPS
        fl = 1 + 0.18 * math.sin(2 * math.pi * 5.3 * t) + 0.1 * math.sin(2 * math.pi * 3.1 * t + 1)
        for i, l in enumerate(luces): l.data.energy = 120 * fl * (1 + 0.1 * i); l.data.keyframe_insert('energy', frame=f)
        eb.inputs['Strength'].default_value = 18 * fl; eb.inputs['Strength'].keyframe_insert('default_value', frame=f)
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
cam.data.lens = 40; cam.data.dof.use_dof = True; cam.data.dof.focus_object = foco; cam.data.dof.aperture_fstop = f_stop
ct = cam.constraints.new('TRACK_TO'); ct.target = foco; ct.track_axis = 'TRACK_NEGATIVE_Z'; ct.up_axis = 'UP_Y'
def ease(x): return x * x * (3 - 2 * x)
for f in range(1, NF + 1):
    cam.location = camino(ease((f - 1) / max(1, NF - 1))); cam.keyframe_insert('location', frame=f)

C.cine(sc, niebla_fuerza=0.0, glare=0.5, umbral=1.2, dispersion=0.004, cam_foco=[(cam, foco, cam.data.dof.aperture_fstop)], bounces=(4, 2, 2, 2))   # acabado cine3d (bloom y lente)
sc.render.image_settings.file_format = 'PNG'
sc.render.use_persistent_data = True; sc.render.use_overwrite = False; sc.render.use_placeholder = True   # no recalcula la escena en cada fotograma
sc.frame_start, sc.frame_end = INI, FIN
sc.render.filepath = os.path.join(OUT, 'f_####')
bpy.ops.render.render(animation=True)
