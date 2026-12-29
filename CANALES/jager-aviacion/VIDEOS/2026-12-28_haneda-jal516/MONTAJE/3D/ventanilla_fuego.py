"""Haneda · plano 3D n.º 1 (PLANOS_3D.md): ventanilla de A350 vista desde dentro, de noche, con llamas reales fuera.
RECREACIÓN (se rotula en el montaje). Sin librea ni logos. Blender 4.0 en consola, Cycles CPU.
Uso: blender -b --python ventanilla_fuego.py -- salida_dir [fotograma_ini fotograma_fin] [ancho alto muestras]
Las llamas son vídeo real de archivo (Pixabay v21531, licencia de Pixabay) proyectado fuera de la ventanilla.
"""
import bpy, math, os, sys

argv = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else []
OUT = argv[0] if argv else '/tmp/ventanilla'
F0 = int(argv[1]) if len(argv) > 1 else 1
F1 = int(argv[2]) if len(argv) > 2 else 120
RX = int(argv[3]) if len(argv) > 3 else 1280
RY = int(argv[4]) if len(argv) > 4 else 720
SPP = int(argv[5]) if len(argv) > 5 else 24
FUEGO = os.environ.get('FUEGO_SEQ', '/tmp/claude-0/s/681878284490/scratchpad/haneda/b3d/seq_fuego2/f_0001.jpg')   # v21531 (10,4-15,9 s) a 30 fps, recortado a la zona densa de llamas
HUMO = os.environ.get('HUMO_SEQ', '/tmp/claude-0/s/681878284490/scratchpad/haneda/b3d/seq_humo/h_0001.jpg')        # ffmpeg -ss 1.5 -t 5.5 de v3068 a 30 fps

bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene
sc.render.engine = 'CYCLES'; sc.cycles.device = 'CPU'; sc.cycles.samples = SPP
sc.cycles.use_denoising = False   # la build de Ubuntu no trae OIDN: más muestras + nlmeans en ffmpeg
sc.render.resolution_x, sc.render.resolution_y = RX, RY; sc.render.fps = 30
sc.frame_start, sc.frame_end = F0, F1
sc.view_settings.view_transform = 'AgX'
try: sc.view_settings.look = 'AgX - Medium High Contrast'
except Exception: pass
sc.render.use_motion_blur = True; sc.render.motion_blur_shutter = 0.5
sc.cycles.max_bounces = 6; sc.cycles.caustics_reflective = False; sc.cycles.caustics_refractive = False


def mat(nombre, color=(0.8, 0.8, 0.8), rough=0.5, metal=0.0, emis=None, fuerza=0.0):
    m = bpy.data.materials.new(nombre); m.use_nodes = True
    b = m.node_tree.nodes['Principled BSDF']
    b.inputs['Base Color'].default_value = (*color, 1); b.inputs['Roughness'].default_value = rough; b.inputs['Metallic'].default_value = metal
    if emis:
        b.inputs['Emission Color'].default_value = (*emis, 1); b.inputs['Emission Strength'].default_value = fuerza
    return m


def plastico_cabina():
    """Plástico de panel de cabina: blanco roto con micro-textura (ruido) y bump."""
    m = bpy.data.materials.new('panel_cabina'); m.use_nodes = True
    N = m.node_tree.nodes; L = m.node_tree.links; b = N['Principled BSDF']
    b.inputs['Base Color'].default_value = (0.62, 0.6, 0.56, 1); b.inputs['Roughness'].default_value = 0.55
    nz = N.new('ShaderNodeTexNoise'); nz.inputs['Scale'].default_value = 900; nz.inputs['Detail'].default_value = 4
    bp = N.new('ShaderNodeBump'); bp.inputs['Strength'].default_value = 0.08
    L.new(nz.outputs['Fac'], bp.inputs['Height']); L.new(bp.outputs['Normal'], b.inputs['Normal'])
    nz2 = N.new('ShaderNodeTexNoise'); nz2.inputs['Scale'].default_value = 6
    rmp = N.new('ShaderNodeMapRange'); rmp.inputs['To Min'].default_value = 0.45; rmp.inputs['To Max'].default_value = 0.7
    L.new(nz2.outputs['Fac'], rmp.inputs['Value']); L.new(rmp.outputs['Result'], b.inputs['Roughness'])
    return m


def tela_asiento():
    m = bpy.data.materials.new('tela'); m.use_nodes = True
    N = m.node_tree.nodes; L = m.node_tree.links; b = N['Principled BSDF']
    b.inputs['Base Color'].default_value = (0.03, 0.035, 0.05, 1); b.inputs['Roughness'].default_value = 0.95
    try: b.inputs['Sheen Weight'].default_value = 0.6
    except Exception: pass
    vo = N.new('ShaderNodeTexVoronoi'); vo.inputs['Scale'].default_value = 400
    bp = N.new('ShaderNodeBump'); bp.inputs['Strength'].default_value = 0.25
    L.new(vo.outputs['Distance'], bp.inputs['Height']); L.new(bp.outputs['Normal'], b.inputs['Normal'])
    return m


def video_emisivo(nombre, ruta, fuerza, frames, offset=0, mezcla_negro=False):
    m = bpy.data.materials.new(nombre); m.use_nodes = True
    N = m.node_tree.nodes; L = m.node_tree.links
    for n in list(N): N.remove(n)
    out = N.new('ShaderNodeOutputMaterial'); em = N.new('ShaderNodeEmission'); tex = N.new('ShaderNodeTexImage')
    img = bpy.data.images.load(ruta); img.source = 'SEQUENCE'
    tex.image = img; tex.image_user.frame_duration = frames; tex.image_user.frame_offset = offset
    tex.image_user.use_auto_refresh = True; tex.image_user.use_cyclic = True
    em.inputs['Strength'].default_value = fuerza
    tinte = N.new('ShaderNodeMixRGB'); tinte.blend_type = 'MULTIPLY'; tinte.inputs['Fac'].default_value = 1.0
    tinte.inputs['Color2'].default_value = (1.35, 0.5, 0.12, 1) if nombre == 'llamas' else (1, 1, 1, 1)   # llamas más naranjas (AgX las desatura)
    L.new(tex.outputs['Color'], tinte.inputs['Color1']); L.new(tinte.outputs['Color'], em.inputs['Color']); L.new(em.outputs['Emission'], out.inputs['Surface'])
    return m


# ---------------- pared de cabina con dos ventanillas (rectángulo redondeado, ~0,33 x 0,48 m, como las del A350)
bpy.ops.mesh.primitive_cube_add(size=1, location=(0, 0.03, 1.05)); pared = bpy.context.object
pared.scale = (2.6, 0.06, 1.7); pared.name = 'pared'
PANEL = plastico_cabina(); CRIST = bpy.data.materials.new('cristal'); CRIST.use_nodes = True
cb = CRIST.node_tree.nodes['Principled BSDF']; cb.inputs['Transmission Weight'].default_value = 1.0
cb.inputs['Roughness'].default_value = 0.05; cb.inputs['IOR'].default_value = 1.49
VENTANAS = [0.0, 0.62]
for vx in VENTANAS:
    bpy.ops.mesh.primitive_cube_add(size=1, location=(vx, 0.03, 1.05)); h = bpy.context.object
    h.scale = (0.33, 0.4, 0.48); bpy.ops.object.transform_apply(scale=True); bm = h.modifiers.new('r', 'BEVEL'); bm.width = 0.13; bm.segments = 16; bm.affect = 'EDGES'
    bpy.context.view_layer.objects.active = h; bpy.ops.object.modifier_apply(modifier='r')
    bo = pared.modifiers.new('h', 'BOOLEAN'); bo.object = h; bo.operation = 'DIFFERENCE'
    bpy.context.view_layer.objects.active = pared; bpy.ops.object.modifier_apply(modifier='h')
    # embocadura: copia del cortador vaciada (sin tapas), hacia fuera
    e = h.copy(); e.data = h.data.copy(); bpy.context.collection.objects.link(e)
    e.hide_render = False; e.hide_viewport = False; e.location = (vx, 0.13, 1.05); e.scale = (1, 0.4, 1)
    import bmesh
    bmm = bmesh.new(); bmm.from_mesh(e.data)
    caras = [f for f in bmm.faces if abs(f.normal.y) > 0.95]; bmesh.ops.delete(bmm, geom=caras, context='FACES'); bmm.to_mesh(e.data); bmm.free()
    so = e.modifiers.new('g', 'SOLIDIFY'); so.thickness = 0.012
    e.data.materials.append(PANEL)
    for pg in e.data.polygons: pg.use_smooth = True
    h.hide_render = True; h.hide_viewport = True
    # persiana subida (franja fina arriba) y dos cristales
    bpy.ops.mesh.primitive_cube_add(size=1, location=(vx, 0.1, 1.05 + 0.215)); pe = bpy.context.object
    pe.scale = (0.25, 0.05, 0.012); pe.data.materials.append(mat('persiana', (0.5, 0.48, 0.45), 0.6))
    for yy in (0.17, 0.205):                      # cristales con el mismo contorno redondeado que el hueco
        g = h.copy(); g.data = h.data.copy(); bpy.context.collection.objects.link(g)
        g.hide_render = False; g.hide_viewport = False; g.location = (vx, yy, 1.05); g.scale = (0.94, 0.01, 0.95)
        g.data.materials.append(CRIST)
bpy.ops.mesh.primitive_cube_add(size=1, location=(0.31, -0.002, 1.05)); junta = bpy.context.object
junta.scale = (0.0025, 0.003, 1.7); junta.data.materials.append(mat('junta', (0.16, 0.15, 0.14), 0.8))
bv = pared.modifiers.new('bisel', 'BEVEL'); bv.width = 0.01; bv.segments = 3; bv.limit_method = 'ANGLE'
pared.data.materials.append(PANEL)
# luz del fuego que entra y baña la pared alrededor de la ventanilla (dentro de cabina, invisible a cámara)
for vx, en in ((0.0, 1.5), (0.62, 0.9)):
    bpy.ops.object.light_add(type='AREA', location=(vx, -0.3, 1.05)); la = bpy.context.object
    la.rotation_euler = (math.pi / 2, 0, 0); la.data.shape = 'RECTANGLE'; la.data.size = 0.3; la.data.size_y = 0.44
    la.data.color = (1.0, 0.42, 0.12); la.data.energy = en
    la.visible_camera = False; la.visible_glossy = False; la.visible_transmission = False
    d = la.data.driver_add('energy'); d.driver.expression = f'{en} * (1 + 0.35*sin(frame*0.9)*sin(frame*0.37+1))'

# ---------------- fuera: llamas reales (vídeo emisivo) y humo, con profundidad
bpy.ops.mesh.primitive_plane_add(size=1, location=(0.3, 1.0, 1.02), rotation=(math.pi / 2, 0, 0))
fu = bpy.context.object; fu.scale = (2.2, 1.24, 1)
fu.data.materials.append(video_emisivo('llamas', FUEGO, 2.2, 165, offset=0))
bpy.ops.mesh.primitive_plane_add(size=1, location=(-0.3, 1.1, 1.2), rotation=(math.pi / 2, 0, 0))
hu = bpy.context.object; hu.scale = (2.2, 1.4, 1)
mh = video_emisivo('humo', HUMO, 0.5, 165, offset=0)
# el humo suma luz gris solo donde hay humo (mezcla aditiva con transparencia)
N = mh.node_tree.nodes; L = mh.node_tree.links
tr = N.new('ShaderNodeBsdfTransparent'); mx = N.new('ShaderNodeMixShader'); out = N['Material Output']; em = N['Emission']; tex = N['Image Texture']
L.new(tex.outputs['Color'], mx.inputs['Fac']); L.new(tr.outputs['BSDF'], mx.inputs[1]); L.new(em.outputs['Emission'], mx.inputs[2]); L.new(mx.outputs['Shader'], out.inputs['Surface'])
hu.data.materials.append(mh)

# ---------------- luz del fuego que entra por la ventanilla (parpadeo) y relleno azul de cabina
bpy.ops.object.light_add(type='POINT', location=(0.05, 0.9, 1.15)); lf = bpy.context.object
lf.data.color = (1.0, 0.42, 0.1); lf.data.energy = 60; lf.data.shadow_soft_size = 0.4; lf.visible_camera = False; lf.visible_transmission = False; lf.visible_glossy = False
fc = lf.data.driver_add('energy'); fc.driver.expression = '60 + 25*sin(frame*0.9)*sin(frame*0.37+1)'
bpy.ops.object.light_add(type='AREA', location=(0.6, -1.6, 2.1)); lr = bpy.context.object
lr.data.color = (0.35, 0.5, 0.9); lr.data.energy = 2.5; lr.data.size = 1.5
lr.rotation_euler = (math.radians(60), 0, math.radians(20))

# ---------------- mundo oscuro + bruma ligera en cabina (rayos de luz desde la ventanilla)
w = bpy.data.worlds.new('noche'); sc.world = w; w.use_nodes = True
w.node_tree.nodes['Background'].inputs['Color'].default_value = (0.002, 0.003, 0.006, 1)
bpy.ops.mesh.primitive_cube_add(size=1, location=(0, -0.7, 1.05)); vol = bpy.context.object
vol.scale = (2.6, 1.6, 1.8); mv = bpy.data.materials.new('bruma'); mv.use_nodes = True
Nv = mv.node_tree.nodes; Nv.remove(Nv['Principled BSDF']); pv = Nv.new('ShaderNodeVolumePrincipled')
pv.inputs['Density'].default_value = 0.035; mv.node_tree.links.new(pv.outputs['Volume'], Nv['Material Output'].inputs['Volume'])
vol.data.materials.append(mv)

# ---------------- cámara: 40 mm, ligera respiración (empuje lento), foco en la ventanilla
bpy.ops.object.camera_add(location=(-0.05, -1.75, 1.02)); cam = bpy.context.object; sc.camera = cam
cam.data.lens = 35; cam.data.dof.use_dof = True; cam.data.dof.aperture_fstop = 4.0
bpy.ops.object.empty_add(location=(0.12, 0.16, 1.02)); foco = bpy.context.object
cam.data.dof.focus_object = foco
tc = cam.constraints.new('TRACK_TO'); tc.target = foco; tc.track_axis = 'TRACK_NEGATIVE_Z'; tc.up_axis = 'UP_Y'
cam.keyframe_insert('location', frame=F0 if F0 == 1 else 1)
cam.location = (-0.03, -1.6, 1.03); cam.keyframe_insert('location', frame=120)

# ---------------- compositor (Blender 4.0): bloom suave
sc.use_nodes = True; nt = sc.node_tree
rl = nt.nodes['Render Layers']; comp = nt.nodes['Composite']
gl = nt.nodes.new('CompositorNodeGlare'); gl.glare_type = 'FOG_GLOW'; gl.threshold = 0.9; gl.size = 7; gl.mix = -0.6
nt.links.new(rl.outputs['Image'], gl.inputs['Image']); nt.links.new(gl.outputs['Image'], comp.inputs['Image'])

sc.render.image_settings.file_format = 'JPEG'; sc.render.image_settings.quality = 94
os.makedirs(OUT, exist_ok=True); sc.render.filepath = os.path.join(OUT, 'f_')
bpy.ops.render.render(animation=True)
