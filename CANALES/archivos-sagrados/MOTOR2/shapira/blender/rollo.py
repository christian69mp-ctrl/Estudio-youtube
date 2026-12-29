"""Shapira · planos 3D «calidad cine» (D-ESTUDIO-087) · un rollo genérico sobre la mesa, a la luz de la vela (RECREACIÓN 3D).
Las columnas son TRAZOS ABSTRACTOS (no escritura hebrea ni ningún texto real).
Uso: blender -b --python rollo.py -- <modo> <carpeta_salida> [ini fin]
modos: rollo (A8, el rollo abierto, la cámara recorre las columnas) · margen (A7, una tira de 9 × 18 cm translúcida sobre el margen
de abajo: no cabe → «2022 · DEMASIADO ESTRECHO», el rótulo lo pone el motor)."""
import bpy, sys, math, random, os
sys.path.insert(0, '/home/user/Estudio-youtube/ESTUDIO/herramientas/cine3d')
import cine3d as C

arg = sys.argv[sys.argv.index('--') + 1:]
MODO, OUT = arg[0], arg[1]
FPS = 24
DUR = {'rollo': 3.9, 'margen': 11.0}[MODO]
NF = int(DUR * FPS)
INI, FIN = (int(arg[2]), int(arg[3])) if len(arg) > 3 else (1, NF)
os.makedirs(OUT, exist_ok=True)

bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene
sc.render.engine = 'CYCLES'; sc.cycles.device = 'CPU'
sc.cycles.samples = int(os.environ.get('MUESTRAS', 24)); sc.cycles.use_denoising = True   # bpy 5.3.1 de PyPI: con OpenImageDenoise
try: sc.cycles.denoiser = 'OPENIMAGEDENOISE'
except Exception: pass
sc.render.resolution_x, sc.render.resolution_y = (640, 360) if os.environ.get('PREVIA') else (1280, 720)
sc.render.fps = FPS
sc.render.use_motion_blur = True; sc.render.motion_blur_shutter = 0.5
try: sc.view_settings.view_transform = 'AgX'; sc.view_settings.look = 'AgX - Medium High Contrast'
except Exception: pass
sc.cycles.max_bounces = 4; sc.cycles.diffuse_bounces = 2; sc.cycles.glossy_bounces = 2

def pbr_uv(nombre, base, rep=(1, 1), bump=0.5, tinte=(1, 1, 1)):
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
    nm = Nn.new('ShaderNodeNormalMap'); nm.inputs['Strength'].default_value = bump; Ln.new(n.outputs['Color'], nm.inputs['Color']); Ln.new(nm.outputs['Normal'], b.inputs['Normal'])
    return m, mul, b

# --- columnas de trazos abstractos (tinta) para el pergamino
from PIL import Image as PI, ImageDraw as PD, ImageFilter as PF
TW, TH = 2400, 2000; im = PI.new('L', (TW, TH), 0); d = PD.Draw(im); rr = random.Random(9)
MARG_INF = 0.07   # margen inferior: 7 % del alto de la hoja (~3,5 cm en 50 cm)
for col in range(4):
    x0 = 140 + col * 560; x1 = x0 + 440
    for fila in range(42):
        y = 120 + fila * 40
        if y > TH * (1 - MARG_INF) - 40: break
        x = x0
        while x < x1:
            s = rr.randint(8, 16); k = rr.choice((0, 1, 2))
            if k == 0: d.line((x, y - s, x + s, y - s), fill=255, width=4); d.line((x + s, y - s, x + s, y + s // 2), fill=255, width=4)
            elif k == 1: d.line((x, y - s, x, y + s // 2), fill=255, width=4)
            else: d.arc((x, y - s, x + s, y), 0, 270, fill=255, width=4)
            x += s + rr.randint(6, 14)
RUTA_COL = os.path.join(OUT, '_columnas_abstractas.png'); im.filter(PF.GaussianBlur(1.2)).save(RUTA_COL)

# --- mesa y luz de vela (igual que mesa.py)
w = bpy.data.worlds.new('mundo'); sc.world = w; w.use_nodes = True
env = w.node_tree.nodes.new('ShaderNodeTexEnvironment'); env.image = bpy.data.images.load(C.PH + 'castle_zavelstein_cellar_2k.hdr')
w.node_tree.links.new(env.outputs['Color'], w.node_tree.nodes['Background'].inputs['Color']); w.node_tree.nodes['Background'].inputs['Strength'].default_value = 0.05
bpy.ops.mesh.primitive_plane_add(size=1); mesa = bpy.context.object; mesa.scale = (1.6, 1.0, 1)
mesa.data.materials.append(pbr_uv('mesa', 'wood_table_worn', rep=(1.6, 1.0), bump=0.6, tinte=(0.7, 0.62, 0.55))[0])

# --- el rollo: hoja abierta (0,62 × 0,50 m) entre dos rollos con varas de madera
bpy.ops.mesh.primitive_plane_add(size=1, location=(0, 0, 0.003)); hoja = bpy.context.object; hoja.scale = (0.62, 0.50, 1)
sub = hoja.modifiers.new('sub', 'SUBSURF'); sub.subdivision_type = 'SIMPLE'; sub.levels = sub.render_levels = 3
tx = bpy.data.textures.new('ond', 'CLOUDS'); tx.noise_scale = 0.12; dp = hoja.modifiers.new('ond', 'DISPLACE'); dp.texture = tx; dp.strength = 0.004
mh, mulh, bh = pbr_uv('pergamino', 'leather_white', rep=(0.8, 0.65), bump=0.5, tinte=(0.82, 0.70, 0.52))
nt = mh.node_tree; tc = nt.nodes.new('ShaderNodeTexCoord'); ti = nt.nodes.new('ShaderNodeTexImage'); ti.image = bpy.data.images.load(RUTA_COL); ti.image.colorspace_settings.name = 'Non-Color'
nt.links.new(tc.outputs['UV'], ti.inputs['Vector'])
tinta = nt.nodes.new('ShaderNodeMixRGB'); tinta.inputs['Color2'].default_value = (0.05, 0.035, 0.02, 1)
nt.links.new(ti.outputs['Color'], tinta.inputs['Fac']); nt.links.new(mulh.outputs['Color'], tinta.inputs['Color1']); nt.links.new(tinta.outputs['Color'], bh.inputs['Base Color'])
hoja.data.materials.append(mh)
for sx in (-1, 1):
    bpy.ops.mesh.primitive_cylinder_add(radius=0.05, depth=0.52, location=(sx * 0.355, 0, 0.05)); r_ = bpy.context.object; r_.rotation_euler[0] = math.radians(90)
    r_.data.materials.append(mh)
    for sy in (-1, 1):
        bpy.ops.mesh.primitive_cylinder_add(radius=0.012, depth=0.12, location=(sx * 0.355, sy * 0.32, 0.05)); v = bpy.context.object; v.rotation_euler[0] = math.radians(90)
        v.data.materials.append(pbr_uv(f'vara{sx}{sy}', 'wood_table_worn', rep=(0.3, 0.3), bump=0.3, tinte=(0.45, 0.3, 0.18))[0])

if MODO == 'margen':
    # tira translúcida (9 × 18 cm) sobre el margen de abajo: se ve que no cabe; y una cinta métrica de latón junto al margen
    bpy.ops.mesh.primitive_plane_add(size=1, location=(0.05, -0.25 + 0.09, 0.006)); t = bpy.context.object; t.scale = (0.09, 0.18, 1)
    mt = bpy.data.materials.new('tira_trans'); mt.use_nodes = True; bt = mt.node_tree.nodes['Principled BSDF']
    bt.inputs['Base Color'].default_value = (0.25, 0.15, 0.08, 1); bt.inputs['Alpha'].default_value = 0.0; bt.inputs['Roughness'].default_value = 0.6
    t.data.materials.append(mt)
    for f, a in ((1, 0.0), (int(NF * 0.25), 0.0), (int(NF * 0.42), 0.55)):
        bt.inputs['Alpha'].default_value = a; bt.inputs['Alpha'].keyframe_insert('default_value', frame=f)
    bpy.ops.mesh.primitive_cube_add(size=1, location=(-0.16, -0.25 + 0.5 * 0.07 / 2, 0.006)); cm = bpy.context.object; cm.scale = (0.012, 0.5 * 0.07, 0.003)
    ml = bpy.data.materials.new('laton'); ml.use_nodes = True; bl = ml.node_tree.nodes['Principled BSDF']
    bl.inputs['Base Color'].default_value = (0.55, 0.38, 0.18, 1); bl.inputs['Metallic'].default_value = 1; bl.inputs['Roughness'].default_value = 0.4; cm.data.materials.append(ml)

VX, VY = -0.55, 0.38
bpy.ops.mesh.primitive_cylinder_add(radius=0.018, depth=0.13, location=(VX, VY, 0.065)); cera = bpy.context.object
mc = bpy.data.materials.new('cera'); mc.use_nodes = True; bc = mc.node_tree.nodes['Principled BSDF']; bc.inputs['Base Color'].default_value = (0.92, 0.84, 0.66, 1); cera.data.materials.append(mc)
bpy.ops.mesh.primitive_uv_sphere_add(radius=0.006, location=(VX, VY, 0.14)); llama = bpy.context.object; llama.scale = (1, 1, 2.6)
mf = bpy.data.materials.new('llama'); mf.use_nodes = True; nf = mf.node_tree.nodes; nf.remove(nf['Principled BSDF'])
em = nf.new('ShaderNodeEmission'); em.inputs['Color'].default_value = (1.0, 0.55, 0.18, 1); em.inputs['Strength'].default_value = 60
mf.node_tree.links.new(em.outputs[0], nf['Material Output'].inputs['Surface']); llama.data.materials.append(mf); llama.visible_shadow = False
bpy.ops.object.light_add(type='POINT', location=(VX, VY, 0.15)); luz = bpy.context.object; luz.data.energy = 14; luz.data.color = (1.0, 0.62, 0.30); luz.data.shadow_soft_size = 0.012
bpy.ops.object.empty_add(location=(0, 0, 0)); centro = bpy.context.object
for loc, en, sz in (((VX - 0.1, VY + 0.1, 0.55), 14, 0.5), ((0.7, -0.6, 0.6), 2.5, 1.0)):
    bpy.ops.object.light_add(type='AREA', location=loc); a_ = bpy.context.object; a_.data.energy = en; a_.data.size = sz; a_.data.color = (1.0, 0.62, 0.3)
    ct = a_.constraints.new('TRACK_TO'); ct.target = centro; ct.track_axis = 'TRACK_NEGATIVE_Z'; ct.up_axis = 'UP_Y'
for f in range(1, NF + 1):
    t = f / FPS; fl = 1 + 0.10 * math.sin(2 * math.pi * 4.1 * t) + 0.06 * math.sin(2 * math.pi * 6.3 * t + 1)
    luz.data.energy = 14 * fl; luz.data.keyframe_insert('energy', frame=f)

bpy.ops.object.empty_add(location=(0, 0, 0)); foco = bpy.context.object
bpy.ops.object.camera_add(); cam = bpy.context.object; sc.camera = cam
cam.data.lens = 45; cam.data.dof.use_dof = True; cam.data.dof.focus_object = foco; cam.data.dof.aperture_fstop = 3.2
ct = cam.constraints.new('TRACK_TO'); ct.target = foco; ct.track_axis = 'TRACK_NEGATIVE_Z'; ct.up_axis = 'UP_Y'
def ease(x): return x * x * (3 - 2 * x)
for f in range(1, NF + 1):
    u = ease((f - 1) / max(1, NF - 1))
    if MODO == 'rollo': cam.location = (-0.35 + 0.5 * u, -0.65, 0.45); foco.location = (-0.2 + 0.35 * u, 0.0, 0.0)
    else: cam.location = (0.25 - 0.1 * u, -0.75 + 0.15 * u, 0.42 - 0.12 * u); foco.location = (0.0, -0.18, 0.0)
    cam.keyframe_insert('location', frame=f); foco.keyframe_insert('location', frame=f)

C.cine(sc, niebla_fuerza=0.0, glare=0.5, umbral=1.2, dispersion=0.004, cam_foco=[(cam, foco, cam.data.dof.aperture_fstop)], bounces=(4, 2, 2, 2))   # acabado cine3d (bloom y lente)
sc.render.image_settings.file_format = 'PNG'
sc.render.use_persistent_data = True; sc.render.use_overwrite = False; sc.render.use_placeholder = True
sc.frame_start, sc.frame_end = INI, FIN
sc.render.filepath = os.path.join(OUT, 'f_####')
bpy.ops.render.render(animation=True)
