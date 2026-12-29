"""E2 · El comando, SIN CUERPOS (Operaciones 29/12): todoterrenos parados ante la clínica genérica, una puerta que se abre bajo la lluvia
y las sombras alargadas de figuras armadas sobre el asfalto mojado (las figuras no se ven en cámara; solo su sombra).
Base: escena E1.  (no es la Clínica Las Américas: sin letrero ni rasgos reales).
Lluvia fina, niebla, asfalto mojado y todoterrenos oscuros sin marca que se paran delante.
Uso: python3 e1_clinica.py PCT SPP SALIDA(.png o carpeta para secuencia) [FRAMES]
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
        if p == 0 and -17.0 < x < -5.0: continue             # E2 v2: muro liso = pantalla de sombras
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
c0 = coches[0]
bpy.ops.object.empty_add(location=(0, 0, 0)); bis = bpy.context.object; bis.parent = c0; bis.location = (0.1, 0.99, 0)   # bisagra
pu = perfil('puerta', [(0.0, 0.55), (0.0, 1.36), (-0.15, 1.95), (-1.25, 1.95), (-1.25, 0.55)], 0.06, pint, 0.02); pu.parent = bis; pu.location = (0, 0.01, 0)
vp = perfil('luna_puerta', [(-0.05, 1.40), (-0.18, 1.90), (-1.18, 1.90), (-1.18, 1.40)], 0.07, luna, 0.01); vp.parent = bis; vp.location = (0, 0.012, 0)
bpy.ops.object.light_add(type='POINT', location=(0, 0, 1.5)); li = bpy.context.object; li.parent = c0; li.location = (-0.6, 0, 1.4); li.data.energy = 25; li.data.color = (1, 0.85, 0.65)
# E2 v2 (29/12): las sombras sobre asfalto mojado no se leían (superficie especular). Ahora se proyectan en el MURO liso de la
# fachada, iluminado bajo por los faros de un coche: siluetas grandes de un grupo armado que camina hacia la entrada. Las figuras
# NO se ven en cámara; solo su sombra.
def hijo(o, padre):
    bpy.context.view_layer.update(); o.parent = padre; o.matrix_parent_inverse = padre.matrix_world.inverted()
def palo(a, b, r, padre):
    a, b = Vector(a), Vector(b); d = b - a
    bpy.ops.mesh.primitive_cylinder_add(vertices=12, radius=r, depth=d.length, location=(a + b) / 2)
    o = bpy.context.object; o.rotation_euler = d.to_track_quat('Z', 'Y').to_euler(); hijo(o, padre); return o
def bola(c, esc, padre):
    bpy.ops.mesh.primitive_uv_sphere_add(radius=1, location=c); o = bpy.context.object; o.scale = esc; hijo(o, padre); return o
def figura(n, fase):
    bpy.ops.object.empty_add(location=(0, 0, 0)); r = bpy.context.object; r.name = n
    partes = []
    piernas = []
    for dy in (-0.11, 0.11):
        bpy.ops.object.empty_add(location=(0, dy, 0.92)); pv = bpy.context.object; hijo(pv, r); piernas.append(pv)
        partes.append(palo((0, dy, 0.92), (0, dy, 0.08), 0.085, pv)); partes.append(bola((0.06, dy, 0.05), (0.14, 0.06, 0.05), pv))
    partes.append(bola((0, 0, 1.22), (0.15, 0.22, 0.33), r))            # torso con chaleco
    partes.append(bola((0, 0, 1.47), (0.14, 0.27, 0.09), r))            # hombros
    partes.append(palo((0, 0, 1.5), (0, 0, 1.6), 0.05, r))              # cuello
    partes.append(bola((0.01, 0, 1.69), (0.12, 0.11, 0.12), r))         # cabeza
    partes.append(bola((0, 0, 1.74), (0.14, 0.13, 0.09), r))            # casco
    partes.append(palo((0.0, -0.26, 1.45), (0.22, -0.12, 1.18), 0.05, r)); partes.append(palo((0.22, -0.12, 1.18), (0.42, -0.02, 1.26), 0.045, r))
    partes.append(palo((0.0, 0.26, 1.45), (0.12, 0.18, 1.2), 0.05, r)); partes.append(palo((0.12, 0.18, 1.2), (0.2, 0.02, 1.2), 0.045, r))
    partes.append(palo((0.05, 0.0, 1.22), (0.85, 0.0, 1.02), 0.03, r))  # fusil largo apuntando abajo
    partes.append(palo((0.3, 0.0, 1.16), (0.32, 0.0, 0.98), 0.03, r))   # cargador
    for o in partes:
        o.visible_camera = False; o.visible_glossy = False; o.visible_diffuse = False; o.visible_transmission = False
    return r, piernas, fase
figs = [figura('f%d' % i, i * 1.3) for i in range(5)]
# faros: foco bajo desde la calle contra el muro (sombras 1,4x más grandes que las figuras)
bpy.ops.object.light_add(type='SPOT', location=(-11.0, -2.2, 1.1)); fl = bpy.context.object
fl.data.energy = 3800; fl.data.spot_size = math.radians(75); fl.data.spot_blend = 0.35; fl.data.shadow_soft_size = 0.08; fl.data.color = (1, 0.96, 0.88)
fl.rotation_euler = (Vector((-11.0, 6.0, 1.8)) - fl.location).to_track_quat('-Z', 'Y').to_euler()
for ob in bpy.data.objects:                       # farolas más tenues para que la sombra tenga contraste
    if ob.type == 'LIGHT' and ob.data.type == 'SPOT' and abs(ob.location.z - 6.75) < 0.01: ob.data.energy = 700
# cámara lateral, a la altura de los ojos, mirando el muro
bpy.ops.object.camera_add(location=(-21.0, -1.2, 1.5)); cam = bpy.context.object; sc.camera = cam; cam.data.lens = 32
def apuntar(c, t): c.rotation_euler = (Vector(t) - c.location).to_track_quat('-Z', 'Y').to_euler()
objetivo = (-10.5, 6.0, 1.9); apuntar(cam, objetivo)
sc.frame_start = 1; sc.frame_end = NF; sc.render.fps = 30
def colocar(fr):
    t = (fr - 1) / 30.0
    for i, (f, piernas, fase) in enumerate(figs):
        x = -14.5 - i * 1.4 + 1.6 * t; y = 3.4 + (i % 2) * 0.5
        f.location = (x, y, 0.03 * abs(math.sin(2 * math.pi * 1.8 * t + fase))); f.keyframe_insert('location', frame=fr)
        ang = math.radians(24) * math.sin(2 * math.pi * 0.9 * t + fase)
        piernas[0].rotation_euler = (0, ang, 0); piernas[1].rotation_euler = (0, -ang, 0)
        for pv in piernas: pv.keyframe_insert('rotation_euler', frame=fr)
if NF > 1:
    bis.rotation_euler = (0, 0, math.radians(62))
    for fr in range(1, NF + 1): colocar(fr)
    cam.location = (-21.0, -1.2, 1.5); apuntar(cam, objetivo); cam.keyframe_insert('location', frame=1); cam.keyframe_insert('rotation_euler', frame=1)
    cam.location = (-20.2, -0.6, 1.5); apuntar(cam, objetivo); cam.keyframe_insert('location', frame=NF); cam.keyframe_insert('rotation_euler', frame=NF)
else:
    bis.rotation_euler = (0, 0, math.radians(62)); colocar(40)
for ob in bpy.data.objects:
    if ob.type == 'LIGHT': ob.visible_camera = False
C.cine(sc, niebla_fuerza=0.0, glare=0.35, umbral=2.0, look='AgX - Medium High Contrast', exposicion=0.0, mblur=True)
cam.data.dof.use_dof = True; cam.data.dof.focus_distance = (Vector(objetivo) - cam.location).length; cam.data.dof.aperture_fstop = 2.0
r = sc.render; r.engine = 'CYCLES'; r.resolution_x = 1920; r.resolution_y = 1080; r.resolution_percentage = PCT
sc.cycles.samples = SPP; sc.cycles.device = 'CPU'; sc.cycles.volume_step_rate = 4.0; sc.cycles.transparent_max_bounces = 16
r.image_settings.file_format = 'PNG'
if NF > 1:
    os.makedirs(OUT, exist_ok=True); r.filepath = os.path.join(OUT, 'f_'); bpy.ops.render.render(animation=True)
else:
    r.filepath = OUT; bpy.ops.render.render(write_still=True)
print('RENDER OK', OUT)
