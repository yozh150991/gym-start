# collide.py — exec'd by ex_an.py / scene_an.py (needs bpy, np, body, meta, MODEL_DIR in the caller's globals)
# Reports, for the current pose: machine parts inside the body, and forearms/hands inside torso, legs or head.
import collections
from mathutils.bvhtree import BVHTree
from mathutils import Vector as _V
_CS = {}
def _cinit():
    D = np.load(MODEL_DIR + '/model.npz'); W = D['w']; bn = [b[0] for b in meta['bones']]
    def cols(keys): return [i for i, n in enumerate(bn) if any(n.startswith(k) for k in keys)]
    hand = W[:, cols(('hand', 'thumb', 'index', 'middle', 'ring', 'little'))].sum(1)
    fore = W[:, cols(('fore',))].sum(1); foot = W[:, cols(('foot', 'toe'))].sum(1)
    pid = D['pid'].astype(np.int64); kind = D['kind']; P = meta['parts']; F = D['f'].astype(np.int64)
    core = np.array([n.startswith('core_') for n in P])[pid]
    thumbw = W[:, cols(('thumb',))].sum(1)
    _CS.update(hand=hand, thumb=thumbw, fore=fore, foot=foot, pid=pid, kind=kind, P=P, F=F, core=core, side=np.sign(D['v'][:, 0]),
               cuff=D['cuff'] if 'cuff' in D else np.zeros(len(pid)))
def _bvh(co, F):
    u, inv = np.unique(F, return_inverse=True); f = inv.reshape(-1, 3); v = co[u]
    vol = (v[f[:, 0]] * np.cross(v[f[:, 1]], v[f[:, 2]])).sum() / 6
    return BVHTree.FromPolygons([tuple(x) for x in v.tolist()], [tuple(x) for x in f.tolist()]), (1.0 if vol >= 0 else -1.0), v.min(0), v.max(0)
def _inside(tree, sgn, pts, maxn=6000):
    idx = np.arange(len(pts))
    if len(idx) > maxn: idx = idx[np.linspace(0, len(idx) - 1, maxn).astype(int)]
    dep = np.zeros(len(pts))
    for i in idx:
        r = tree.find_nearest(_V(pts[i]))
        if r[0] is None: continue
        d = _V(pts[i]) - r[0]
        if d.dot(r[1]) * sgn < 0: dep[i] = r[3]
    return dep
def _parity(tree, pts, maxn=5000):
    # inside test that survives open rims: majority vote of three rays, each counted by parity
    idx = np.arange(len(pts))
    if len(idx) > maxn: idx = idx[np.linspace(0, len(idx) - 1, maxn).astype(int)]
    dep = np.zeros(len(pts)); dirs = [_V((1, 0.013, 0.007)).normalized(), _V((-1, 0.011, 0.009)).normalized(), _V((0.012, 0.009, 1)).normalized()]
    for i in idx:
        p = _V(pts[i]); odd = 0
        for d in dirs:
            o = p.copy(); n = 0
            for _ in range(24):
                r = tree.ray_cast(o, d)
                if r[0] is None: break
                n += 1; o = r[0] + d * 1e-4
            odd += n & 1
        if odd >= 2:
            r = tree.find_nearest(p); dep[i] = r[3] if r[0] is not None else 0.0
    return dep
def collide(tag, tol=None):
    if not _CS: _cinit()
    C = _CS; dg = bpy.context.evaluated_depsgraph_get(); ev = body.evaluated_get(dg); me = ev.to_mesh()
    co = np.empty(len(me.vertices) * 3, np.float64); me.vertices.foreach_get('co', co); co = co.reshape(-1, 3); ev.to_mesh_clear()
    out = []; MS = []
    def top(m, k=3):
        c = collections.Counter(C['P'][i] for i in C['pid'][m]); return ', '.join('%s:%d' % (a, b) for a, b in c.most_common(k))
    # ---- machine parts vs body
    bm = (~C['core']) & (C['kind'] < 4.5) & (C['cuff'] < 0.9); bco = co[bm]; bi = np.where(bm)[0]
    for o in bpy.context.scene.objects:
        if o.type != 'MESH' or o is body or o.hide_render or len(o.data.polygons) < 2: continue
        oe = o.evaluated_get(dg); om = oe.to_mesh(); M = np.array(PART['M'] if o.name == 'Body2' else o.matrix_world)
        ov = np.empty(len(om.vertices) * 3); om.vertices.foreach_get('co', ov); ov = ov.reshape(-1, 3) @ M[:3, :3].T + M[:3, 3]
        om.calc_loop_triangles(); tf = np.empty(len(om.loop_triangles) * 3, np.int32); om.loop_triangles.foreach_get('vertices', tf); tf = tf.reshape(-1, 3); oe.to_mesh_clear()
        e_ = np.vstack([tf[:, [0, 1]], tf[:, [1, 2]], tf[:, [2, 0]]]); a_ = ov[e_[:, 0]]; b_ = ov[e_[:, 1]]; L_ = np.linalg.norm(b_ - a_, axis=1); sp_ = [ov]
        for k_ in np.where(L_ > 0.02)[0][:3000]:
            n_ = min(int(L_[k_] / 0.015), 80); t_ = (np.arange(1, n_) / n_)[:, None]; sp_.append(a_[k_] + (b_[k_] - a_[k_]) * t_)
        MS.append((o.name, np.vstack(sp_), any('pad' in (m.name if m else '') for m in o.data.materials) or any(k in o.name.lower() for k in ('seat', 'back', 'pad', 'roll', 'bench'))))
        lo, hi = ov.min(0), ov.max(0); cand = np.all((bco > lo) & (bco < hi), 1)
        if not cand.any(): continue
        tree, sgn, _, _ = _bvh(ov, tf); ci = np.where(cand)[0]; dep = _inside(tree, sgn, bco[ci]) * 1000
        vi = bi[ci]; pad = any('pad' in (m.name if m else '') for m in o.data.materials) or any(k in o.name.lower() for k in ('seat', 'back', 'pad', 'roll', 'bench'))
        thin = float(np.min(np.ptp(ov, 0))) < 0.045     # bars, handles, grips: fingers must wrap them, not cut through
        hard = any(k in o.name.lower() for k in ('ball', 'dumb', 'db', 'kettle'))      # rigid round props held in the open hand: fingers rest on them, they do not sink 14 mm like into a pad
        t = np.where(C['hand'][vi] > 0.3, 4.0 if (thin or hard) else 14.0, np.where(C['foot'][vi] > 0.3, 15.0, 6.0))
        if pad: t = np.maximum(t, 40.0)
        if tol: t = np.maximum(t, tol.get(o.name.split('.')[0], 0.0))
        bad = dep > t
        if bad.any(): out.append('MACHINE %-12s in body: %5d verts, max %4.0f mm  [%s] thumb:%d fingers:%d' % (o.name, bad.sum(), dep[bad].max(), top(vi[bad]), (C['thumb'][vi[bad]]>0.3).sum(), ((C['hand'][vi[bad]]>0.3)&(C['thumb'][vi[bad]]<0.3)&(np.abs(C['kind'][vi[bad]]-3)<0.5)).sum()))
    # ---- forearms / hands vs torso, legs, head
    arm = ((C['hand'] + C['fore']) > 0.7) & (C['kind'] < 3.5) & (~C['core']); ai = np.where(arm)[0]
    for pn in ('core_ax', 'core_legL', 'core_legR', 'head skin', 'head hair'):
        ids = [i for i, n in enumerate(C['P']) if n == pn]
        if not ids: continue
        fm = np.isin(C['pid'][C['F'][:, 0]], ids)
        if not fm.any(): continue
        tree, sgn, lo, hi = _bvh(co, C['F'][fm]); cand = np.all((co[ai] > lo) & (co[ai] < hi), 1)
        for mn_, mp_, mpad_ in MS:      # thin machine parts (cables, bars) passing through this body volume
            mc_ = np.all((mp_ > lo) & (mp_ < hi), 1)
            if not mc_.any(): continue
            md_ = (_inside(tree, sgn, mp_[mc_], 3000) if pn.startswith('head') else _parity(tree, mp_[mc_], 3000)) * 1000; mb_ = md_ > (38.0 if mpad_ else 4.0)
            if mb_.any(): out.append('MACHINE %-12s passes through %s: %d sample points, max %.0f mm' % (mn_, pn, mb_.sum(), md_[mb_].max()))
        if not cand.any(): continue
        ci = ai[cand]; dep = (_inside(tree, sgn, co[ci]) if pn.startswith('head') else _parity(tree, co[ci])) * 1000; bad = dep > (6.0 if pn.startswith('head') else 2.0)
        if bad.sum() >= 4:
            sd = 'L' if C['side'][ci[bad]].mean() > 0 else 'R'
            out.append('ARM %s inside %-10s: %5d verts, max %4.0f mm  [%s]' % (sd, pn, bad.sum(), dep[bad].max(), top(ci[bad])))
    # ---- body below the floor (a mat is only 12 mm thick, so a limb pushed deeper is not inside any object and went unreported)
    lowv = (co[:, 2] < -0.004) & (~C['core'])
    if OPT.get('feetz'): print('FEETZ', tag, {k: round(float(co[(C['foot'] > 0.3) & (C['side'] == v), 2].min()) * 1000) for k, v in (('L', 1), ('R', -1))})      # lowest point of each foot, mm above the floor
    if lowv.sum() >= 4:
        hz_ = co[(C['hand'] > 0.3), 2].min() * 1000; fz_ = co[(C['foot'] > 0.3), 2].min() * 1000; oz_ = co[(C['hand'] <= 0.3) & (C['foot'] <= 0.3) & (~C['core']), 2].min() * 1000
        out.append('FLOOR body below the floor: %5d verts, min %4.0f mm (hands %.0f, feet %.0f, rest %.0f)  [%s]' % (lowv.sum(), co[lowv, 2].min() * 1000, hz_, fz_, oz_, top(np.where(lowv)[0])))
    # bars and handles must not pass through other equipment (rack posts, frames)
    objs = [o for o in bpy.context.scene.objects if o.type == 'MESH' and o is not body and not o.hide_render and len(o.data.polygons) >= 2]
    geo = {}
    for o in objs:
        oe = o.evaluated_get(dg); om = oe.to_mesh(); M = np.array(PART['M'] if o.name == 'Body2' else o.matrix_world)
        ov = np.empty(len(om.vertices) * 3); om.vertices.foreach_get('co', ov); ov = ov.reshape(-1, 3) @ M[:3, :3].T + M[:3, 3]
        om.calc_loop_triangles(); tf = np.empty(len(om.loop_triangles) * 3, np.int32); om.loop_triangles.foreach_get('vertices', tf); oe.to_mesh_clear()
        geo[o.name] = (o, ov, tf.reshape(-1, 3))
    for nm, (o, ov, tf) in geo.items():
        if float(np.min(np.ptp(ov, 0))) >= 0.045 or o.name.split('.')[0] in ('bar','sleeve') and False: continue
        e_ = np.vstack([tf[:, [0, 1]], tf[:, [1, 2]], tf[:, [2, 0]]]); pts = [ov]
        for k_ in range(0, len(e_), 3):
            a_, b_ = ov[e_[k_, 0]], ov[e_[k_, 1]]; L_ = np.linalg.norm(b_ - a_)
            if L_ > 0.03: n_ = min(int(L_ / 0.02), 80); pts.append(a_ + (b_ - a_) * (np.arange(1, n_) / n_)[:, None])
        pts = np.vstack(pts)
        for nm2, (o2, ov2, tf2) in geo.items():
            if o2 is o or (o.parent is not None and o2.parent is o.parent) or float(np.min(np.ptp(ov2, 0))) < 0.045: continue
            if o2.name.split('.')[0] in ('floor', 'Plane'): continue
            lo, hi = ov2.min(0), ov2.max(0); cand = np.all((pts > lo + 0.002) & (pts < hi - 0.002), 1)
            if cand.sum() < 3: continue
            tree2, _, _, _ = _bvh(ov2, tf2); d_ = _parity(tree2, pts[cand], 1500)
            if (d_ > 0.003).sum() >= 3: out.append('PROP %-10s passes through %s: %d points, max %.0f mm' % (o.name, o2.name, (d_ > 0.003).sum(), d_.max() * 1000))
    # pelvis zone (the body under the shorts is removed): convex hull of the shorts, shrunk a little
    from scipy.spatial import Delaunay
    sm = np.abs(C['kind'] - 4) < 0.5
    if sm.any():
        sv = co[sm]; sv = sv[::max(1, len(sv) // 2500)]; cen = sv.mean(0); hull = Delaunay(cen + (sv - cen) * 0.90)
        ins = hull.find_simplex(co[ai]) >= 0
        if ins.sum() > 3:
            ci = ai[ins]; sd = 'L' if C['side'][ci].mean() > 0 else 'R'
            out.append('ARM %s inside pelvis/shorts zone: %5d verts  [%s]' % (sd, ins.sum(), top(ci)))
    print('COLLIDE %s: %s' % (tag, 'clean' if not out else ''))
    for l in out: print('   ' + l)
    return out
def stretch(tag, top=8):
    """parts whose edges stretch or shrink a lot vs rest pose (rubber-band artefacts)"""
    if not _CS: _cinit()
    C = _CS; dg = bpy.context.evaluated_depsgraph_get(); ev = body.evaluated_get(dg); me = ev.to_mesh()
    co = np.empty(len(me.vertices) * 3); me.vertices.foreach_get('co', co); co = co.reshape(-1, 3); ev.to_mesh_clear()
    r0 = np.empty(len(body.data.vertices) * 3); body.data.vertices.foreach_get('co', r0); r0 = r0.reshape(-1, 3)
    F = C['F']; e = np.vstack([F[:, [0, 1]], F[:, [1, 2]]]); l0 = np.linalg.norm(r0[e[:, 0]] - r0[e[:, 1]], axis=1); l1 = np.linalg.norm(co[e[:, 0]] - co[e[:, 1]], axis=1)
    ok = (l0 > 5e-4) & ~C['core'][e[:, 0]] & (np.abs(C['kind'][e[:, 0]] - 4) > 0.5); e = e[ok]; q = np.where(l1[ok] > 0.012, l1[ok] / l0[ok], 1.0); pid = C['pid'][e[:, 0]]
    import collections
    agg = collections.defaultdict(list)
    for i in np.where(q > 2.2)[0]: agg[C['P'][pid[i]]].append(q[i])
    out = sorted(((len(v), k, max(v)) for k, v in agg.items()), reverse=True)[:top]
    print('STRETCH %s: %s' % (tag, ', '.join('%s n=%d max %.1fx' % (k, n, m) for n, k, m in out) or 'ok'))
def detached(tag, dmax=0.03, top=8):
    """parts with vertices floating far from the under-layer (straps cutting across a bent joint)"""
    if not _CS: _cinit()
    from scipy.spatial import cKDTree
    import collections
    C = _CS; dg = bpy.context.evaluated_depsgraph_get(); ev = body.evaluated_get(dg); me = ev.to_mesh()
    co = np.empty(len(me.vertices) * 3); me.vertices.foreach_get('co', co); co = co.reshape(-1, 3); ev.to_mesh_clear()
    core = C['core']; m = (~core) & (C['kind'] < 1.5) & (C['cuff'] < 0.5)
    d, _ = cKDTree(co[core][::2]).query(co[m], distance_upper_bound=0.2); far = np.where(d > dmax)[0]
    agg = collections.Counter(C['P'][i] for i in C['pid'][np.where(m)[0][far]])
    print('DETACHED %s: %s' % (tag, ', '.join('%s:%d' % kv for kv in agg.most_common(top)) or 'ok'))
def inbox(tag, lo, hi):
    if not _CS: _cinit()
    import collections
    C = _CS; dg = bpy.context.evaluated_depsgraph_get(); ev = body.evaluated_get(dg); me = ev.to_mesh()
    co = np.empty(len(me.vertices) * 3); me.vertices.foreach_get('co', co); co = co.reshape(-1, 3); ev.to_mesh_clear()
    m = np.all((co > np.array(lo)) & (co < np.array(hi)), 1) & (C['cuff'] < 0.5)
    print('INBOX %s: %s' % (tag, collections.Counter(C['P'][i] for i in C['pid'][m]).most_common(10)))
def fist_hole(tag):
    """where the bar SHOULD pass: the line along the knuckle axis that stays farthest from the hand skin"""
    if not _CS: _cinit()
    from scipy.spatial import cKDTree
    C = _CS; dg = bpy.context.evaluated_depsgraph_get(); ev = body.evaluated_get(dg); me = ev.to_mesh()
    co = np.empty(len(me.vertices) * 3); me.vertices.foreach_get('co', co); co = co.reshape(-1, 3); ev.to_mesh_clear()
    for s in 'LR':
        side = 1 if s == 'L' else -1
        hv = co[(C['hand'] > 0.3) & (C['side'] * side > 0) & (C['kind'] > 2.5) & (C['kind'] < 3.5) & ((C['thumb'] < 0.3) if OPT.get('nothumb') else True)]
        g = np.array(grip(s)); ka = np.array(KA[s]); ka /= np.linalg.norm(ka)
        hd = np.array(PB['hand' + s].tail - PB['hand' + s].head); hd -= hd.dot(ka) * ka; hd /= np.linalg.norm(hd); pn = np.cross(ka, hd)
        # project hand verts within the finger span onto the plane perpendicular to the knuckle axis
        t = (hv - g) @ ka; m = np.abs(t) < 0.035; q = np.stack([(hv[m] - g) @ hd, (hv[m] - g) @ pn], 1); tr = cKDTree(q)
        best = (0, 0, 0)
        for a in np.linspace(-0.04, 0.04, 33):
            for b in np.linspace(-0.04, 0.04, 33):
                d, _ = tr.query([a, b])
                # must be enclosed: hand points on both sides along each axis
                if d > best[0]:
                    qa = q - [a, b]; ang = np.arctan2(qa[:, 1], qa[:, 0]); near = np.hypot(qa[:, 0], qa[:, 1]) < d + 0.015
                    if near.sum() > 20 and np.ptp(np.unwrap(np.sort(ang[near]))) > 4.0: best = (d, a, b)
        print('HOLE %s %s: radius %.1f mm at %+.1f mm along hand, %+.1f mm along palm-normal' % (tag, s, best[0] * 1000, best[1] * 1000, best[2] * 1000))
