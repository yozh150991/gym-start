import bpy, sys, json
import numpy as np
bpy.ops.wm.open_mainfile(filepath=sys.argv[1],use_scripts=False); OUT=sys.argv[2]
col=bpy.data.collections['4: Muscular system']; SKIP=('Bursa','Articular capsule','Ligament','Fascia')
def matcol(m):
    if m is None: return [0.8,0.8,0.8]
    best=None
    def scan(nt,depth=0):
        nonlocal best
        for n in nt.nodes:
            for s in n.inputs:
                if s.type=='RGBA' and not s.is_linked:
                    c=list(s.default_value)[:3]
                    if n.type in ('GAMMA','BSDF_PRINCIPLED','RGB','BSDF_DIFFUSE') and best is None and not (abs(c[0]-c[1])<1e-4 and abs(c[1]-c[2])<1e-4 and c[0] in (0.0,1.0,0.8,0.5)): best=c
            if n.type=='RGB' and best is None: best=list(n.outputs[0].default_value)[:3]
    if m.node_tree: scan(m.node_tree)
    return best or list(m.diffuse_color)[:3]
V=[];F=[];MI=[];mats=[];off=0;names=[];starts=[0];subs=[];omat=[]
import collections; CA=collections.Counter()
for o in col.objects:
    if o.type!='MESH' or len(o.data.vertices)<=20: continue
    m=o.data.materials[0] if o.data.materials else None
    if m and m.name in SKIP: continue
    me=o.data; n=len(me.vertices); co=np.zeros(n*3,np.float64); me.vertices.foreach_get('co',co); co=co.reshape(-1,3)
    M=np.array(o.matrix_world); w=co@M[:3,:3].T+M[:3,3]
    if np.abs(w).max()>3: continue
    me.calc_loop_triangles(); nt=len(me.loop_triangles); tri=np.zeros(nt*3,np.int32); me.loop_triangles.foreach_get('vertices',tri); tri=tri.reshape(-1,3)
    if np.linalg.det(M[:3,:3])<0: tri=tri[:,::-1]
    mn=m.name if m else '-'
    if mn not in mats: mats.append(mn)
    V.append(w); F.append(tri+off); MI.append(np.full(n,mats.index(mn),np.int32)); off+=n; names.append(o.name); starts.append(off); subs.append(int(any(md.type=='SUBSURF' for md in o.modifiers))); omat.append(mn)
    for ca in me.color_attributes: CA[ca.name]+=1
    for vg in o.vertex_groups: CA['vg:'+vg.name]+=1
cols={mn:matcol(bpy.data.materials.get(mn)) for mn in mats}
np.savez(OUT+'/za_muscles.npz',v=np.vstack(V).astype(np.float32),f=np.vstack(F).astype(np.int32),mi=np.concatenate(MI),start=np.array(starts),fstart=np.cumsum([0]+[len(x) for x in F]),subs=np.array(subs))
print('color attrs / vgroups',CA.most_common(10))
json.dump({'mats':mats,'cols':cols,'names':names,'omat':omat},open(OUT+'/za_muscles.json','w'))
print('exported objs',len(names),'verts',off,'mats',len(mats)); print({k:[round(x,3) for x in v] for k,v in list(cols.items())[:16]})
