"""#0 · Jersey de punto crudo extendido dentro de una bolsa de pruebas, sobre mesa de acero (RECREACIÓN; vista de foto de pruebas).
También miniatura A (1280×720, bolsa en el tercio izquierdo). Uso: blender -b --python p00_jersey_bolsa.py -- salida.png [mini|previa]"""
import bpy, bmesh, math, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import hp3d_base as B
args = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else ['p00.png']
modo = args[1] if len(args) > 1 else ''
sc = B.limpiar(); C = B.C
B.mundo_oscuro(sc, (0.004, 0.0035, 0.003), 1.0)
def caja(nombre, loc, dim, mat, bev=0.0, seg=4, rot=(0, 0, 0)):
    bpy.ops.mesh.primitive_cube_add(size=1, location=loc, rotation=rot); o = bpy.context.object; o.name = nombre; o.scale = dim
    bpy.ops.object.transform_apply(scale=True)
    if bev: m = o.modifiers.new('bev', 'BEVEL'); m.width = bev; m.segments = seg
    o.data.materials.append(mat); return o
acero = C.metal_cepillado('acero', (0.50, 0.50, 0.51), rough=0.42, aniso=0.5)
caja('mesa', (0, 0, -0.02), (3.0, 2.0, 0.04), acero, 0.004)
# --- jersey extendido (silueta en planta, extruida, subdividida y arrugada)
S = 0.62
P = [(-0.30, -0.42), (-0.12, -0.46), (-0.06, -0.38), (0.06, -0.38), (0.12, -0.46), (0.30, -0.42), (0.62, -0.18), (0.70, 0.30),
     (0.56, 0.34), (0.46, 0.00), (0.40, 0.50), (-0.40, 0.50), (-0.46, 0.00), (-0.56, 0.34), (-0.70, 0.30), (-0.62, -0.18)]
me = bpy.data.meshes.new('jersey'); bm = bmesh.new()
vs = [bm.verts.new((x * S, -y * S, 0.012)) for x, y in P]; f = bm.faces.new(vs)
ext = bmesh.ops.extrude_face_region(bm, geom=[f]); 
for v in [e for e in ext['geom'] if isinstance(e, bmesh.types.BMVert)]: v.co.z += 0.016
bm.to_mesh(me); bm.free()
jer = bpy.data.objects.new('jersey', me); bpy.context.collection.objects.link(jer)
rm = jer.modifiers.new('rm', 'REMESH'); rm.mode = 'VOXEL'; rm.voxel_size = 0.0045; rm.use_smooth_shade = True
sb2 = jer.modifiers.new('sub2', 'SUBSURF'); sb2.levels = 1; sb2.render_levels = 1
ds = jer.modifiers.new('dis', 'DISPLACE'); tx = bpy.data.textures.new('arrugas', 'CLOUDS'); tx.noise_scale = 0.10; tx.noise_depth = 3; ds.texture = tx; ds.strength = 0.022
ds2 = jer.modifiers.new('dis2', 'DISPLACE'); tx2 = bpy.data.textures.new('pliegue', 'STUCCI'); tx2.noise_scale = 0.18; tx2.turbulence = 3; ds2.texture = tx2; ds2.strength = 0.006
B.suavizar(jer)
punto = C.pbr('punto', 'knitted_fleece', escala=5.0, tinte=(1.0, 0.86, 0.66), rough_mult=1.1, bump=1.6)
jer.data.materials.append(punto)
# cuello: anillo canalé ligeramente más oscuro
bpy.ops.mesh.primitive_torus_add(major_radius=0.055, minor_radius=0.012, location=(0, 0.245, 0.030)); cue = bpy.context.object; cue.scale = (1.5, 0.7, 0.22)
cue.data.materials.append(C.pbr('punto2', 'knitted_fleece', escala=10.0, tinte=(0.55, 0.48, 0.40), rough_mult=1.2, bump=1.0))
# (canalé en tiras descartado en la v2: se leía como listones blancos)
# --- bolsa de pruebas: lámina transparente con arrugas, borde soldado y cierre
bpy.ops.mesh.primitive_plane_add(size=1, location=(0, 0.02, 0.06)); bolsa = bpy.context.object; bolsa.scale = (1.02, 0.80, 1)
bpy.ops.object.transform_apply(scale=True)
s3 = bolsa.modifiers.new('sub', 'SUBSURF'); s3.levels = 3; s3.render_levels = 3; s3.subdivision_type = 'SIMPLE'
d3 = bolsa.modifiers.new('dis', 'DISPLACE'); t3 = bpy.data.textures.new('pliegues', 'CLOUDS'); t3.noise_scale = 0.07; t3.noise_depth = 3; d3.texture = t3; d3.strength = 0.022
s3.levels = 5; s3.render_levels = 5; B.suavizar(bolsa)
bolsa.data.materials.append(B.plastico_bolsa())
blanco = B.mat_simple('soldadura', (0.88, 0.89, 0.90), rough=0.3)
caja('cierre', (0, 0.42, 0.064), (1.02, 0.03, 0.004), B.mat_simple('cierre', (0.55, 0.12, 0.10), rough=0.4))
caja('soldadura', (0, -0.38, 0.062), (1.02, 0.02, 0.002), blanco)
for sx in (-1, 1): caja('sold_l%d' % sx, (sx * 0.505, 0.02, 0.062), (0.012, 0.80, 0.002), blanco)
# cinta de precinto lacre en diagonal (esquina superior derecha)
caja('cinta', (0.36, 0.30, 0.07), (0.46, 0.07, 0.002), B.mat_simple('lacre', (0.22, 0.012, 0.01), rough=0.5), rot=(0, 0, math.radians(-32)))
# etiqueta impresa
caja('etiqueta', (-0.36, -0.29, 0.068), (0.22, 0.10, 0.0015), B.mat_simple('etiqueta', (0.86, 0.84, 0.78), rough=0.65))
for i, (txt, sz, dy) in enumerate((('PRUEBA', 0.034, 0.012), ('DIC 2001', 0.026, -0.030))):
    bpy.ops.object.text_add(location=(-0.455, -0.29 + dy, 0.0695)); t = bpy.context.object; t.data.body = txt; t.data.size = sz
    t.data.materials.append(B.mat_simple('tinta%d' % i, (0.02, 0.02, 0.02), rough=0.8))
# luces
MINI = modo.startswith('mini')
B.luz_foco('cenital', (0.05, -0.15, 1.9), (math.radians(5), 0, 0), 520 if not MINI else 600, color=(0.86, 0.9, 1.0), cono=0.5 if not MINI else 0.62, blend=0.8 if not MINI else 0.95)
if not MINI: B.luz_area('recorte', (1.2, 1.0, 0.45), (math.radians(72), 0, math.radians(130)), 70, color=(1.0, 0.70, 0.42), tam=0.8)
if not MINI:
    B.luz_area('reflejo', (-0.30, 1.35, 1.30), (math.radians(-47), 0, math.radians(180 + 13)), 60, color=(1.0, 0.92, 0.82), tam=1.4).data.shape = 'RECTANGLE'
B.luz_area('relleno', (-1.3, -1.0, 0.8), (math.radians(60), 0, math.radians(-55)), 8, color=(1.0, 0.85, 0.7), tam=1.6)
if MINI:     # miniatura A: jersey en la mitad izquierda; mitad derecha oscura y limpia para «ADN: ¿BASTA?»
    cam, _ = B.camara((0.60, -1.30, 1.40), (0.40, 0.03, 0.03), lente=35)
    B.acabado(sc, cam, foco=jer, fstop=5.6, muestras=160 if modo == 'mini' else 64, res=(1280, 720) if modo == 'mini' else (640, 360))
else:
    cam, _ = B.camara((0.30, -1.30, 1.25), (0.02, 0.0, 0.03), lente=50)
    B.acabado(sc, cam, foco=jer, fstop=4.5, muestras=160 if modo != 'previa' else 64, res=(1920, 1080) if modo != 'previa' else (640, 360))
B.render(sc, args[0])
