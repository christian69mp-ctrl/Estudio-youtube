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
for v in [e for e in ext['geom'] if isinstance(e, bmesh.types.BMVert)]: v.co.z += 0.010
bm.to_mesh(me); bm.free()
jer = bpy.data.objects.new('jersey', me); bpy.context.collection.objects.link(jer)
bv = jer.modifiers.new('bev', 'BEVEL'); bv.width = 0.005; bv.segments = 3
sb = jer.modifiers.new('sub', 'SUBSURF'); sb.levels = 2; sb.render_levels = 3; sb.subdivision_type = 'SIMPLE'
sb2 = jer.modifiers.new('sub2', 'SUBSURF'); sb2.levels = 1; sb2.render_levels = 1
ds = jer.modifiers.new('dis', 'DISPLACE'); tx = bpy.data.textures.new('arrugas', 'CLOUDS'); tx.noise_scale = 0.045; tx.noise_depth = 4; ds.texture = tx; ds.strength = 0.014
punto = C.pbr('punto', 'knitted_fleece', escala=2.6, tinte=(1.0, 0.86, 0.66), rough_mult=1.1, bump=1.6)
jer.data.materials.append(punto)
# cuello: anillo canalé ligeramente más oscuro
bpy.ops.mesh.primitive_torus_add(major_radius=0.055, minor_radius=0.012, location=(0, 0.245, 0.026)); cue = bpy.context.object; cue.scale = (1.5, 0.7, 0.35)
cue.data.materials.append(C.pbr('punto2', 'knitted_fleece', escala=10.0, tinte=(0.80, 0.73, 0.62), rough_mult=1.2, bump=1.0))
# --- bolsa de pruebas: lámina transparente con arrugas, borde soldado y cierre
bpy.ops.mesh.primitive_plane_add(size=1, location=(0, 0.02, 0.06)); bolsa = bpy.context.object; bolsa.scale = (1.02, 0.80, 1)
bpy.ops.object.transform_apply(scale=True)
s3 = bolsa.modifiers.new('sub', 'SUBSURF'); s3.levels = 3; s3.render_levels = 3; s3.subdivision_type = 'SIMPLE'
d3 = bolsa.modifiers.new('dis', 'DISPLACE'); t3 = bpy.data.textures.new('pliegues', 'CLOUDS'); t3.noise_scale = 0.12; d3.texture = t3; d3.strength = 0.03
bolsa.data.materials.append(B.plastico_bolsa())
blanco = B.mat_simple('soldadura', (0.88, 0.89, 0.90), rough=0.3)
caja('cierre', (0, 0.42, 0.064), (1.02, 0.03, 0.004), B.mat_simple('cierre', (0.55, 0.12, 0.10), rough=0.4))
caja('soldadura', (0, -0.38, 0.062), (1.02, 0.02, 0.002), blanco)
# cinta de precinto lacre en diagonal (esquina superior derecha)
caja('cinta', (0.36, 0.30, 0.07), (0.46, 0.07, 0.002), B.mat_simple('lacre', (0.22, 0.012, 0.01), rough=0.5), rot=(0, 0, math.radians(-32)))
# etiqueta impresa
caja('etiqueta', (-0.36, -0.29, 0.068), (0.22, 0.10, 0.0015), B.mat_simple('etiqueta', (0.86, 0.84, 0.78), rough=0.65))
for i, (txt, sz, dy) in enumerate((('PRUEBA', 0.034, 0.012), ('DIC 2001', 0.026, -0.030))):
    bpy.ops.object.text_add(location=(-0.455, -0.29 + dy, 0.0695)); t = bpy.context.object; t.data.body = txt; t.data.size = sz
    t.data.materials.append(B.mat_simple('tinta%d' % i, (0.02, 0.02, 0.02), rough=0.8))
# luces
B.luz_foco('cenital', (0.05, -0.15, 1.9), (math.radians(5), 0, 0), 520, color=(0.86, 0.9, 1.0), cono=0.5, blend=0.8)
B.luz_area('recorte', (1.2, 1.0, 0.45), (math.radians(72), 0, math.radians(130)), 70, color=(1.0, 0.70, 0.42), tam=0.8)
B.luz_area('relleno', (-1.3, -1.0, 0.8), (math.radians(60), 0, math.radians(-55)), 8, color=(1.0, 0.85, 0.7), tam=1.6)
if modo == 'mini':
    cam, _ = B.camara((0.62, -1.55, 1.45), (0.38, 0.02, 0.03), lente=50)
    B.acabado(sc, cam, foco=jer, fstop=5.6, muestras=160, res=(1280, 720))
else:
    cam, _ = B.camara((0.30, -1.30, 1.25), (0.02, 0.0, 0.03), lente=50)
    B.acabado(sc, cam, foco=jer, fstop=4.5, muestras=160 if modo != 'previa' else 64, res=(1920, 1080) if modo != 'previa' else (640, 360))
B.render(sc, args[0])
