"""#0 · Jersey de punto crudo extendido dentro de una bolsa de pruebas de plástico fino, sobre mesa de acero (RECREACIÓN; vista de foto de pruebas).
v3 (tras la hoja 3D v2): malla de tela hecha a mano en numpy (borde ajustado a la silueta, volumen de tela, pliegues y una manga doblada),
punto de jersey procedural (uves) con canalé en cintura, puños y tira del cuello; bolsa fina que cae sobre el jersey con arrugas,
brillos irregulares, soldadura, cierre de tira y etiqueta impresa pegada encima.
Uso: python3 p00_jersey_bolsa.py -- salida.png [previa|mini|minip|macro]"""
import bpy, bmesh, math, sys, os
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import hp3d_base as B
args = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else ['p00.png']
modo = args[1] if len(args) > 1 else ''
MINI = modo.startswith('mini')
GENERAL = not MINI and modo != 'macro'      # plano general: punto 1,5× (sin muaré al reducir) y haz media exposición más bajo
AQUI = os.path.dirname(os.path.abspath(__file__))
sc = B.limpiar(); C = B.C
B.mundo_oscuro(sc, (0.004, 0.0035, 0.003), 1.0)
rng = np.random.default_rng(11)

def caja(nombre, loc, dim, mat, bev=0.0, seg=4, rot=(0, 0, 0)):
    bpy.ops.mesh.primitive_cube_add(size=1, location=loc, rotation=rot); o = bpy.context.object; o.name = nombre; o.scale = dim
    bpy.ops.object.transform_apply(scale=True)
    if bev: m = o.modifiers.new('bev', 'BEVEL'); m.width = bev; m.segments = seg
    o.data.materials.append(mat); return o

acero = C.metal_cepillado('acero', (0.50, 0.50, 0.51), rough=0.42, aniso=0.5)
caja('mesa', (0, 0, -0.02), (3.0, 2.0, 0.04), acero, 0.004)

# ---------------------------------------------------------------- silueta del jersey (m, vista cenital; el cuello lejos de la cámara)
SIL = [(-0.075, 0.285), (-0.05, 0.257), (0.0, 0.247), (0.05, 0.257), (0.075, 0.285),                     # escote
       (0.19, 0.272), (0.31, 0.215), (0.40, 0.12), (0.43, 0.01), (0.415, -0.11), (0.39, -0.225),            # manga derecha, doblada hacia abajo
       (0.285, -0.235), (0.295, -0.11), (0.30, -0.01), (0.285, 0.06), (0.252, 0.11),                       # puño y cara interior del antebrazo
       (0.249, 0.0), (0.253, -0.24), (0.236, -0.314), (0.0, -0.319), (-0.236, -0.314), (-0.253, -0.24),   # costado y cintura
       (-0.249, 0.0), (-0.252, 0.11), (-0.33, 0.03), (-0.42, -0.07), (-0.47, -0.15),                       # manga izquierda, extendida
       (-0.555, -0.085), (-0.50, 0.0), (-0.41, 0.11), (-0.31, 0.215), (-0.19, 0.272)]
SIL = np.array(SIL)
SEG = np.stack([SIL, np.roll(SIL, -1, 0)], 1)                  # aristas (a, b)
CANALE = [((0.39, -0.225), (0.285, -0.235)), ((-0.47, -0.15), (-0.555, -0.085)), ((0.236, -0.314), (-0.236, -0.314))]
ESCOTE = SIL[:5]

def dentro(px, py):
    x0, y0 = SEG[:, 0, 0], SEG[:, 0, 1]; x1, y1 = SEG[:, 1, 0], SEG[:, 1, 1]
    c = ((y0[None] > py[:, None]) != (y1[None] > py[:, None])) & (px[:, None] < (x1 - x0)[None] * (py[:, None] - y0[None]) / ((y1 - y0)[None] + 1e-12) + x0[None])
    return (c.sum(1) % 2) == 1
def dist_seg(px, py, segs):
    a = segs[:, 0][None]; b = segs[:, 1][None]; p = np.stack([px, py], 1)[:, None]
    ab = b - a; t = np.clip(((p - a) * ab).sum(-1) / ((ab * ab).sum(-1) + 1e-12), 0, 1)
    q = a + t[..., None] * ab; dd = np.sqrt(((p - q) ** 2).sum(-1)); i = dd.argmin(1)
    return dd[np.arange(len(px)), i], q[np.arange(len(px)), i]
def suave(e0, e1, x):
    t = np.clip((x - e0) / (e1 - e0), 0, 1); return t * t * (3 - 2 * t)

# ---------------------------------------------------------------- malla de tela
paso = 0.003
xs = np.arange(SIL[:, 0].min() - paso, SIL[:, 0].max() + paso, paso); ys = np.arange(SIL[:, 1].min() - paso, SIL[:, 1].max() + paso, paso)
GX, GY = np.meshgrid(xs, ys); gx, gy = GX.ravel(), GY.ravel(); dent = dentro(gx, gy).reshape(GX.shape)
bm = bmesh.new(); idx = -np.ones(GX.shape, int); vs = []
for j in range(GX.shape[0]):
    for i in range(GX.shape[1]):
        if dent[j, i]: idx[j, i] = len(vs); vs.append(bm.verts.new((GX[j, i], GY[j, i], 0.0)))
for j in range(GX.shape[0] - 1):
    for i in range(GX.shape[1] - 1):
        q = idx[j, i], idx[j, i + 1], idx[j + 1, i + 1], idx[j + 1, i]
        if min(q) >= 0: bm.faces.new([vs[k] for k in q])
bmesh.ops.delete(bm, geom=[v for v in bm.verts if not v.link_faces], context='VERTS')
bm.verts.ensure_lookup_table()
borde = [v for v in bm.verts if v.is_boundary]                                  # el borde dentado se lleva a la silueta exacta
bx = np.array([v.co.x for v in borde]); by = np.array([v.co.y for v in borde]); _, q = dist_seg(bx, by, SEG)
for v, (qx, qy) in zip(borde, q): v.co.x, v.co.y = qx, qy
for _ in range(2): bmesh.ops.smooth_vert(bm, verts=borde, factor=0.5, use_axis_x=True, use_axis_y=True)
P = np.array([v.co[:] for v in bm.verts]); px, py = P[:, 0], P[:, 1]
d_borde, _ = dist_seg(px, py, SEG)
alto = 0.003 + 0.024 * suave(0.0, 0.085, d_borde) ** 0.55                      # dos capas de punto con volumen, que bajan al borde
# pliegues largos y suaves + manga doblada (cresta en el codo)
pl = np.zeros_like(px)
for (ax, ay, ang, an, h) in ((0.02, 0.05, 0.4, 0.016, 0.0045), (-0.12, -0.12, -0.9, 0.012, 0.0035), (0.10, -0.20, 1.2, 0.010, 0.003),
                             (-0.40, 0.0, -0.75, 0.012, 0.004), (0.15, 0.17, -0.3, 0.012, 0.003), (-0.05, 0.20, 0.15, 0.02, -0.003)):
    nx, ny = -math.sin(ang), math.cos(ang); dl = (px - ax) * nx + (py - ay) * ny; pl += h * np.exp(-(dl / an) ** 2)
codo = np.exp(-(((px - 0.42) / 0.035) ** 2 + ((py - 0.03) / 0.05) ** 2)); pl += 0.006 * codo
X = P[:, :2] * 37.0; ruido = (np.sin(X[:, 0] * 1.3 + np.sin(X[:, 1] * 0.7)) * np.cos(X[:, 1] * 1.1 + np.sin(X[:, 0] * 0.6))) * 0.0018
ruido += (np.sin(X[:, 0] * 3.1 + 1.7) * np.sin(X[:, 1] * 2.7 + 0.4)) * 0.0007
z = alto + (pl + ruido) * suave(0.005, 0.04, d_borde)
# cuello: la espalda se ve por dentro, algo más baja, detrás de la tira
d_esc, _ = dist_seg(px, py, np.stack([ESCOTE[:-1], ESCOTE[1:]], 1))
z -= 0.004 * suave(0.03, 0.0, d_esc) * (py > 0.20)
for v, zz in zip(bm.verts, z): v.co.z = zz
# máscara de canalé (cintura, puños, tira del cuello) como atributo de color
rib = np.zeros_like(px)
for a_, b_ in CANALE:
    dc, _ = dist_seg(px, py, np.array([[a_, b_]])); rib = np.maximum(rib, suave(0.052, 0.046, dc))
rib = np.maximum(rib, suave(0.024, 0.020, d_esc) * (py > 0.22))
ext = bmesh.ops.extrude_edge_only(bm, edges=[e for e in bm.edges if e.is_boundary])     # faldón hasta la mesa
for v in [g for g in ext['geom'] if isinstance(g, bmesh.types.BMVert)]: v.co.z = 0.0
me = bpy.data.meshes.new('jersey'); bm.to_mesh(me); bm.free()
at = me.color_attributes.new('canale', 'FLOAT_COLOR', 'POINT'); n0 = len(rib)
for k in range(len(me.vertices)):
    r_ = rib[k] if k < n0 else 0.0; at.data[k].color = (r_, r_, r_, 1)
jer = bpy.data.objects.new('jersey', me); bpy.context.collection.objects.link(jer); B.suavizar(jer)
jer.modifiers.new('sub', 'SUBSURF').levels = 1

# ---------------------------------------------------------------- material de punto (uves) con canalé
def mat_punto():
    m = bpy.data.materials.new('punto'); m.use_nodes = True; N = m.node_tree.nodes; L = m.node_tree.links; b = N['Principled BSDF']
    def nodo(t, **kw):
        n = N.new(t)
        for k_, v_ in kw.items(): setattr(n, k_, v_)
        return n
    def mat_(op, a, bb=None, c=None):
        n = nodo('ShaderNodeMath', operation=op)
        for i_, val in enumerate((a, bb, c)):
            if val is None: continue
            if isinstance(val, (int, float)): n.inputs[i_].default_value = val
            else: L.new(val, n.inputs[i_])
        return n.outputs[0]
    tc = nodo('ShaderNodeTexCoord'); sx = nodo('ShaderNodeSeparateXYZ'); L.new(tc.outputs['Object'], sx.inputs[0])
    xx, yy = sx.outputs['X'], sx.outputs['Y']
    EP = 1.5 if GENERAL else 1.0
    u = mat_('MULTIPLY', xx, 1 / (0.0048 * EP)); v = mat_('MULTIPLY', yy, 1 / (0.0042 * EP))
    fu = mat_('FRACT', u); a = mat_('MULTIPLY', mat_('ABSOLUTE', mat_('SUBTRACT', fu, 0.5)), 2.0)
    chev = mat_('FRACT', mat_('ADD', v, mat_('MULTIPLY', a, 0.55)))
    pierna = mat_('SINE', mat_('MULTIPLY', chev, math.pi))
    col = mat_('SUBTRACT', 1.0, mat_('POWER', a, 4.0))
    h_punto = mat_('MULTIPLY', pierna, col)
    h_rib = mat_('MULTIPLY', mat_('ABSOLUTE', mat_('SINE', mat_('MULTIPLY', xx, math.pi / (0.0042 * EP)))), mat_('ADD', 0.75, mat_('MULTIPLY', pierna, 0.25)))
    atr = nodo('ShaderNodeAttribute'); atr.attribute_name = 'canale'
    mx = nodo('ShaderNodeMix', data_type='FLOAT'); L.new(atr.outputs['Fac'], mx.inputs['Factor']); L.new(h_punto, mx.inputs['A']); L.new(h_rib, mx.inputs['B'])
    no = nodo('ShaderNodeTexNoise'); no.inputs['Scale'].default_value = 900; no.inputs['Detail'].default_value = 4; L.new(tc.outputs['Object'], no.inputs['Vector'])
    alt = mat_('ADD', mx.outputs['Result'], mat_('MULTIPLY', no.outputs['Fac'], 0.35))
    bu = nodo('ShaderNodeBump'); bu.inputs['Strength'].default_value = 1.0; bu.inputs['Distance'].default_value = 0.0025
    L.new(alt, bu.inputs['Height']); L.new(bu.outputs['Normal'], b.inputs['Normal'])
    no2 = nodo('ShaderNodeTexNoise'); no2.inputs['Scale'].default_value = 14; L.new(tc.outputs['Object'], no2.inputs['Vector'])
    cr = nodo('ShaderNodeMix', data_type='RGBA'); cr.inputs['A'].default_value = (0.30, 0.24, 0.17, 1); cr.inputs['B'].default_value = (0.62, 0.53, 0.40, 1)
    f_ = mat_('ADD', mat_('MULTIPLY', alt, 0.75), mat_('MULTIPLY', no2.outputs['Fac'], 0.25)); L.new(f_, cr.inputs['Factor'])
    cr2 = nodo('ShaderNodeMix', data_type='RGBA'); L.new(atr.outputs['Fac'], cr2.inputs['Factor']); L.new(cr.outputs['Result'], cr2.inputs['A'])
    cr2.inputs['B'].default_value = (0.42, 0.35, 0.26, 1); L.new(cr.outputs['Result'], cr2.inputs['B']) if False else None
    L.new(cr2.outputs['Result'], b.inputs['Base Color'])
    b.inputs['Roughness'].default_value = 0.92; b.inputs['Sheen Weight'].default_value = 0.6; b.inputs['Sheen Roughness'].default_value = 0.4
    b.inputs['Sheen Tint'].default_value = (1.0, 0.95, 0.88, 1)
    return m
jer.data.materials.append(mat_punto())

# ---------------------------------------------------------------- bolsa: lámina fina que cae sobre el jersey
BX0, BX1, BY0, BY1 = -0.62, 0.50, -0.39, 0.40
pb = 0.004; bxs = np.arange(BX0, BX1 + 1e-6, pb); bys = np.arange(BY0, BY1 + 1e-6, pb); BGX, BGY = np.meshgrid(bxs, bys)
qx, qy = BGX.ravel(), BGY.ravel(); din = dentro(qx, qy); db, _ = dist_seg(qx, qy, SEG)
zj = np.where(din, 0.003 + 0.024 * suave(0.0, 0.085, db) ** 0.55 + 0.005, 0.0016).reshape(BGX.shape)
def desenfoca(a, r, n=3):
    for _ in range(n):
        for ax in (0, 1):
            c = np.cumsum(np.pad(a, [(r + 1, r) if k == ax else (0, 0) for k in (0, 1)], mode='edge'), axis=ax)
            a = (np.take(c, range(2 * r + 1, c.shape[ax]), axis=ax) - np.take(c, range(0, c.shape[ax] - 2 * r - 1), axis=ax)) / (2 * r + 1)
    return a
zb = np.maximum(desenfoca(zj, 4), zj * 0.92)                                     # el plástico tensa: no copia cada pliegue
semillas = np.c_[rng.uniform(BX0, BX1, 90), rng.uniform(BY0, BY1, 90)]
dd = np.sqrt((qx[:, None] - semillas[None, :, 0]) ** 2 + (qy[:, None] - semillas[None, :, 1]) ** 2); dd.sort(1)
arruga = np.exp(-(dd[:, 1] - dd[:, 0]) / 0.006).reshape(BGX.shape)               # aristas de arruga (Voronoi F2-F1)
ond = (np.sin(BGX * 61 + np.sin(BGY * 23) * 2) * np.sin(BGY * 47 + np.cos(BGX * 31))).reshape(BGX.shape)
d_ext = np.minimum.reduce([BGX - BX0, BX1 - BGX, BGY - BY0, BY1 - BGY])
sello = suave(0.026, 0.020, d_ext)                                                # soldadura plana en los cuatro lados
zb = zb + (0.0022 * arruga + 0.0009 * ond) * (1 - sello)
zb = np.where(sello > 0.5, 0.0019, zb)
bpy.ops.mesh.primitive_grid_add(x_subdivisions=len(bxs) - 1, y_subdivisions=len(bys) - 1, size=1)
bolsa = bpy.context.object; bolsa.name = 'bolsa'; mb = bolsa.data
co = np.zeros(len(mb.vertices) * 3); mb.vertices.foreach_get('co', co); co = co.reshape(-1, 3)
ii = np.clip(np.round((co[:, 0] + 0.5) * (len(bxs) - 1)).astype(int), 0, len(bxs) - 1); jj = np.clip(np.round((co[:, 1] + 0.5) * (len(bys) - 1)).astype(int), 0, len(bys) - 1)
co[:, 0] = bxs[ii]; co[:, 1] = bys[jj]; co[:, 2] = zb[jj, ii]; mb.vertices.foreach_set('co', co.ravel()); mb.update()
sa = mb.color_attributes.new('sello', 'FLOAT_COLOR', 'POINT')
for k in range(len(mb.vertices)): s_ = sello[jj[k], ii[k]]; sa.data[k].color = (s_, s_, s_, 1)
B.suavizar(bolsa)
def mat_plastico():
    m = bpy.data.materials.new('plastico'); m.use_nodes = True; N = m.node_tree.nodes; L = m.node_tree.links; N.clear()
    out = N.new('ShaderNodeOutputMaterial'); tr = N.new('ShaderNodeBsdfTransparent'); gl = N.new('ShaderNodeBsdfGlossy'); df = N.new('ShaderNodeBsdfDiffuse')
    lw = N.new('ShaderNodeLayerWeight'); lw.inputs['Blend'].default_value = 0.22
    no = N.new('ShaderNodeTexNoise'); no.inputs['Scale'].default_value = 18; no.inputs['Detail'].default_value = 6
    rmp = N.new('ShaderNodeMapRange'); rmp.inputs['To Min'].default_value = 0.02; rmp.inputs['To Max'].default_value = 0.22
    L.new(no.outputs['Fac'], rmp.inputs['Value']); L.new(rmp.outputs['Result'], gl.inputs['Roughness'])
    at_ = N.new('ShaderNodeAttribute'); at_.attribute_name = 'sello'
    df.inputs['Color'].default_value = (0.92, 0.93, 0.94, 1)
    m1 = N.new('ShaderNodeMixShader'); L.new(lw.outputs['Fresnel'], m1.inputs['Fac']); L.new(tr.outputs[0], m1.inputs[1]); L.new(gl.outputs[0], m1.inputs[2])
    hz = N.new('ShaderNodeMath'); hz.operation = 'MULTIPLY_ADD'; L.new(at_.outputs['Fac'], hz.inputs[0]); hz.inputs[1].default_value = 0.10; hz.inputs[2].default_value = 0.02
    m2 = N.new('ShaderNodeMixShader'); L.new(hz.outputs[0], m2.inputs['Fac']); L.new(m1.outputs[0], m2.inputs[1]); L.new(df.outputs[0], m2.inputs[2])
    L.new(m2.outputs[0], out.inputs['Surface']); return m
bolsa.data.materials.append(mat_plastico())
def z_bolsa(x, y):
    i_ = int(round((x - BX0) / pb)); j_ = int(round((y - BY0) / pb)); return zb[min(max(j_, 0), len(bys) - 1), min(max(i_, 0), len(bxs) - 1)]
# cierre de tira (zip) en el borde superior, sobre la soldadura
for nm, dy, col_ in (('cierre_r', 0.0, (0.55, 0.10, 0.08)), ('cierre_b', -0.011, (0.86, 0.86, 0.84))):
    caja(nm, ((BX0 + BX1) / 2, BY1 - 0.045 + dy, 0.0026), (BX1 - BX0 - 0.01, 0.007, 0.0016), B.mat_simple(nm, col_, rough=0.35), 0.0006, 2)
# etiqueta impresa pegada encima (zona plana de la bolsa, abajo a la izquierda)
ex, ey = -0.43, -0.29
bpy.ops.mesh.primitive_plane_add(size=1, location=(ex, ey, z_bolsa(ex, ey) + 0.0009), rotation=(0, 0, math.radians(4)))
eti = bpy.context.object; eti.scale = (0.17, 0.085, 1); eti.data.materials.append(B.mat_imagen('etiqueta_prueba', os.path.join(AQUI, 'tex_etiqueta_prueba.png'), rough=0.55))
# cinta de precinto lacre en la esquina superior derecha, pegada a la lámina
bpy.ops.mesh.primitive_plane_add(size=1, location=(0.36, 0.27, 0.03), rotation=(0, 0, math.radians(-34)))
cin = bpy.context.object; cin.scale = (0.20, 0.045, 1); bpy.ops.object.transform_apply(scale=True)
sd = cin.modifiers.new('sd', 'SUBSURF'); sd.levels = 4; sd.subdivision_type = 'SIMPLE'
sw = cin.modifiers.new('sw', 'SHRINKWRAP'); sw.target = bolsa; sw.offset = 0.0008; sw.wrap_method = 'PROJECT'; sw.use_negative_direction = True; sw.use_project_z = True
cin.data.materials.append(B.mat_simple('lacre', (0.24, 0.014, 0.012), rough=0.42))

# ---------------------------------------------------------------- luz y cámara (tungsteno + caja de luz para los brillos del plástico)
B.luz_foco('cenital', (0.0, -0.10, 1.9), (math.radians(4), 0, 0), (330 * 0.707 if GENERAL else 330) if not MINI else 400, color=(1.0, 0.86, 0.68),
           cono=0.5 if not MINI else 0.62, blend=0.8 if not MINI else 0.95)
if not MINI:
    B.luz_area('recorte', (1.2, 1.0, 0.45), (math.radians(72), 0, math.radians(130)), 45, color=(1.0, 0.70, 0.42), tam=0.8)
B.luz_area('reflejo', (-0.30, 1.35, 1.30), (math.radians(-47), 0, math.radians(193)), 90 if not MINI else 40, color=(1.0, 0.93, 0.84), tam=1.2)
B.luz_area('relleno', (-1.3, -1.0, 0.8), (math.radians(60), 0, math.radians(-55)), 6, color=(1.0, 0.85, 0.7), tam=1.6)
if MINI:     # miniatura A: jersey en la mitad izquierda; mitad derecha oscura y limpia para el texto
    cam, mira = B.camara((0.58, -1.30, 1.40), (0.38, 0.03, 0.03), lente=35)
    B.acabado(sc, cam, foco=jer, exposicion=-0.6, fstop=5.6, muestras=160 if modo == 'mini' else 48, res=(1280, 720) if modo == 'mini' else (640, 360))
elif modo == 'macro':
    cam, mira = B.camara((-0.02, -0.52, 0.26), (-0.06, -0.27, 0.025), lente=60)
    B.acabado(sc, cam, foco=mira, exposicion=-0.6, fstop=4.0, muestras=48, res=(640, 360))
else:
    cam, mira = B.camara((0.28, -1.30, 1.25), (-0.03, 0.0, 0.03), lente=48)
    B.acabado(sc, cam, foco=mira, exposicion=-0.6, fstop=4.5, muestras=160 if modo != 'previa' else 48, res=(1920, 1080) if modo != 'previa' else (640, 360))
B.render(sc, args[0])
