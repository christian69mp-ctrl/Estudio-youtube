"""Base común de los planos 3D de Jubany (Blender 4.0, Cycles CPU, 0 créditos). Usa los materiales de ESTUDIO/herramientas/cine3d/cine3d.py
y un acabado compatible con Blender 4.0 (el cine() del módulo usa la API de compositor de 4.2+). Texturas Poly Haven CC0 en ~/polyhaven/."""
import bpy, math, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..', '..', '..', '..', 'ESTUDIO', 'herramientas', 'cine3d'))
import cine3d as C

def limpiar():
    bpy.ops.wm.read_factory_settings(use_empty=True)
    sc = bpy.context.scene; sc.render.engine = 'CYCLES'; sc.cycles.device = 'CPU'
    sc.world = bpy.data.worlds.new('mundo'); sc.world.use_nodes = True
    return sc

def acabado(sc, cam, foco=None, fstop=2.8, muestras=96, res=(1920, 1080), exposicion=0.0, glare=0.45):
    sc.render.resolution_x, sc.render.resolution_y = res; sc.render.resolution_percentage = 100
    cy = sc.cycles; cy.samples = muestras
    cy.use_adaptive_sampling = True; cy.adaptive_threshold = 0.02
    try:
        cy.use_denoising = True; cy.denoiser = 'OPENIMAGEDENOISE'     # bpy de PyPI (Blender 5.x) trae OIDN
    except Exception:
        cy.use_denoising = False
    cy.max_bounces = 6; cy.sample_clamp_indirect = 1.5; cy.sample_clamp_direct = 8.0; cy.blur_glossy = 1.0; cy.caustics_reflective = False; cy.caustics_refractive = False
    try: sc.view_settings.view_transform = 'AgX'
    except Exception: pass
    for lk in ('AgX - Medium High Contrast', 'Medium High Contrast', 'AgX - Base Contrast'):
        try: sc.view_settings.look = lk; break
        except Exception: pass
    sc.view_settings.exposure = exposicion
    cam.data.dof.use_dof = True; cam.data.dof.aperture_fstop = fstop
    if foco is not None: cam.data.dof.focus_object = foco
    sc.camera = cam
    if bpy.app.version >= (4, 2, 0):     # bpy 5.x: acabado cine del módulo común (bloom, lente, AgX)
        C.cine(sc, niebla_fuerza=0.0, glare=glare, look='AgX - Medium High Contrast', exposicion=exposicion, mblur=False,
               cam_foco=[(cam, foco, fstop)], bounces=(14, 4, 6, 14))
        cy.samples = muestras; return
    # compositor 4.0: bloom suave + aberración sutil
    sc.use_nodes = True; nt = sc.node_tree; nt.nodes.clear()
    rl = nt.nodes.new('CompositorNodeRLayers'); co = nt.nodes.new('CompositorNodeComposite')
    gl = nt.nodes.new('CompositorNodeGlare'); gl.glare_type = 'FOG_GLOW'; gl.threshold = 0.9; gl.mix = -1 + glare; gl.size = 7
    ld = nt.nodes.new('CompositorNodeLensdist'); ld.inputs['Dispersion'].default_value = 0.004
    nt.links.new(rl.outputs['Image'], gl.inputs['Image']); nt.links.new(gl.outputs['Image'], ld.inputs['Image']); nt.links.new(ld.outputs['Image'], co.inputs['Image'])

def mundo_oscuro(sc, color=(0.012, 0.010, 0.009), fuerza=1.0):
    bg = sc.world.node_tree.nodes['Background']; bg.inputs['Color'].default_value = (*color, 1); bg.inputs['Strength'].default_value = fuerza

def luz_area(nombre, loc, rot, energia, color=(1, 0.82, 0.62), tam=1.0):
    d = bpy.data.lights.new(nombre, 'AREA'); d.energy = energia; d.color = color; d.size = tam
    o = bpy.data.objects.new(nombre, d); bpy.context.collection.objects.link(o); o.location = loc; o.rotation_euler = rot; return o

def luz_foco(nombre, loc, rot, energia, color=(1, 0.8, 0.6), cono=0.6, blend=0.4):
    d = bpy.data.lights.new(nombre, 'SPOT'); d.energy = energia; d.color = color; d.spot_size = cono; d.spot_blend = blend
    o = bpy.data.objects.new(nombre, d); bpy.context.collection.objects.link(o); o.location = loc; o.rotation_euler = rot; return o

def camara(loc, mira, lente=50):
    d = bpy.data.cameras.new('cam'); d.lens = lente; o = bpy.data.objects.new('cam', d); bpy.context.collection.objects.link(o); o.location = loc
    t = bpy.data.objects.new('mira', None); bpy.context.collection.objects.link(t); t.location = mira
    c = o.constraints.new('TRACK_TO'); c.target = t; c.track_axis = 'TRACK_NEGATIVE_Z'; c.up_axis = 'UP_Y'
    return o, t

def mat_simple(nombre, color, rough=0.5, metal=0.0):
    m = bpy.data.materials.new(nombre); m.use_nodes = True; b = m.node_tree.nodes['Principled BSDF']
    b.inputs['Base Color'].default_value = (*color, 1); b.inputs['Roughness'].default_value = rough; b.inputs['Metallic'].default_value = metal; return m

def plastico_bolsa(nombre='bolsa'):
    m = bpy.data.materials.new(nombre); m.use_nodes = True; nt = m.node_tree; N = nt.nodes; L = nt.links; b = N['Principled BSDF']
    b.inputs['Base Color'].default_value = (0.95, 0.96, 0.97, 1); b.inputs['Roughness'].default_value = 0.08
    b.inputs['Alpha'].default_value = 0.06; b.inputs['Coat Weight'].default_value = 1.0; b.inputs['Coat Roughness'].default_value = 0.06
    tc = N.new('ShaderNodeTexCoord'); no = N.new('ShaderNodeTexNoise'); no.inputs['Scale'].default_value = 7; no.inputs['Detail'].default_value = 8
    L.new(tc.outputs['Object'], no.inputs['Vector']); bu = N.new('ShaderNodeBump'); bu.inputs['Strength'].default_value = 0.6
    L.new(no.outputs['Fac'], bu.inputs['Height']); L.new(bu.outputs['Normal'], b.inputs['Coat Normal'])
    return m

def render(sc, salida):
    sc.render.filepath = salida; sc.render.image_settings.file_format = 'PNG'
    bpy.ops.render.render(write_still=True)

def cristal_hueco(nombre, color=(0.94, 0.96, 0.95), rough=0.03):
    """Cristal que deja pasar la luz en los rayos de sombra (sin cáusticas, el contenido de una botella o un tubo se veía negro)."""
    m = C.cristal(nombre, color, rough); nt = m.node_tree; N = nt.nodes; L = nt.links
    out = N['Material Output']; bsdf = N['Principled BSDF']
    lp = N.new('ShaderNodeLightPath'); tr = N.new('ShaderNodeBsdfTransparent'); mx = N.new('ShaderNodeMixShader')
    L.new(lp.outputs['Is Shadow Ray'], mx.inputs['Fac']); L.new(bsdf.outputs[0], mx.inputs[1]); L.new(tr.outputs[0], mx.inputs[2])
    L.new(mx.outputs[0], out.inputs['Surface']); return m

def mat_imagen(nombre, ruta, rough=0.7, alpha=False, sss=0.0):
    """Material con textura de imagen (UV). Para etiquetas, caras de brik y papel."""
    m = bpy.data.materials.new(nombre); m.use_nodes = True; N = m.node_tree.nodes; L = m.node_tree.links; b = N['Principled BSDF']
    ti = N.new('ShaderNodeTexImage'); ti.image = bpy.data.images.load(ruta); L.new(ti.outputs['Color'], b.inputs['Base Color'])
    b.inputs['Roughness'].default_value = rough
    if sss: b.inputs['Subsurface Weight'].default_value = sss
    return m

def suavizar(o):
    for p in o.data.polygons: p.use_smooth = True
