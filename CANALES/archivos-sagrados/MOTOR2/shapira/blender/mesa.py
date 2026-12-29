"""Shapira · planos 3D «calidad cine» (D-ESTUDIO-087) · la mesa de las tiras, a la luz de una vela.
RECREACIÓN 3D: las tiras son cuero genérico (textura CC0 de Poly Haven), sin escritura ni copia del original.
Uso: blender -b --python mesa.py -- <modo> <carpeta_salida> [ini fin]
modos: tiras15 (A2, pasada rasante) · desaparecen (A1) · regla (A3, una tira y regla de latón, 9 × 18 cm) · vacia (A4, la huella de polvo)
Texturas en ~/polyhaven (CINE3D_PH): wood_table_worn, brown_leather; HDRI castle_zavelstein_cellar."""
import bpy, sys, math, random, os
from mathutils import Vector
sys.path.insert(0, '/home/user/Estudio-youtube/ESTUDIO/herramientas/cine3d')
import cine3d as C

arg = sys.argv[sys.argv.index('--') + 1:]
MODO, OUT = arg[0], arg[1]
FPS = 24
DUR = {'tiras15': 5.6, 'desaparecen': 3.6, 'regla': 3.9, 'vacia': 6.6}[MODO]
NF = int(DUR * FPS)
INI, FIN = (int(arg[2]), int(arg[3])) if len(arg) > 3 else (1, NF)
R = random.Random(7)

bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene
sc.render.engine = 'CYCLES'; sc.cycles.device = 'CPU'
sc.cycles.samples = int(os.environ.get('MUESTRAS', 96)); sc.cycles.use_denoising = True   # bpy 5.3.1 de PyPI: con OpenImageDenoise
try: sc.cycles.denoiser = 'OPENIMAGEDENOISE'
except Exception: pass
sc.render.resolution_x, sc.render.resolution_y = 1280, 720
sc.render.fps = FPS; sc.frame_start, sc.frame_end = 1, NF
sc.render.use_motion_blur = True; sc.render.motion_blur_shutter = 0.5
try: sc.view_settings.view_transform = 'AgX'; sc.view_settings.look = 'AgX - Medium High Contrast'
except Exception: sc.view_settings.view_transform = 'Filmic'
sc.cycles.max_bounces = 4; sc.cycles.diffuse_bounces = 2; sc.cycles.glossy_bounces = 2

# --- mundo: sótano casi a oscuras (HDRI muy tenue) + volumen ligero para el aire con polvo
w = bpy.data.worlds.new('mundo'); sc.world = w; w.use_nodes = True
N = w.node_tree.nodes; L = w.node_tree.links
env = N.new('ShaderNodeTexEnvironment'); env.image = bpy.data.images.load(C.PH + 'castle_zavelstein_cellar_2k.hdr')
bg = N['Background']; bg.inputs['Strength'].default_value = 0.05
L.new(env.outputs['Color'], bg.inputs['Color'])

def mat_cuero(nombre, tono=(0.30, 0.20, 0.12), rough=1.35):
    m = pbr_uv(nombre, 'brown_leather', rep=(0.35, 0.7), bump=1.6, tinte=tuple(c * 1.3 for c in tono))
    b = m.node_tree.nodes['Principled BSDF']
    try: b.inputs['Coat Weight'].default_value = 0.0 if MODO == 'regla' else 0.22; b.inputs['Coat Roughness'].default_value = 0.3   # capa negra y pegajosa (betún)
    except Exception: pass
    # desvanecer: propiedad del objeto «vis» (1 → visible, 0 → transparente)
    nt = m.node_tree; Nn = nt.nodes; Ln = nt.links
    # manchas de betún y desgaste: ruido grande que oscurece a parches; bordes irregulares (recorte por ruido cerca del borde)
    tcn = Nn.new('ShaderNodeTexCoord'); nz = Nn.new('ShaderNodeTexNoise'); nz.inputs['Scale'].default_value = 3.5; nz.inputs['Detail'].default_value = 8
    Ln.new(tcn.outputs['Generated'], nz.inputs['Vector'])
    rp = Nn.new('ShaderNodeValToRGB'); rp.color_ramp.elements[0].position = 0.42; rp.color_ramp.elements[1].position = 0.62
    rp.color_ramp.elements[0].color = (0.35, 0.35, 0.35, 1); rp.color_ramp.elements[1].color = (1, 1, 1, 1); Ln.new(nz.outputs['Fac'], rp.inputs['Fac'])
    oscu = Nn.new('ShaderNodeMixRGB'); oscu.blend_type = 'MULTIPLY'; oscu.inputs['Fac'].default_value = 1.0
    src = b.inputs['Base Color'].links[0].from_socket; Ln.new(src, oscu.inputs['Color1']); Ln.new(rp.outputs['Color'], oscu.inputs['Color2']); Ln.new(oscu.outputs['Color'], b.inputs['Base Color'])
    sxy = Nn.new('ShaderNodeSeparateXYZ'); Ln.new(tcn.outputs['Generated'], sxy.inputs[0])
    def borde(c):
        a_ = Nn.new('ShaderNodeMath'); a_.operation = 'SUBTRACT'; a_.inputs[0].default_value = 0.5; Ln.new(c, a_.inputs[1])
        b_ = Nn.new('ShaderNodeMath'); b_.operation = 'ABSOLUTE'; Ln.new(a_.outputs[0], b_.inputs[0]); return b_.outputs[0]
    mxb = Nn.new('ShaderNodeMath'); mxb.operation = 'MAXIMUM'; Ln.new(borde(sxy.outputs['X']), mxb.inputs[0]); Ln.new(borde(sxy.outputs['Y']), mxb.inputs[1])
    nz2 = Nn.new('ShaderNodeTexNoise'); nz2.inputs['Scale'].default_value = 14; Ln.new(tcn.outputs['Generated'], nz2.inputs['Vector'])
    ad = Nn.new('ShaderNodeMath'); ad.operation = 'MULTIPLY_ADD'; ad.inputs[1].default_value = 0.09; Ln.new(nz2.outputs['Fac'], ad.inputs[0]); Ln.new(mxb.outputs[0], ad.inputs[2])
    corte = Nn.new('ShaderNodeMath'); corte.operation = 'LESS_THAN'; corte.inputs[1].default_value = 0.505; Ln.new(ad.outputs[0], corte.inputs[0])
    at = Nn.new('ShaderNodeAttribute'); at.attribute_type = 'OBJECT'; at.attribute_name = 'vis'
    tr = Nn.new('ShaderNodeBsdfTransparent'); mx = Nn.new('ShaderNodeMixShader')
    outn = Nn['Material Output']; vism = Nn.new('ShaderNodeMath'); vism.operation = 'MULTIPLY'; Ln.new(at.outputs['Fac'], vism.inputs[0]); Ln.new(corte.outputs[0], vism.inputs[1]); Ln.new(vism.outputs[0], mx.inputs[0]); Ln.new(tr.outputs[0], mx.inputs[1]); Ln.new(b.outputs[0], mx.inputs[2]); Ln.new(mx.outputs[0], outn.inputs['Surface'])
    m.blend_method = 'HASHED' if hasattr(m, 'blend_method') else None
    return m

# --- mesa
bpy.ops.mesh.primitive_plane_add(size=1); mesa = bpy.context.object; mesa.scale = (1.4, 0.9, 1)
def pbr_uv(nombre, base, rep=(1, 1), bump=0.5, tinte=(1, 1, 1)):
    """PBR de Poly Haven con coordenadas UV (la proyección en caja de cine3d salía negra en planos con Blender 4.0)"""
    m = bpy.data.materials.new(nombre); m.use_nodes = True; nt = m.node_tree; Nn = nt.nodes; Ln = nt.links; b = Nn['Principled BSDF']
    tc = Nn.new('ShaderNodeTexCoord'); mp = Nn.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value = (rep[0], rep[1], 1)
    Ln.new(tc.outputs['UV'], mp.inputs['Vector'])
    def tex(suf, col=True):
        t = Nn.new('ShaderNodeTexImage'); t.image = bpy.data.images.load(f'{C.PH}{base}_{suf}_2k.jpg', check_existing=True)
        if not col: t.image.colorspace_settings.name = 'Non-Color'
        Ln.new(mp.outputs['Vector'], t.inputs['Vector']); return t
    d = tex('diff'); r = tex('rough', False); n = tex('nor_gl', False)
    hs = Nn.new('ShaderNodeHueSaturation'); hs.inputs['Value'].default_value = 1.0
    mul = Nn.new('ShaderNodeMixRGB'); mul.blend_type = 'MULTIPLY'; mul.inputs['Fac'].default_value = 1.0; mul.inputs['Color2'].default_value = (*tinte, 1)
    Ln.new(d.outputs['Color'], mul.inputs['Color1']); Ln.new(mul.outputs['Color'], b.inputs['Base Color'])
    Ln.new(r.outputs['Color'], b.inputs['Roughness'])
    nm = Nn.new('ShaderNodeNormalMap'); nm.inputs['Strength'].default_value = bump; Ln.new(n.outputs['Color'], nm.inputs['Color']); Ln.new(nm.outputs['Normal'], b.inputs['Normal'])
    return m
mesa.data.materials.append(pbr_uv('mesa', 'wood_table_worn', rep=(1.4, 0.9), bump=0.6, tinte=(0.7, 0.62, 0.55)))
bpy.ops.mesh.primitive_cube_add(size=1, location=(0, 0, -0.0315)); canto = bpy.context.object; canto.scale = (1.4, 0.9, 0.06); canto.data.materials.append(mesa.data.materials[0])

# --- tiras: 9 × 18 cm (escala real), ondulación suave
def tira(x, y, rz, nombre, mat):
    bpy.ops.mesh.primitive_plane_add(size=1, location=(x, y, 0.002)); o = bpy.context.object; o.name = nombre
    o.scale = (0.09, 0.18, 1); o.rotation_euler[2] = rz
    bpy.ops.object.transform_apply(scale=True)
    sub = o.modifiers.new('sub', 'SUBSURF'); sub.subdivision_type = 'SIMPLE'; sub.levels = sub.render_levels = 5
    tx = bpy.data.textures.new(nombre + '_ond', 'CLOUDS'); tx.noise_scale = 0.14
    dp = o.modifiers.new('ond', 'DISPLACE'); dp.texture = tx; dp.strength = 0.011; dp.mid_level = 0.3
    so = o.modifiers.new('grosor', 'SOLIDIFY'); so.thickness = 0.0025
    o.data.polygons.foreach_set('use_smooth', [True] * len(o.data.polygons))
    o.data.materials.append(mat); o['vis'] = 1.0
    return o

tiras = []
if MODO in ('tiras15', 'desaparecen'):
    pos = []
    while len(pos) < 15:   # al azar en la mesa, sin solaparse del todo
        x, y = R.uniform(-0.36, 0.36), R.uniform(-0.12, 0.36)
        if all((x - a) ** 2 + (y - b) ** 2 > 0.11 ** 2 for a, b in pos): pos.append((x, y))
    for i, (x, y) in enumerate(pos):
        m = mat_cuero(f'cuero{i}', tono=(0.10 + R.uniform(-0.02, 0.02), 0.07, 0.05))
        o = tira(x, y, math.radians(R.uniform(-40, 40)), f'tira{i}', m)
        if i % 4 == 1:   # bordes levantados por la humedad (curvatura suave, la tira sigue apoyada)
            bd = o.modifiers.new('curva', 'SIMPLE_DEFORM'); bd.deform_method = 'BEND'; bd.angle = math.radians(R.uniform(-35, -18)); bd.deform_axis = 'Y'
            o.location.z += 0.004
        tiras.append(o)
elif MODO == 'regla':
    t = tira(0.0, 0.0, math.radians(-4), 'tira', mat_cuero('cuero'))
    tiras.append(t)
    # regla de latón de 20 cm con marcas grabadas (textura propia)
    from PIL import Image as PI, ImageDraw as PD
    W_, H_ = 2000, 160; im = PI.new('L', (W_, H_), 0); d = PD.Draw(im)
    for mm in range(201):
        x = int(40 + mm * (W_ - 80) / 200); h = 90 if mm % 10 == 0 else (60 if mm % 5 == 0 else 34)
        d.line((x, 0, x, h), fill=255, width=4 if mm % 10 == 0 else 2)
    ruta = os.path.join(OUT, '_regla_marcas.png'); os.makedirs(OUT, exist_ok=True); im.save(ruta)
    bpy.ops.mesh.primitive_cube_add(size=1, location=(0.105, 0.0, 0.003)); rg = bpy.context.object; rg.name = 'regla'
    rg.scale = (0.025, 0.22, 0.004); rg.rotation_euler[2] = math.radians(-4); C.bisel(rg, 0.0015, 2)
    mr = bpy.data.materials.new('laton'); mr.use_nodes = True; nt = mr.node_tree; b = nt.nodes['Principled BSDF']
    b.inputs['Base Color'].default_value = (0.55, 0.38, 0.18, 1); b.inputs['Metallic'].default_value = 1.0; b.inputs['Roughness'].default_value = 0.45
    tc = nt.nodes.new('ShaderNodeTexCoord'); ti = nt.nodes.new('ShaderNodeTexImage'); ti.image = bpy.data.images.load(ruta); ti.image.colorspace_settings.name = 'Non-Color'
    mp = nt.nodes.new('ShaderNodeMapping'); mp.inputs['Rotation'].default_value[2] = math.radians(90)
    nt.links.new(tc.outputs['Generated'], mp.inputs['Vector']); nt.links.new(mp.outputs['Vector'], ti.inputs['Vector'])
    bu = nt.nodes.new('ShaderNodeBump'); bu.inputs['Strength'].default_value = 1.0; bu.invert = True
    nt.links.new(ti.outputs['Color'], bu.inputs['Height']); nt.links.new(bu.outputs['Normal'], b.inputs['Normal'])
    dk = nt.nodes.new('ShaderNodeMix'); dk.data_type = 'RGBA'; dk.inputs[7].default_value = (0.08, 0.05, 0.02, 1)
    nt.links.new(ti.outputs['Color'], dk.inputs[0]); dk.inputs[6].default_value = (0.55, 0.38, 0.18, 1); nt.links.new(dk.outputs[2], b.inputs['Base Color'])
    rg.data.materials.append(mr)
elif MODO == 'vacia':
    # huella de polvo: rectángulos algo más claros donde estuvieron las tiras (sin tiras)
    for fila in range(3):
        for col in range(5):
            x = -0.30 + col * 0.15 + R.uniform(-0.015, 0.015); y = -0.12 + fila * 0.23 + R.uniform(-0.02, 0.02)
            bpy.ops.mesh.primitive_plane_add(size=1, location=(x, y, 0.0006)); o = bpy.context.object
            o.scale = (0.092, 0.182, 1); o.rotation_euler[2] = math.radians(R.uniform(-6, 6))
            mp_ = bpy.data.materials.new(f'polvo{fila}{col}'); mp_.use_nodes = True; ntp = mp_.node_tree; bp = ntp.nodes['Principled BSDF']
            bp.inputs['Base Color'].default_value = (0.46, 0.40, 0.33, 1); bp.inputs['Roughness'].default_value = 0.95
            no = ntp.nodes.new('ShaderNodeTexNoise'); no.inputs['Scale'].default_value = 60; cr = ntp.nodes.new('ShaderNodeValToRGB')
            cr.color_ramp.elements[0].position = 0.48; cr.color_ramp.elements[1].position = 0.8
            ntp.links.new(no.outputs['Fac'], cr.inputs['Fac'])
            tr = ntp.nodes.new('ShaderNodeBsdfTransparent'); mx = ntp.nodes.new('ShaderNodeMixShader')
            ntp.links.new(cr.outputs['Color'], mx.inputs[0]); ntp.links.new(tr.outputs[0], mx.inputs[1]); ntp.links.new(bp.outputs[0], mx.inputs[2])
            ntp.links.new(mx.outputs[0], ntp.nodes['Material Output'].inputs['Surface']); o.data.materials.append(mp_)

# --- lupa de latón en primer término (A2)
if MODO == 'tiras15':
    lat = bpy.data.materials.new('laton_lupa'); lat.use_nodes = True; bl_ = lat.node_tree.nodes['Principled BSDF']
    bl_.inputs['Base Color'].default_value = (0.62, 0.44, 0.2, 1); bl_.inputs['Metallic'].default_value = 1; bl_.inputs['Roughness'].default_value = 0.3
    bpy.ops.mesh.primitive_torus_add(major_radius=0.045, minor_radius=0.005, location=(-0.32, -0.30, 0.006)); aro = bpy.context.object; aro.data.materials.append(lat)
    bpy.ops.mesh.primitive_cylinder_add(radius=0.043, depth=0.004, location=(-0.32, -0.30, 0.006)); lente = bpy.context.object; lente.data.materials.append(C.cristal('lente'))
    bpy.ops.mesh.primitive_cylinder_add(radius=0.007, depth=0.11, location=(-0.32 + 0.095, -0.30 - 0.03, 0.007)); mango = bpy.context.object
    mango.rotation_euler = (0, math.radians(90), math.radians(-18)); mango.data.materials.append(lat)
# --- vela con candelero de latón: llama emisiva + luz puntual que parpadea (3-7 Hz, poca amplitud)
VX, VY = (0.05, 0.62) if MODO == 'tiras15' else (-0.42, 0.30)
bpy.ops.mesh.primitive_cylinder_add(radius=0.045, depth=0.012, location=(VX, VY, 0.006)); pl = bpy.context.object
bpy.ops.mesh.primitive_cylinder_add(radius=0.018, depth=0.13, location=(VX, VY, 0.077)); cera = bpy.context.object
mc = bpy.data.materials.new('cera'); mc.use_nodes = True; bc = mc.node_tree.nodes['Principled BSDF']
bc.inputs['Base Color'].default_value = (0.92, 0.84, 0.66, 1); bc.inputs['Roughness'].default_value = 0.4
try: bc.inputs['Subsurface Weight'].default_value = 0.5; bc.inputs['Subsurface Radius'].default_value = (0.02, 0.012, 0.006)
except Exception: pass
cera.data.materials.append(mc)
ml = bpy.data.materials.new('laton_v'); ml.use_nodes = True; bl = ml.node_tree.nodes['Principled BSDF']
bl.inputs['Base Color'].default_value = (0.7, 0.5, 0.25, 1); bl.inputs['Metallic'].default_value = 1; bl.inputs['Roughness'].default_value = 0.3; pl.data.materials.append(ml)
bpy.ops.mesh.primitive_uv_sphere_add(radius=0.006, location=(VX, VY, 0.152)); llama = bpy.context.object; llama.scale = (1, 1, 2.6)
mf = bpy.data.materials.new('llama'); mf.use_nodes = True; nf = mf.node_tree.nodes; nf.remove(nf['Principled BSDF'])
em = nf.new('ShaderNodeEmission'); em.inputs['Color'].default_value = (1.0, 0.55, 0.18, 1); em.inputs['Strength'].default_value = 60
mf.node_tree.links.new(em.outputs[0], nf['Material Output'].inputs['Surface']); llama.data.materials.append(mf)
llama.visible_shadow = False
bpy.ops.object.light_add(type='POINT', location=(VX, VY, 0.16)); luz = bpy.context.object
luz.data.energy = 14.0; luz.data.color = (1.0, 0.62, 0.30); luz.data.shadow_soft_size = 0.012
# relleno muy tenue desde el lado opuesto (rebote cálido), para que las sombras no sean negro puro
bpy.ops.object.light_add(type='AREA', location=(0.6, -0.5, 0.6)); rel = bpy.context.object; rel.data.energy = 2.5; rel.data.size = 1.0
rel.data.color = (1.0, 0.75, 0.5); rel.rotation_euler = (math.radians(55), 0, math.radians(50))
# halo cálido de la vela sobre la mesa (luz de área grande y suave, del mismo lado que la vela)
bpy.ops.object.light_add(type='AREA', location=(VX - 0.1, VY + 0.1, 0.55)); halo = bpy.context.object; halo.data.energy = 14; halo.data.size = 0.5
halo.data.color = (1.0, 0.6, 0.28)
bpy.ops.object.empty_add(location=(0, 0, 0)); centro = bpy.context.object
for l_ in (halo, rel):
    ct = l_.constraints.new('TRACK_TO'); ct.target = centro; ct.track_axis = 'TRACK_NEGATIVE_Z'; ct.up_axis = 'UP_Y'
for f in range(1, NF + 1):
    t = f / FPS
    fl = 1 + 0.10 * math.sin(2 * math.pi * 4.1 * t) + 0.06 * math.sin(2 * math.pi * 6.3 * t + 1) + 0.04 * math.sin(2 * math.pi * 3.2 * t + 2)
    luz.data.energy = 14.0 * fl; luz.data.keyframe_insert('energy', frame=f)
    em.inputs['Strength'].default_value = 60 * fl; em.inputs['Strength'].keyframe_insert('default_value', frame=f)
    llama.location.x = VX + 0.0012 * math.sin(2 * math.pi * 1.7 * t); llama.keyframe_insert('location', frame=f)

# --- aire con polvo: volumen ligero solo alrededor de la mesa
if os.environ.get('VOLUMEN'):
  bpy.ops.mesh.primitive_cube_add(size=1, location=(0, 0, 0.35)); vol = bpy.context.object; vol.scale = (1.6, 1.2, 0.75)
  mv = bpy.data.materials.new('aire'); mv.use_nodes = True; nv = mv.node_tree.nodes; nv.remove(nv['Principled BSDF'])
  pv = nv.new('ShaderNodeVolumePrincipled'); pv.inputs['Density'].default_value = 0.35; pv.inputs['Anisotropy'].default_value = 0.45
  pv.inputs['Color'].default_value = (1.0, 0.9, 0.8, 1)
  mv.node_tree.links.new(pv.outputs[0], nv['Material Output'].inputs['Volume']); vol.data.materials.append(mv)
  vol.visible_shadow = False
  try: sc.cycles.volume_step_rate = 4.0; sc.cycles.volume_max_steps = 64
  except Exception: pass

# --- cámara: 50 mm, f/2.8, enfocada a las tiras; movimiento por modo
bpy.ops.object.empty_add(location=(0, 0.05, 0.0)); foco = bpy.context.object
bpy.ops.object.camera_add(); cam = bpy.context.object; sc.camera = cam
cam.data.lens = 50; cam.data.dof.use_dof = True; cam.data.dof.focus_object = foco; cam.data.dof.aperture_fstop = 2.8
tr_ = cam.constraints.new('TRACK_TO'); tr_.target = foco; tr_.track_axis = 'TRACK_NEGATIVE_Z'; tr_.up_axis = 'UP_Y'
def ease(x): return x * x * (3 - 2 * x)
for f in range(1, NF + 1):
    u = ease((f - 1) / max(1, NF - 1))
    if MODO == 'tiras15':      # pasada rasante de izquierda a derecha, el foco recorre las tiras
        cam.location = (-0.75 + 1.1 * u, -0.62, 0.20 + 0.03 * u); foco.location = (-0.30 + 0.55 * u, 0.02, 0.0)
    elif MODO == 'desaparecen':  # empuje lento sobre las 15
        cam.location = (0.0, -0.78 + 0.12 * u, 0.42 - 0.05 * u); foco.location = (0.0, 0.10, 0.0)
    elif MODO == 'regla':      # macro con luz rasante, se acerca a la escala
        cam.location = (0.26 - 0.06 * u, -0.22 + 0.05 * u, 0.10 - 0.02 * u); foco.location = (0.08, 0.0, 0.0); cam.data.dof.aperture_fstop = 3.5
    else:                      # vacía: se acerca a la huella
        cam.location = (0.05, -0.85 + 0.25 * u, 0.40 - 0.10 * u); foco.location = (0.0, 0.10, 0.0)
    cam.keyframe_insert('location', frame=f); foco.keyframe_insert('location', frame=f)

# --- desaparecer: cada tira se desvanece una tras otra (y la llama baja), como en el motor 2D
if MODO == 'desaparecen':
    orden = list(range(15)); R.shuffle(orden)
    for k, i in enumerate(orden):
        o = tiras[i]; t0 = 0.35 + k * (DUR - 1.3) / 15; f0 = int(t0 * FPS); f1 = f0 + int(0.45 * FPS)
        o['vis'] = 1.0; o.keyframe_insert('["vis"]', frame=max(1, f0)); o['vis'] = 0.0; o.keyframe_insert('["vis"]', frame=f1)

os.makedirs(OUT, exist_ok=True)
C.cine(sc, niebla_fuerza=0.0, glare=0.5, umbral=1.2, dispersion=0.004, cam_foco=[(cam, foco, cam.data.dof.aperture_fstop)], bounces=(4, 2, 2, 2))   # acabado cine3d (bloom y lente)
sc.render.image_settings.file_format = 'PNG'; sc.render.image_settings.color_depth = '8'
sc.render.filepath = os.path.join(OUT, 'f_')
sc.render.use_persistent_data = True; sc.render.use_overwrite = False; sc.render.use_placeholder = True   # no recalcula la escena en cada fotograma
sc.frame_start, sc.frame_end = INI, FIN
sc.render.filepath = os.path.join(OUT, 'f_####')
bpy.ops.render.render(animation=True)
