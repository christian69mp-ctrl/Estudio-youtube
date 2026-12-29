"""Plano 1 (D-087): «Si alguna vez has mirado la pantallita en un vuelo largo…» → ventanilla de avión a ~11.000 m al amanecer:
cielo físico (Nishita, altitud 11 km, sol bajo), mar de nubes y la curvatura de la Tierra al fondo; el marco de la ventanilla y
la pared de cabina en primer plano, desenfocados. Sin logos ni aerolínea. 2,4 s. Uso: blender -b --python p1_ventanilla.py -- salida [frame]"""
import bpy, math, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import comun as K
from mathutils import Vector
arg = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else sys.argv[1:]   # blender -b --python … -- args  |  python3 (pip bpy) … args
OUT = arg[0] if arg else '/tmp/p1/'; UNO = int(arg[1]) if len(arg) > 1 else None
FPS = 25; F = lambda s: int(round(s * FPS)) + 1
sc = K.escena(frames=F(2.4), muestras=int(os.environ.get('MUESTRAS', 28)))
nt = sc.world.node_tree; N = nt.nodes; L = nt.links; bg = N['Background']
sky = N.new('ShaderNodeTexSky'); sky.sky_type = 'NISHITA'; sky.altitude = 11000; sky.sun_elevation = 3.0 * K.D2R; sky.sun_rotation = float(os.environ.get('SOLROT', 14)) * K.D2R
sky.air_density = 1.0; sky.dust_density = 1.6; sky.ozone_density = 1.0
L.new(sky.outputs['Color'], bg.inputs['Color']); bg.inputs['Strength'].default_value = 0.6
sol = bpy.data.lights.new('sol', 'SUN'); sol.energy = 4.0; sol.color = (1.0, 0.78, 0.55); sol.angle = 0.02
so = bpy.data.objects.new('sol', sol); sc.collection.objects.link(so); so.rotation_euler = (math.pi / 2 - 4 * K.D2R, 0, 80 * K.D2R + math.pi / 2)
# Tierra: esfera enorme con mar de nubes (ruido) por debajo; la cámara está en el origen a 11 km sobre ella
RT = 6371000.0; H = 11000.0
bpy.ops.mesh.primitive_uv_sphere_add(segments=256, ring_count=128, radius=RT, location=(0, 0, -RT - H)); tierra = bpy.context.object; bpy.ops.object.shade_smooth()
m = bpy.data.materials.new('nubes'); m.use_nodes = True; Nn = m.node_tree.nodes; Ln = m.node_tree.links; b = Nn['Principled BSDF']
tc = Nn.new('ShaderNodeTexCoord'); mp = Nn.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value = (1 / 9000.0,) * 3
Ln.new(tc.outputs['Object'], mp.inputs['Vector'])
nz = Nn.new('ShaderNodeTexNoise'); nz.inputs['Scale'].default_value = 1.0; nz.inputs['Detail'].default_value = 12; nz.inputs['Roughness'].default_value = 0.62
Ln.new(mp.outputs['Vector'], nz.inputs['Vector'])
cr = Nn.new('ShaderNodeValToRGB'); cr.color_ramp.elements[0].position = 0.45; cr.color_ramp.elements[0].color = (0.01, 0.03, 0.08, 1)
cr.color_ramp.elements[1].position = 0.62; cr.color_ramp.elements[1].color = (0.95, 0.95, 0.97, 1)
Ln.new(nz.outputs['Fac'], cr.inputs['Fac']); Ln.new(cr.outputs['Color'], b.inputs['Base Color']); b.inputs['Roughness'].default_value = 0.9
bp = Nn.new('ShaderNodeBump'); bp.inputs['Strength'].default_value = 0.6; Ln.new(nz.outputs['Fac'], bp.inputs['Height']); Ln.new(bp.outputs['Normal'], b.inputs['Normal'])
tierra.data.materials.append(m)
# cabina: pared de plástico con el hueco redondeado de la ventanilla, y doble cristal
pl = bpy.data.materials.new('plastico'); pl.use_nodes = True; bpl = pl.node_tree.nodes['Principled BSDF']; bpl.inputs['Base Color'].default_value = (0.82, 0.80, 0.76, 1); bpl.inputs['Roughness'].default_value = 0.55
bpy.ops.mesh.primitive_cube_add(size=1, location=(0, 0.42, 0)); pared = bpy.context.object; pared.scale = (1.6, 0.04, 1.4)
bpy.ops.mesh.primitive_cube_add(size=1, location=(0, 0.42, 0)); hueco = bpy.context.object; hueco.scale = (0.26, 0.3, 0.36)
bv = hueco.modifiers.new('b', 'BEVEL'); bv.width = 0.11; bv.segments = 12; bv.limit_method = 'NONE'
bo = pared.modifiers.new('hueco', 'BOOLEAN'); bo.object = hueco; bo.operation = 'DIFFERENCE'; hueco.hide_render = True; hueco.hide_viewport = True
pared.data.materials.append(pl)
bpy.ops.mesh.primitive_cube_add(size=1, location=(0, 0.47, 0)); tunel = bpy.context.object; tunel.scale = (0.3, 0.1, 0.4)
bv2 = tunel.modifiers.new('b', 'BEVEL'); bv2.width = 0.12; bv2.segments = 12; bv2.limit_method = 'NONE'
bpy.ops.mesh.primitive_cube_add(size=1, location=(0, 0.47, 0)); t2 = bpy.context.object; t2.scale = (0.24, 0.3, 0.34)
bv3 = t2.modifiers.new('b', 'BEVEL'); bv3.width = 0.1; bv3.segments = 12; bv3.limit_method = 'NONE'
bo2 = tunel.modifiers.new('h', 'BOOLEAN'); bo2.object = t2; bo2.operation = 'DIFFERENCE'; t2.hide_render = True; t2.hide_viewport = True
tunel.data.materials.append(pl)
cr_ = bpy.data.materials.new('cristal_ventana'); cr_.use_nodes = True; Nc = cr_.node_tree.nodes; Lc = cr_.node_tree.links
tr = Nc.new('ShaderNodeBsdfTransparent'); gl = Nc.new('ShaderNodeBsdfGlossy'); gl.inputs['Roughness'].default_value = 0.05
fr = Nc.new('ShaderNodeFresnel'); fr.inputs['IOR'].default_value = 1.5; mxs = Nc.new('ShaderNodeMixShader')
Lc.new(fr.outputs[0], mxs.inputs[0]); Lc.new(tr.outputs[0], mxs.inputs[1]); Lc.new(gl.outputs[0], mxs.inputs[2]); Lc.new(mxs.outputs[0], Nc['Material Output'].inputs['Surface'])
bpy.ops.mesh.primitive_plane_add(size=1, location=(0, 0.5, 0), rotation=(math.pi / 2, 0, 0)); vi = bpy.context.object; vi.scale = (0.5, 0.7, 1); vi.data.materials.append(cr_)
bpy.ops.object.light_add(type='AREA', location=(-0.4, -0.3, 0.3)); rel = bpy.context.object; rel.data.energy = 6; rel.data.size = 0.8; rel.data.color = (0.9, 0.92, 1.0)
rel.rotation_euler = (Vector((0, 0.42, 0)) - rel.location).to_track_quat('-Z', 'Y').to_euler()
# cámara: desde el asiento, mira por la ventanilla hacia el horizonte (hacia el sol), con un empuje lento
cam, mira = K.camara((-0.05, 0.05, 0.02), (0.8, 40, -1.2), lente=30)
K.key(cam, 'location', [(1, (-0.08, -0.12, 0.03)), (F(2.4), (-0.05, -0.04, 0.01))])
cam.data.clip_start = 0.01; cam.data.clip_end = 1.0e7
foco = bpy.data.objects.new('foco', None); sc.collection.objects.link(foco); foco.location = (0, 3000, -500)
K.cine(sc, cam_foco=[(cam, foco, 2.8)], niebla=(0.78, 0.82, 0.92), niebla_ini=20000, niebla_prof=350000, niebla_fuerza=0.3, glare=0.35, umbral=1.3, exposicion=-0.8, look='AgX - High Contrast')
if UNO: sc.frame_set(UNO); sc.render.filepath = os.path.join(OUT, 'p%05d.jpg' % UNO); bpy.ops.render.render(write_still=True)
else:
    sc.render.filepath = os.path.join(OUT, ''); sc.render.use_overwrite = False; sc.frame_step = int(os.environ.get('PASO', 1 if bpy.app.version >= (5, 0, 0) else 2))
    bpy.ops.render.render(animation=True)
