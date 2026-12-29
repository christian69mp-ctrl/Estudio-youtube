"""#57/#64-78 · Laboratorio forense GENÉRICO (RECREACIÓN): banco blanco, gradilla con tubos, pipeta, termociclador con luz de estado
y una pantalla con un electroferograma genérico (no es del caso). Sin personas. Uso: blender -b --python p57_laboratorio.py -- salida.png [previa|detalle]"""
import bpy, math, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import hp3d_base as B
args = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else ['p57.png']
modo = args[1] if len(args) > 1 else ''
sc = B.limpiar(); C = B.C
B.mundo_oscuro(sc, (0.010, 0.012, 0.014), 1.0)
def caja(nombre, loc, dim, mat, bev=0.0, seg=4, rot=(0, 0, 0)):
    bpy.ops.mesh.primitive_cube_add(size=1, location=loc, rotation=rot); o = bpy.context.object; o.name = nombre; o.scale = dim
    bpy.ops.object.transform_apply(scale=True)
    if bev: m = o.modifiers.new('bev', 'BEVEL'); m.width = bev; m.segments = seg
    o.data.materials.append(mat); return o
banco = C.pbr('banco', 'brushed_concrete', escala=1.5, tinte=(0.55, 0.57, 0.58), rough_mult=0.7, bump=0.2)
caja('banco', (0, 0, -0.02), (2.4, 0.9, 0.04), banco, 0.006)
pared = C.pbr('pared', 'plastered_wall_04', escala=1.2, tinte=(0.55, 0.58, 0.60), rough_mult=1.0, bump=0.3)
bpy.ops.mesh.primitive_plane_add(size=5, location=(0, 0.45, 1.2), rotation=(math.radians(90), 0, 0)); bpy.context.object.data.materials.append(pared)
# gradilla con tubos
gris = B.mat_simple('gradilla', (0.22, 0.30, 0.40), rough=0.5)
caja('gradilla', (-0.28, 0.05, 0.03), (0.26, 0.09, 0.012), gris, 0.003)
caja('gradilla2', (-0.28, 0.05, 0.075), (0.26, 0.09, 0.008), gris, 0.003)
vidrio = B.cristal_hueco('vidrio', (0.95, 0.97, 1.0), 0.02)
liq = [B.mat_simple('liq%d' % i, c, rough=0.2) for i, c in enumerate(((0.92, 0.90, 0.82), (0.90, 0.84, 0.68), (0.80, 0.86, 0.92)))]
for i in range(8):
    for j in range(2):
        x = -0.38 + i * 0.029; y = 0.03 + j * 0.04
        bpy.ops.mesh.primitive_cylinder_add(vertices=48, radius=0.007, depth=0.10, location=(x, y, 0.07)); t = bpy.context.object; B.suavizar(t); t.data.materials.append(vidrio)
        t.modifiers.new('sol', 'SOLIDIFY').thickness = 0.0008
        bpy.ops.mesh.primitive_cylinder_add(vertices=48, radius=0.0062, depth=0.04, location=(x, y, 0.045)); B.suavizar(bpy.context.object); bpy.context.object.data.materials.append(liq[(i + j) % 3])
        bpy.ops.mesh.primitive_cylinder_add(radius=0.0085, depth=0.012, location=(x, y, 0.125)); bpy.context.object.data.materials.append(B.mat_simple('tapon%d%d' % (i, j), (0.55, 0.12, 0.10) if (i + j) % 4 == 0 else (0.85, 0.85, 0.85), rough=0.4))
# pipeta apoyada en su soporte
blanco = B.mat_simple('pipeta', (0.90, 0.90, 0.88), rough=0.3)
bpy.ops.mesh.primitive_cylinder_add(radius=0.013, depth=0.20, location=(0.02, -0.02, 0.12), rotation=(math.radians(12), 0, math.radians(8))); bpy.context.object.data.materials.append(blanco)
bpy.ops.mesh.primitive_cone_add(radius1=0.004, radius2=0.012, depth=0.07, location=(0.0, -0.005, 0.0), rotation=(math.radians(12), 0, math.radians(8))); bpy.context.object.data.materials.append(vidrio)
caja('soporte', (0.03, 0.02, 0.01), (0.07, 0.07, 0.02), gris, 0.004)
# termociclador con luz de estado
caja('termo', (0.34, 0.12, 0.09), (0.30, 0.26, 0.18), B.mat_simple('termo', (0.85, 0.86, 0.86), rough=0.4), 0.01)
caja('tapa', (0.34, 0.12, 0.185), (0.28, 0.24, 0.012), B.mat_simple('tapa', (0.30, 0.32, 0.34), rough=0.35), 0.005)
led = bpy.data.materials.new('led'); led.use_nodes = True; e = led.node_tree.nodes.new('ShaderNodeEmission'); e.inputs['Color'].default_value = (0.2, 1.0, 0.4, 1); e.inputs['Strength'].default_value = 25
led.node_tree.links.new(e.outputs[0], led.node_tree.nodes['Material Output'].inputs[0])
caja('led', (0.24, -0.011, 0.12), (0.012, 0.002, 0.006), led)
# pantalla con electroferograma genérico (emisión)
img = bpy.data.images.load(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'pantalla_electro_generica.png'))
pm = bpy.data.materials.new('pantalla'); pm.use_nodes = True; N = pm.node_tree.nodes; Lk = pm.node_tree.links
ti = N.new('ShaderNodeTexImage'); ti.image = img; em = N.new('ShaderNodeEmission'); em.inputs['Strength'].default_value = 2.2
Lk.new(ti.outputs['Color'], em.inputs['Color']); Lk.new(em.outputs[0], N['Material Output'].inputs[0])
caja('monitor', (-0.02, 0.30, 0.25), (0.56, 0.03, 0.33), B.mat_simple('marco', (0.05, 0.05, 0.05), rough=0.4), 0.008)
bpy.ops.mesh.primitive_plane_add(size=1, location=(-0.02, 0.284, 0.25), rotation=(math.radians(90), 0, 0)); scr = bpy.context.object; scr.scale = (0.52, 0.29, 1); scr.data.materials.append(pm)
# atrezo: caja de guantes, cuaderno cerrado, microtubos sueltos
caja('guantes', (-0.52, 0.12, 0.045), (0.13, 0.24, 0.09), B.mat_simple('caja_g', (0.42, 0.55, 0.68), rough=0.6), 0.004)
caja('cuaderno', (0.12, -0.18, 0.006), (0.22, 0.16, 0.012), B.mat_simple('cuad', (0.15, 0.14, 0.13), rough=0.6), 0.003, rot=(0, 0, math.radians(-12)))
for k in range(5):
    bpy.ops.mesh.primitive_cone_add(radius1=0.002, radius2=0.005, depth=0.03, location=(-0.08 + k * 0.012, -0.10 - k * 0.006, 0.006), rotation=(math.radians(90), 0, math.radians(20 + k * 30))); bpy.context.object.data.materials.append(vidrio)
# luces: fluorescente frío arriba + práctico de la pantalla + recorte cálido muy bajo (tono HP)
B.luz_area('techo', (0.3, -0.3, 1.2), (math.radians(15), 0, 0), 30, color=(0.85, 0.92, 1.0), tam=0.6)
B.luz_area('recorte', (0.9, 0.4, 0.4), (math.radians(70), 0, math.radians(120)), 25, color=(1.0, 0.72, 0.45), tam=0.5)
if modo.startswith('detalle'):     # v2: contraluz cálido bajo detrás de la gradilla para que se lea el líquido dentro de los tubos
    B.luz_area('contraluz', (-0.28, 0.32, 0.06), (math.radians(90), 0, 0), 2.2, color=(1.0, 0.86, 0.7), tam=0.18)
    B.luz_area('bajo', (-0.15, -0.25, 0.05), (math.radians(90), 0, math.radians(23)), 1.0, color=(1.0, 0.9, 0.78), tam=0.12)
    for m_ in liq: m_.node_tree.nodes['Principled BSDF'].inputs['Subsurface Weight'].default_value = 0.35
    cam, _ = B.camara((-0.12, -0.32, 0.16), (-0.28, 0.05, 0.08), lente=70); foco = bpy.data.objects.get('Cylinder')
else:
    cam, _ = B.camara((0.30, -0.95, 0.42), (0.0, 0.08, 0.12), lente=40); foco = bpy.data.objects['termo']
B.acabado(sc, cam, foco=foco, fstop=3.2, exposicion=-0.4, muestras=64 if modo in ('previa', 'detallep') else 320, res=(640, 360) if modo in ('previa', 'detallep') else (1920, 1080))
B.render(sc, args[0])
