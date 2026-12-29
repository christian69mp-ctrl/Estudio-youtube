"""Base común de los planos «calidad cine» (D-ESTUDIO-087) de «aviones», para Blender 4.0 (el del sistema: apt).
El módulo del estudio (ESTUDIO/herramientas/cine3d/cine3d.py) usa la API del compositor de Blender 5; aquí se reproduce su
acabado con la API de 4.0 (AgX, desenfoque de movimiento, DOF, niebla por Mist, bloom, aberración) y se reutilizan sus
materiales (pbr, cristal, metal_cepillado, bisel). Sin texto en el render (los rótulos los pone el motor de montaje).
Texturas: Poly Haven CC0 en ~/polyhaven; Blue Marble (NASA, DP) y mapa dibujado (Natural Earth, DP) en $CINE_TEX."""
import bpy, math, os, sys
sys.path.insert(0, '/home/user/Estudio-youtube/ESTUDIO/herramientas/cine3d')
import cine3d as C                                     # pbr(), cristal(), metal_cepillado(), bisel()…
TEX = os.environ.get('CINE_TEX', '/tmp/claude-0/s/559610332127/scratchpad/cine/')
PH = C.PH
D2R = math.pi / 180

def escena(fps=25, frames=125, res=None, muestras=16):
    res = res or tuple(int(x) for x in os.environ.get('RES', '1280x720').split('x'))
    bpy.ops.wm.read_factory_settings(use_empty=True)
    sc = bpy.context.scene; sc.render.engine = 'CYCLES'; sc.cycles.device = 'CPU'; sc.cycles.samples = muestras
    sc.render.fps = fps; sc.frame_start = 1; sc.frame_end = frames
    sc.render.resolution_x, sc.render.resolution_y = res; sc.render.resolution_percentage = 100
    sc.render.image_settings.file_format = 'JPEG'; sc.render.image_settings.quality = 93
    sc.world = bpy.data.worlds.new('mundo'); sc.world.use_nodes = True
    return sc

def hdri(sc, nombre, fuerza=1.0, rot=0.0):
    nt = sc.world.node_tree; N = nt.nodes; L = nt.links; bg = N['Background']
    t = N.new('ShaderNodeTexEnvironment'); t.image = bpy.data.images.load(PH + nombre)
    mp = N.new('ShaderNodeMapping'); tc = N.new('ShaderNodeTexCoord'); mp.inputs['Rotation'].default_value[2] = rot
    L.new(tc.outputs['Generated'], mp.inputs['Vector']); L.new(mp.outputs['Vector'], t.inputs['Vector'])
    L.new(t.outputs['Color'], bg.inputs['Color']); bg.inputs['Strength'].default_value = fuerza

def cine(sc, cam_foco=None, **kw):
    """Blender ≥ 5 (pip install bpy): el acabado NATIVO de cine3d (con OIDN). Blender 4.0 (apt): la versión compatible de abajo."""
    if bpy.app.version >= (5, 0, 0):
        nf = kw.get('niebla_fuerza', 0.0)
        C.cine(sc, cam_foco=cam_foco, niebla=kw.get('niebla', (0.75, 0.72, 0.68)), niebla_ini=kw.get('niebla_ini', 3.0), niebla_prof=kw.get('niebla_prof', 30.0),
               niebla_fuerza=nf, glare=kw.get('glare', 0.5), umbral=kw.get('umbral', 1.0), dispersion=kw.get('dispersion', 0.004),
               look=kw.get('look', 'AgX - Medium High Contrast'), exposicion=kw.get('exposicion', 0.0))
        return
    return cine40(sc, cam_foco=cam_foco, **kw)

def cine40(sc, cam_foco=None, niebla=(0.75, 0.72, 0.68), niebla_ini=3.0, niebla_prof=30.0, niebla_fuerza=0.12,
         glare=0.5, umbral=1.0, dispersion=0.004, look='AgX - Medium High Contrast', exposicion=0.0, mblur=True):
    cy = sc.cycles; cy.max_bounces, cy.diffuse_bounces, cy.glossy_bounces, cy.transmission_bounces = 8, 3, 4, 8
    cy.use_denoising = False                 # el Blender de apt no trae OpenImageDenoise: más muestras + umbral adaptativo; denoise suave en el montaje
    cy.use_adaptive_sampling = True; cy.adaptive_threshold = 0.04
    cy.caustics_reflective = False; cy.caustics_refractive = False
    sc.view_settings.view_transform = 'AgX'
    try: sc.view_settings.look = look
    except Exception: pass
    sc.view_settings.exposure = exposicion
    sc.render.use_motion_blur = mblur; sc.render.motion_blur_shutter = 0.5
    for cam, obj, f in (cam_foco or []):
        cam.data.dof.use_dof = True; cam.data.dof.aperture_fstop = f
        if obj is not None: cam.data.dof.focus_object = obj
    sc.world.mist_settings.start = niebla_ini; sc.world.mist_settings.depth = niebla_prof; sc.world.mist_settings.falloff = 'QUADRATIC'
    sc.view_layers[0].use_pass_mist = True
    sc.use_nodes = True; nt = sc.node_tree; N = nt.nodes; L = nt.links
    for n in list(N): N.remove(n)
    rl = N.new('CompositorNodeRLayers'); comp = N.new('CompositorNodeComposite'); img = rl.outputs['Image']
    if niebla_fuerza > 0:
        mul = N.new('CompositorNodeMath'); mul.operation = 'MULTIPLY'; mul.inputs[1].default_value = niebla_fuerza
        L.new(rl.outputs['Mist'], mul.inputs[0])
        mx = N.new('CompositorNodeMixRGB'); L.new(mul.outputs[0], mx.inputs[0]); L.new(img, mx.inputs[1]); mx.inputs[2].default_value = (*niebla, 1)
        img = mx.outputs[0]
    if glare > 0:
        gl = N.new('CompositorNodeGlare'); gl.glare_type = 'FOG_GLOW'; gl.threshold = umbral; gl.mix = -1 + glare; gl.quality = 'MEDIUM'
        L.new(img, gl.inputs['Image']); img = gl.outputs['Image']
    if dispersion > 0:
        ld = N.new('CompositorNodeLensdist'); ld.inputs['Dispersion'].default_value = dispersion
        L.new(img, ld.inputs['Image']); img = ld.outputs['Image']
    L.new(img, comp.inputs['Image'])

def mat_img(nombre, ruta, rough=0.5, uv=True, emision=0.0, especular=0.3):
    m = bpy.data.materials.new(nombre); m.use_nodes = True; N = m.node_tree.nodes; L = m.node_tree.links; b = N['Principled BSDF']
    t = N.new('ShaderNodeTexImage'); t.image = bpy.data.images.load(ruta, check_existing=True); t.interpolation = 'Cubic'
    L.new(t.outputs['Color'], b.inputs['Base Color']); b.inputs['Roughness'].default_value = rough
    try: b.inputs['Specular IOR Level'].default_value = especular
    except Exception: pass
    if emision:
        L.new(t.outputs['Color'], b.inputs['Emission Color']); b.inputs['Emission Strength'].default_value = emision
    return m, t

def camara(pos, mira, lente=35):
    cd = bpy.data.cameras.new('cam'); cd.lens = lente; cam = bpy.data.objects.new('cam', cd); bpy.context.scene.collection.objects.link(cam)
    cam.location = pos; obj = bpy.data.objects.new('mira', None); obj.location = mira; bpy.context.scene.collection.objects.link(obj)
    tr = cam.constraints.new('TRACK_TO'); tr.target = obj; tr.track_axis = 'TRACK_NEGATIVE_Z'; tr.up_axis = 'UP_Y'
    bpy.context.scene.camera = cam; return cam, obj

def key(obj, attr, valores):                      # valores: [(frame, valor)…] con interpolación suave
    for f, v in valores:
        setattr(obj, attr, v); obj.keyframe_insert(attr, frame=f)

def esf_xyz(lat, lon, r=1.0):                    # misma convención que la textura equirectangular de Blender (UV sphere)
    la, lo = lat * D2R, lon * D2R
    return (r * math.cos(la) * math.cos(lo), r * math.cos(la) * math.sin(lo), r * math.sin(la))
