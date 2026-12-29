"""Plano 7 (D-087): «Intenta aplanar la piel de una naranja… Con la Tierra pasa lo mismo: no se puede pasar a un papel sin deformarla».
Naranja real (piel con poros, albedo blanco por dentro) en 8 gajos de piel; los gajos se abren y se aplastan sobre la mesa como
pétalos que conservan las longitudes de cada paralelo (r = R·θ, ángulo = c + Δλ·sen θ/θ): quedan HUECOS. Después la misma piel
pasa a ser la Tierra (Blue Marble, NASA, DP). Tiempos (s): 0-1,5 naranja · 1,5-6,3 se abre y aplasta · 6,3-8,1 huecos ·
8,1-14 la piel es la Tierra. Uso: blender -b --python p7_naranja.py -- carpeta_salida [frame_unico]"""
import bpy, bmesh, math, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import comun as K
from mathutils import Vector
arg = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else sys.argv[1:]   # blender -b --python … -- args  |  python3 (pip bpy) … args
OUT = arg[0] if arg else '/tmp/p7/'; UNO = int(arg[1]) if len(arg) > 1 else None
FPS = 25; F = lambda s: int(round(s * FPS)) + 1
sc = K.escena(frames=F(14.0), muestras=int(os.environ.get('MUESTRAS', 32)))
K.hdri(sc, 'brown_photostudio_02_1k.hdr', fuerza=0.9, rot=1.2)
R = 1.0; Z0 = -R                                               # la naranja apoyada en la mesa (z = −1)
bpy.ops.mesh.primitive_plane_add(size=30, location=(0, 0, Z0 - 0.003)); mesa = bpy.context.object
mesa.data.materials.append(K.C.pbr('madera', 'wood_table_001', escala=0.3, res='2k'))
bpy.ops.object.light_add(type='AREA', location=(-4.5, -3.0, 5.0)); v = bpy.context.object; v.data.energy = 1500; v.data.size = 4; v.data.color = (1.0, 0.88, 0.72)
v.rotation_euler = (Vector((0, 0, Z0)) - v.location).to_track_quat('-Z', 'Y').to_euler()
bpy.ops.object.light_add(type='AREA', location=(4.5, -4.0, 2.0)); r = bpy.context.object; r.data.energy = 350; r.data.size = 5; r.data.color = (0.8, 0.88, 1.0)
r.rotation_euler = (Vector((0, 0, Z0)) - r.location).to_track_quat('-Z', 'Y').to_euler()
# material de la piel: naranja con poros (Voronoi → bump) y transición a la Tierra; por dentro, albedo blanco
mp = bpy.data.materials.new('piel'); mp.use_nodes = True; N = mp.node_tree.nodes; L = mp.node_tree.links; b = N['Principled BSDF']
uv = N.new('ShaderNodeUVMap'); ti = N.new('ShaderNodeTexImage'); ti.image = bpy.data.images.load(K.TEX + 'tierra_nasa.jpg'); ti.interpolation = 'Cubic'
L.new(uv.outputs['UV'], ti.inputs['Vector'])
nar = N.new('ShaderNodeRGB'); nar.outputs[0].default_value = (0.55, 0.075, 0.0, 1)
vo = N.new('ShaderNodeTexVoronoi'); vo.inputs['Scale'].default_value = 120; tc = N.new('ShaderNodeTexCoord'); L.new(tc.outputs['Object'], vo.inputs['Vector'])
bp = N.new('ShaderNodeBump'); bp.inputs['Strength'].default_value = 0.6; bp.inputs['Distance'].default_value = 0.02; bp.invert = True; L.new(vo.outputs['Distance'], bp.inputs['Height'])
mx = N.new('ShaderNodeMix'); mx.data_type = 'RGBA'; L.new(nar.outputs[0], mx.inputs[6]); L.new(ti.outputs['Color'], mx.inputs[7])
mx.inputs[0].default_value = 0.0; mx.inputs[0].keyframe_insert('default_value', frame=F(8.3)); mx.inputs[0].default_value = 1.0; mx.inputs[0].keyframe_insert('default_value', frame=F(10.3))
bfm = N.new('ShaderNodeMath'); bfm.operation = 'MULTIPLY'; L.new(bp.outputs['Normal'], b.inputs['Normal'])
blanco = N.new('ShaderNodeRGB'); blanco.outputs[0].default_value = (0.93, 0.90, 0.80, 1)
gm = N.new('ShaderNodeNewGeometry'); cara = N.new('ShaderNodeMix'); cara.data_type = 'RGBA'
L.new(gm.outputs['Backfacing'], cara.inputs[0]); L.new(mx.outputs[2], cara.inputs[6]); L.new(blanco.outputs[0], cara.inputs[7]); L.new(cara.outputs[2], b.inputs['Base Color'])
b.inputs['Roughness'].default_value = 0.3
try: b.inputs['Coat Weight'].default_value = 0.35; b.inputs['Coat Roughness'].default_value = 0.22   # brillo de piel encerada
except Exception: pass
try: b.inputs['Subsurface Weight'].default_value = 0.05; b.inputs['Subsurface Radius'].default_value = (0.3, 0.12, 0.05)
except Exception: pass
# 8 gajos de piel (malla θ × Δλ); shape key «plana» = pétalo que conserva longitudes de paralelos
albedo = bpy.data.materials.new('albedo'); ba_ = albedo.node_tree.nodes['Principled BSDF']; ba_.inputs['Base Color'].default_value = (0.92, 0.88, 0.74, 1); ba_.inputs['Roughness'].default_value = 0.7
try: ba_.inputs['Subsurface Weight'].default_value = 0.3
except Exception: pass
nzA = albedo.node_tree.nodes.new('ShaderNodeTexNoise'); nzA.inputs['Scale'].default_value = 40; bpA = albedo.node_tree.nodes.new('ShaderNodeBump'); bpA.inputs['Strength'].default_value = 0.3
albedo.node_tree.links.new(nzA.outputs['Fac'], bpA.inputs['Height']); albedo.node_tree.links.new(bpA.outputs['Normal'], ba_.inputs['Normal'])
NG = 8; NT, NL = 64, 10; gajos = []
for gidx in range(NG):
    c = 2 * math.pi * gidx / NG; half = math.pi / NG
    bm = bmesh.new(); vs = []
    for i in range(NT + 1):
        th = math.pi * i / NT                                   # 0 = polo sur (apoyo), π = polo norte
        fila = []
        for j in range(NL + 1):
            d = -half + 2 * half * j / NL; lon = c + d
            fila.append(bm.verts.new((R * math.sin(th) * math.cos(lon), R * math.sin(th) * math.sin(lon), Z0 + R - R * math.cos(th))))
        vs.append(fila)
    uvl = bm.loops.layers.uv.new()
    for i in range(NT):
        for j in range(NL):
            f = bm.faces.new((vs[i][j], vs[i][j + 1], vs[i + 1][j + 1], vs[i + 1][j]))
            for lp, (ii, jj) in zip(f.loops, ((i, j), (i, j + 1), (i + 1, j + 1), (i + 1, j))):
                lon = c - half + 2 * half * jj / NL; lat = -90 + 180 * ii / NT
                lp[uvl].uv = (((math.degrees(lon) + 180) % 360) / 360, (lat + 90) / 180)
    bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=1e-6)
    me = bpy.data.meshes.new('gajo%d' % gidx); bm.to_mesh(me); bm.free()
    o = bpy.data.objects.new('gajo%d' % gidx, me); sc.collection.objects.link(o)
    for p in me.polygons: p.use_smooth = True
    o.shape_key_add(name='Basis'); kp = o.shape_key_add(name='plana')
    for idx, vtx in enumerate(me.vertices):
        x, y, z = vtx.co; th = math.acos(max(-1, min(1, (Z0 + R - z) / R)))
        lon = math.atan2(y, x); d = (lon - c + math.pi) % (2 * math.pi) - math.pi
        thn = math.pi - th                                       # el pétalo se aplasta desde el polo NORTE: la piel queda boca arriba y el albedo, en el reverso
        rr = R * thn; ang = c + (d * math.sin(thn) / thn if thn > 1e-6 else 0)
        kp.data[idx].co = (rr * math.cos(ang), rr * math.sin(ang), Z0 + 0.004)
    kp.value = 0.0; kp.keyframe_insert('value', frame=F(1.6)); kp.value = 1.0; kp.keyframe_insert('value', frame=F(6.2))
    so = o.modifiers.new('grosor', 'SOLIDIFY'); so.thickness = 0.035; so.offset = -1; so.material_offset = 1; so.material_offset_rim = 1   # cara interior y canto: albedo blanco
    o.data.materials.append(mp); o.data.materials.append(albedo); gajos.append(o)
# naranja ENTERA sin costuras hasta que empieza a pelarse (los gajos solo aparecen al abrirse)
bpy.ops.mesh.primitive_uv_sphere_add(segments=128, ring_count=64, radius=R + 0.002, location=(0, 0, Z0 + R)); entera = bpy.context.object; bpy.ops.object.shade_smooth()
entera.data.materials.append(mp)
FC = F(1.6)
for o, vis_antes in [(entera, True)] + [(g_, False) for g_ in gajos]:
    o.hide_render = not vis_antes; o.keyframe_insert('hide_render', frame=FC - 1)
    o.hide_render = vis_antes; o.keyframe_insert('hide_render', frame=FC)
# la naranja entera gira despacio al principio (empty padre)
pa = bpy.data.objects.new('naranja', None); sc.collection.objects.link(pa)
for o in gajos + [entera]: o.parent = pa
K.key(pa, 'rotation_euler', [(1, (0, 0, 0)), (F(1.6), (0, 0, 0.5)), (F(6.2), (0, 0, 0.9)), (F(14), (0, 0, 1.15))])
cam, mira = K.camara((0, -4.2, 1.2), (0, 0, Z0 + 0.8), lente=40)
K.key(cam, 'location', [(1, (0.8, -4.0, 0.9)), (F(6.2), (0.3, -5.8, 4.6)), (F(14), (-0.6, -4.6, 6.6))])
K.key(mira, 'location', [(1, (0, 0, Z0 + 0.8)), (F(6.2), (0, 0, Z0)), (F(14), (0, 0.2, Z0))])
K.cine(sc, cam_foco=[(cam, mira, 3.5)], niebla_fuerza=0.0, glare=0.3, look='AgX - Punchy')
if UNO: sc.frame_set(UNO); sc.render.filepath = os.path.join(OUT, 'p%05d.jpg' % UNO); bpy.ops.render.render(write_still=True)
else:
    sc.render.filepath = os.path.join(OUT, ''); sc.render.use_overwrite = False; sc.frame_step = int(os.environ.get('PASO', 1 if bpy.app.version >= (5, 0, 0) else 2))   # cada 2 fotogramas; el montaje interpola
    bpy.ops.render.render(animation=True)
