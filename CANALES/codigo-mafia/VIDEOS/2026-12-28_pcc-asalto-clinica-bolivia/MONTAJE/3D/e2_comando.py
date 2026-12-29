"""E2 v3 · El comando, SIN FIGURAS (Operaciones 29/12, tras descartar sombras): primer plano a ras de suelo de la puerta trasera
de un todoterreno negro que se abre bajo la lluvia; el charco refleja los faros y se enciende la luz de cortesía; detrás, desenfocadas,
se abren otras dos puertas. La tensión la pone el sonido. Base: escena E1 (clínica genérica, sin letreros ni rasgos reales).
Uso: python3 e2_comando.py PCT SPP SALIDA(.png o carpeta para secuencia) [FRAMES]
"""
import bpy, math, random, sys, os, bmesh
from mathutils import Vector
A = sys.argv[1:]
PCT = int(A[0]) if A else 50; SPP = int(A[1]) if len(A) > 1 else 16
OUT = A[2] if len(A) > 2 else 'e2.png'; NF = int(A[3]) if len(A) > 3 else 1
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.abspath(os.path.join(HERE, '../../../../../../ESTUDIO/herramientas/cine3d')))
import cine3d as C
PH = C.PH
random.seed(11)
bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene

def mat(n, col, rough=0.5, metal=0.0, emis=None, es=0.0, coat=0.0, alpha=1.0):
    m = bpy.data.materials.new(n); m.use_nodes = True; b = m.node_tree.nodes['Principled BSDF']
    b.inputs['Base Color'].default_value = (*col, 1); b.inputs['Roughness'].default_value = rough; b.inputs['Metallic'].default_value = metal
    if emis: b.inputs['Emission Color'].default_value = (*emis, 1); b.inputs['Emission Strength'].default_value = es
    if coat: b.inputs['Coat Weight'].default_value = coat; b.inputs['Coat Roughness'].default_value = 0.03
    if alpha < 1: b.inputs['Alpha'].default_value = alpha
    return m
def caja(n, size, loc, m, bev=0.0, rot=(0, 0, 0)):
    bpy.ops.mesh.primitive_cube_add(size=1, location=loc, rotation=rot); o = bpy.context.object; o.name = n
    o.scale = size; bpy.ops.object.transform_apply(scale=True)
    if bev: C.bisel(o, bev, 3)
    o.data.materials.append(m); return o

# ---------- materiales
asf = C.asfalto_mojado('asfalto', 0.25, 0.42)
acera = C.pbr('acera', 'concrete_pavement', 0.45)
fach = C.pbr('fachada', 'concrete_wall_008', 0.35, tinte=(0.85, 0.86, 0.88))
piedra = mat('piedra', (0.5, 0.5, 0.52), 0.6)
vidrio_osc = mat('vidrio_osc', (0.01, 0.012, 0.016), 0.03, coat=1.0)
vent_fria = mat('vent_fria', (0.8, 0.9, 1), 0.4, emis=(0.75, 0.88, 1.0), es=2.2)
vent_calida = mat('vent_calida', (1, 0.85, 0.6), 0.4, emis=(1, 0.82, 0.6), es=1.6)
hall = mat('hall', (0.95, 0.97, 1), 0.4, emis=(0.92, 0.96, 1.0), es=4.0)
marco = mat('marco', (0.08, 0.08, 0.09), 0.35, 0.8)
persiana = mat('persiana', (0.55, 0.55, 0.52), 0.6)
cruz = mat('cruz', (0.1, 0.8, 0.4), 0.3, emis=(0.15, 1.0, 0.45), es=12)
pint = mat('suv', (0.004, 0.004, 0.005), 0.65, 0.0)
pint.node_tree.nodes['Principled BSDF'].inputs['Specular IOR Level'].default_value = 0.15   # negro mate: brillo especular bajo
goma = mat('goma', (0.012, 0.012, 0.012), 0.75); llanta = mat('llanta', (0.03, 0.03, 0.035), 0.35, 0.9)
luna = mat('luna', (0.004, 0.005, 0.006), 0.04, 0.3, coat=1.0)
faro = mat('faro', (1, 1, 1), 0.1, emis=(1, 0.96, 0.9), es=60); piloto = mat('piloto', (0.5, 0, 0), 0.2, emis=(1, 0.03, 0.02), es=30)
lamp = mat('lamp', (0.9, 0.95, 1), 0.3, emis=(0.85, 0.92, 1), es=80)
lluvia_m = mat('lluvia', (0.8, 0.85, 0.9), 0.0, emis=(0.7, 0.8, 0.92), es=0.3, alpha=0.18)

# ---------- calle (eje X) y acera; la clínica mira hacia -Y
caja('asfalto', (160, 16, 0.2), (0, -8, -0.1), asf)
caja('acera', (160, 6, 0.18), (0, 3, 0.09), acera, 0.01)
caja('bordillo', (160, 0.25, 0.2), (0, 0, 0.1), piedra, 0.03)
linea = mat('linea', (0.8, 0.78, 0.68), 0.45)
for x in range(-70, 70, 6): caja('raya', (3.0, 0.14, 0.004), (x, -8, 0.002), linea)

# ---------- clínica genérica: bloque de 4 plantas con muro cortina en la entrada, marquesina y cruz verde genérica (sin nombre)
X0, ANCHO, PROF, ALTO = 0.0, 36.0, 18.0, 15.0
y_fach = 6.0
caja('bloque', (ANCHO, PROF, ALTO), (X0, y_fach + PROF / 2, ALTO / 2), fach, 0.05)
caja('ala', (14, 14, 9), (X0 + ANCHO / 2 + 7, y_fach + 9, 4.5), fach, 0.05)
for p in range(4):
    z = 1.9 + p * 3.5 if p else 1.6
    if p: caja('imposta', (ANCHO + 0.2, 0.3, 0.18), (X0, y_fach - 0.1, 1.0 + p * 3.5), piedra, 0.02)
    for k in range(12):
        x = X0 - ANCHO / 2 + 1.5 + k * 3.0
        if abs(x - X0) < 4.5 and p == 0: continue          # hueco de la entrada
        h = 2.0 if p else 1.6
        on = random.random() < (0.45 if p else 0.6)
        caja('marco_v', (2.2, 0.08, h + 0.18), (x, y_fach - 0.03, z + 0.4), marco, 0.01)
        if on:
            t = random.random(); col = (0.75 + 0.25 * t, 0.85 + 0.05 * t, 1.0 - 0.35 * t)
            vm_ = mat('v', col, 0.4, emis=col, es=random.uniform(0.5, 2.4))
        caja('vidrio', (2.0, 0.06, h), (x, y_fach - 0.06, z + 0.4), vm_ if on else vidrio_osc)
        if random.random() < 0.4:   # persiana a medio bajar
            fr = random.uniform(0.25, 0.7); caja('persiana', (2.0, 0.07, h * fr), (x, y_fach - 0.08, z + 0.4 + h / 2 - h * fr / 2), persiana)
# entrada: muro cortina iluminado + marquesina
caja('hall', (8.0, 0.05, 3.2), (X0, y_fach - 0.05, 1.6), hall)
for i in range(9): caja('montante', (0.08, 0.12, 3.4), (X0 - 4 + i, y_fach - 0.1, 1.7), marco)
caja('marquesina', (11.0, 4.2, 0.35), (X0, y_fach - 2.1, 3.7), mat('marq', (0.85, 0.86, 0.88), 0.35), 0.04)
for sx in (-1, 1): caja('pilar', (0.3, 0.3, 3.6), (X0 + sx * 5.0, y_fach - 3.9, 1.8), marco, 0.02)
for i in range(4):
    bpy.ops.object.light_add(type='SPOT', location=(X0 - 3.6 + i * 2.4, y_fach - 2.2, 3.45), rotation=(0, 0, 0)); l = bpy.context.object
    l.data.energy = 500; l.data.spot_size = math.radians(80); l.data.spot_blend = 0.7; l.data.color = (1, 0.92, 0.8)
bpy.ops.object.light_add(type='AREA', location=(X0, y_fach + 0.6, 1.8), rotation=(math.radians(90), 0, 0)); l = bpy.context.object
l.data.size = 7.5; l.data.energy = 700; l.data.color = (1, 0.93, 0.82)
# ---------- farolas
def farola(x):
    bpy.ops.mesh.primitive_cylinder_add(vertices=20, radius=0.09, depth=7, location=(x, 0.6, 3.5)); bpy.context.object.data.materials.append(marco)
    caja('brazo', (0.08, 1.4, 0.08), (x, -0.1, 6.95), marco); caja('cab', (0.35, 0.6, 0.12), (x, -0.8, 6.88), marco, 0.03)
    caja('bomb', (0.28, 0.5, 0.03), (x, -0.8, 6.8), lamp)
    bpy.ops.object.light_add(type='SPOT', location=(x, -0.8, 6.75)); l = bpy.context.object
    l.data.energy = 2200; l.data.spot_size = math.radians(100); l.data.spot_blend = 0.6; l.data.color = (0.85, 0.9, 1.0); l.data.shadow_soft_size = 0.2
for x in (-22, -6, 12, 28): farola(x)

# ---------- todoterrenos oscuros SIN MARCA (formas genéricas, sin logos ni matrículas legibles)
def perfil(n, pts, ancho, m, bev=0.06, sub=2):
    """Sólido por extrusión de un perfil lateral (x, z) a lo ancho (eje Y), con bisel y subdivisión: carrocería con forma real."""
    me = bpy.data.meshes.new(n); bm = bmesh.new()
    f0 = [bm.verts.new((x, -ancho / 2, z)) for x, z in pts]; f1 = [bm.verts.new((x, ancho / 2, z)) for x, z in pts]
    bm.faces.new(f0[::-1]); bm.faces.new(f1)
    for i in range(len(pts)):
        j = (i + 1) % len(pts); bm.faces.new((f0[i], f0[j], f1[j], f1[i]))
    bm.normal_update(); bm.to_mesh(me); bm.free()
    o = bpy.data.objects.new(n, me); sc.collection.objects.link(o); o.data.materials.append(m)
    bv = o.modifiers.new('bv', 'BEVEL'); bv.width = bev; bv.segments = 3; bv.limit_method = 'ANGLE'
    ss = o.modifiers.new('ss', 'SUBSURF'); ss.levels = 1; ss.render_levels = sub
    for poly in o.data.polygons: poly.use_smooth = True
    return o
def suv(loc, rotz=0.0, frenando=True):
    bpy.ops.object.empty_add(location=loc, rotation=(0, 0, rotz)); r = bpy.context.object
    # carrocería: morro, capó, parabrisas inclinado, techo largo, portón casi vertical
    cuerpo = [(2.42, 0.50), (2.50, 1.08), (2.32, 1.26), (1.15, 1.36), (0.55, 2.02), (-1.85, 2.06), (-2.30, 1.94), (-2.42, 1.18), (-2.40, 0.50)]
    o = perfil('carroceria', cuerpo, 1.92, pint, 0.08); o.parent = r
    # lunas: mismo perfil algo menor, un poco más ancho (sobresale del costado = cristal oscuro)
    vid = [(0.50, 1.39), (0.62, 1.94), (-1.80, 1.98), (-2.20, 1.88), (-2.25, 1.41)]
    g = perfil('lunas', vid, 1.95, luna, 0.03); g.parent = r
    # pasos de rueda oscuros y parachoques
    for sx in (-1.55, 1.55):
        for sy in (-0.93, 0.93):
            bpy.ops.mesh.primitive_torus_add(major_radius=0.36, minor_radius=0.15, location=(sx, sy, 0.52), rotation=(math.radians(90), 0, 0))
            t = bpy.context.object; t.scale = (1, 1, 1.3); bpy.ops.object.shade_smooth(); t.data.materials.append(goma); t.parent = r
            bpy.ops.mesh.primitive_cylinder_add(vertices=32, radius=0.27, depth=0.16, location=(sx, sy * 1.03, 0.52), rotation=(math.radians(90), 0, 0))
            w = bpy.context.object; w.data.materials.append(llanta); w.parent = r
    pc = caja('paragolpes', (0.25, 1.96, 0.3), (2.40, 0, 0.62), goma, 0.06); pc.parent = r
    pt = caja('paragolpes_t', (0.25, 1.96, 0.3), (-2.40, 0, 0.62), goma, 0.06); pt.parent = r
    for sy in (-0.68, 0.68):
        f = caja('faro', (0.06, 0.42, 0.12), (2.49, sy, 1.12), faro, 0.02); f.parent = r
        p = caja('piloto', (0.06, 0.22, 0.30), (-2.43, sy * 1.1, 1.38), piloto, 0.02); p.parent = r
        bpy.ops.object.light_add(type='SPOT', location=(2.6, sy, 1.12), rotation=(0, math.radians(95), 0)); l = bpy.context.object
        l.data.energy = 500; l.data.spot_size = math.radians(40); l.data.spot_blend = 0.5; l.data.color = (1, 0.96, 0.9); l.parent = r
    return r
coches = [suv((24, -4.2, 0), math.pi), suv((32, -4.2, 0), math.pi), suv((40, -4.2, 0), math.pi)]
destinos = [(-9.0, -3.6), (-1.5, -3.7), (6.0, -3.8)]   # se paran delante de la entrada

# ---------- lluvia (gotas instanciadas)
bpy.ops.mesh.primitive_cylinder_add(vertices=6, radius=0.003, depth=0.3, location=(0, 0, -50)); gota = bpy.context.object; gota.data.materials.append(lluvia_m)
gota.rotation_euler = (math.radians(6), 0, 0)
me = bpy.data.meshes.new('lluvia_pts'); bm = bmesh.new()
for _ in range(6000): bm.verts.new((random.uniform(-40, 30), random.uniform(-20, 6), random.uniform(0, 14)))
bm.to_mesh(me); bm.free(); pts = bpy.data.objects.new('lluvia', me); sc.collection.objects.link(pts)
gota.parent = pts; gota.location = (0, 0, 0); pts.instance_type = 'VERTS'; gota.visible_shadow = False; gota.visible_diffuse = False

# ---------- cielo nocturno y niebla volumétrica local
w = bpy.data.worlds.new('noche'); sc.world = w; w.use_nodes = True; N = w.node_tree.nodes
env = N.new('ShaderNodeTexEnvironment'); env.image = bpy.data.images.load(PH + 'satara_night_2k.hdr')
w.node_tree.links.new(env.outputs['Color'], N['Background'].inputs['Color']); N['Background'].inputs['Strength'].default_value = 0.12
v = caja('niebla', (90, 40, 18), (-5, -5, 9), mat('tmp', (1, 1, 1)))
vm = bpy.data.materials.new('niebla_m'); vm.use_nodes = True; vn = vm.node_tree.nodes; vn.remove(vn['Principled BSDF'])
pv = vn.new('ShaderNodeVolumePrincipled'); pv.inputs['Density'].default_value = 0.0025; pv.inputs['Color'].default_value = (0.75, 0.82, 0.95, 1); pv.inputs['Anisotropy'].default_value = 0.5
vm.node_tree.links.new(pv.outputs[0], vn['Material Output'].inputs['Volume']); v.data.materials[0] = vm


# ---------- coches ya parados delante de la entrada
for c, (x, y) in zip(coches, destinos): c.location = (x, y, 0)
# puerta trasera izquierda del primer coche (lado de cámara, -Y) que se abre
def puerta(c):
    """Puerta trasera (lado calle) con bisagra delantera y luz de cortesía interior."""
    bpy.ops.object.empty_add(location=(0, 0, 0)); bis = bpy.context.object; bis.parent = c; bis.location = (0.1, 0.99, 0)
    pu = perfil('puerta', [(0.0, 0.55), (0.0, 1.36), (-0.15, 1.95), (-1.25, 1.95), (-1.25, 0.55)], 0.06, pint, 0.02); pu.parent = bis; pu.location = (0, 0.01, 0)
    vp = perfil('luna_puerta', [(-0.05, 1.40), (-0.18, 1.90), (-1.18, 1.90), (-1.18, 1.40)], 0.07, luna, 0.01); vp.parent = bis; vp.location = (0, 0.012, 0)
    bpy.ops.object.light_add(type='POINT', location=(0, 0, 1.5)); li = bpy.context.object; li.parent = c; li.location = (-0.6, 1.12, 1.35)
    li.data.energy = 0.0; li.data.color = (1, 0.82, 0.6); li.data.shadow_soft_size = 0.15
    # hueco de la puerta: habitáculo iluminado (panel emisivo cálido, tapado por la puerta mientras está cerrada)
    bpy.ops.mesh.primitive_plane_add(size=1, location=(0, 0, 0), rotation=(math.radians(90), 0, 0)); hp = bpy.context.object
    hp.scale = (1.15, 1.2, 1); bpy.ops.object.transform_apply(scale=True); hp.parent = c; hp.location = (-0.6, 1.0, 1.2)
    hm = bpy.data.materials.new('habitaculo'); hm.use_nodes = True; hb = hm.node_tree.nodes['Principled BSDF']
    hb.inputs['Base Color'].default_value = (0.05, 0.04, 0.035, 1); hb.inputs['Emission Color'].default_value = (1, 0.75, 0.5, 1)
    hb.inputs['Emission Strength'].default_value = 0.6; hp.data.materials.append(hm)
    nt_ = hm.node_tree; gt = nt_.nodes.new('ShaderNodeTexGradient'); gt.gradient_type = 'QUADRATIC_SPHERE'; tc_ = nt_.nodes.new('ShaderNodeTexCoord')
    mp = nt_.nodes.new('ShaderNodeMapping'); mp.inputs['Location'].default_value = (0.1, -0.45, 0); mp.inputs['Scale'].default_value = (0.9, 0.9, 1)
    nt_.links.new(tc_.outputs['Object'], mp.inputs['Vector']); nt_.links.new(mp.outputs['Vector'], gt.inputs['Vector'])
    mx = nt_.nodes.new('ShaderNodeMath'); mx.operation = 'MULTIPLY'; mx.inputs[1].default_value = 0.35
    nt_.links.new(gt.outputs['Fac'], mx.inputs[0]); nt_.links.new(mx.outputs[0], hb.inputs['Emission Strength'])   # luz de techo que cae
    asiento = mat('asiento', (0.02, 0.02, 0.02), 0.7)
    for (sx, sz, w_, h_) in ((-0.55, 1.05, 0.62, 0.55), (-0.62, 0.78, 0.75, 0.16)):
        a_ = caja('asiento', (w_, 0.04, h_), (0, 0, 0), asiento, 0.05, rot=(0, 0, 0)); a_.parent = c; a_.location = (sx, 1.03, sz)
    return bis, li
puertas = [puerta(c) for c in coches]
# cámara a ras de charco junto a la rueda trasera del primer coche, mirando a lo largo de la fila hacia la entrada
bpy.ops.object.camera_add(location=(4.3, -7.4, 0.38)); cam = bpy.context.object; sc.camera = cam; cam.data.lens = 50
def apuntar(c, t): c.rotation_euler = (Vector(t) - c.location).to_track_quat('-Z', 'Y').to_euler()
objetivo = (-1.6, -4.5, 0.95); apuntar(cam, objetivo)
sc.frame_start = 1; sc.frame_end = NF; sc.render.fps = 30
def abrir(bis, li, f0, dur, ang):
    bis.rotation_euler = (0, 0, 0); bis.keyframe_insert('rotation_euler', frame=f0)
    bis.rotation_euler = (0, 0, -math.radians(ang * 0.8)); bis.keyframe_insert('rotation_euler', frame=f0 + int(dur * 0.55))
    bis.rotation_euler = (0, 0, -math.radians(ang)); bis.keyframe_insert('rotation_euler', frame=f0 + dur)
    li.data.energy = 0.0; li.data.keyframe_insert('energy', frame=f0 + 1)
    li.data.energy = 30.0; li.data.keyframe_insert('energy', frame=f0 + 4)
if NF > 1:
    abrir(*puertas[1], 8, 26, 64); abrir(*puertas[0], 20, 22, 58); abrir(*puertas[2], 30, 22, 60)
    cam.location = (4.3, -7.4, 0.38); apuntar(cam, objetivo); cam.keyframe_insert('location', frame=1); cam.keyframe_insert('rotation_euler', frame=1)
    cam.location = (3.9, -7.2, 0.4); apuntar(cam, objetivo); cam.keyframe_insert('location', frame=NF); cam.keyframe_insert('rotation_euler', frame=NF)
else:
    for (bis, li), g in zip(puertas, (50, 60, 30)): bis.rotation_euler = (0, 0, -math.radians(g)); li.data.energy = 30.0
for ob in bpy.data.objects:
    if ob.type == 'LIGHT': ob.visible_camera = False
C.cine(sc, niebla_fuerza=0.0, glare=0.35, umbral=2.0, look='AgX - Medium High Contrast', exposicion=0.0, mblur=True)
cam.data.dof.use_dof = True; cam.data.dof.focus_distance = (Vector((-0.9, -4.8, 1.1)) - cam.location).length; cam.data.dof.aperture_fstop = 1.4
r = sc.render; r.engine = 'CYCLES'; r.resolution_x = 1920; r.resolution_y = 1080; r.resolution_percentage = PCT
sc.cycles.samples = SPP; sc.cycles.device = 'CPU'; sc.cycles.volume_step_rate = 4.0; sc.cycles.transparent_max_bounces = 16
r.image_settings.file_format = 'PNG'
if NF > 1:
    os.makedirs(OUT, exist_ok=True); r.filepath = os.path.join(OUT, 'f_'); bpy.ops.render.render(animation=True)
else:
    r.filepath = OUT; bpy.ops.render.render(write_still=True)
print('RENDER OK', OUT)
