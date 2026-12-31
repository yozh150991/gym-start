# dqt_group.py IN.blend OUT.blend : adds the vertex group 'dqt' = 'dqs' with linear skinning also wherever the skin is shared by an upper arm and the trunk (lat, chest, armpit).
# Dual quaternions take the short way round; when the arm passes 180 deg against the chest that way changes sides and those muscles jump. Linear skinning has no sides.
import sys,bpy,numpy as np
bpy.ops.wm.open_mainfile(filepath=sys.argv[1]); b=bpy.data.objects['Body']; g=b.vertex_groups; N={x.index:x.name for x in g}; print(sorted(N.values()))
arm={i for i,n in N.items() if n in ('upperL','upperR','clavL','clavR')}; up={i for i,n in N.items() if n in ('upperL','upperR')}; dq=g['dqs'].index; me=b.data; n=len(me.vertices)
mf=b.modifiers['arm'].object.data.bones; dfm={i for i,nm in N.items() if nm in mf}
wu=np.zeros(n,np.float32); wt=np.zeros(n,np.float32); ds=np.ones(n,np.float32)
for v in me.vertices:
    a=s=0.0
    for e in v.groups:
        k=e.group
        if k==dq: ds[v.index]=e.weight
        elif k in dfm:
            if k in up: a+=e.weight
            elif N[k][:4] not in ('fore','hand','thum','inde','midd','ring','litt','pink'): s+=e.weight
    wu[v.index]=a; wt[v.index]=s
m=np.minimum(wu,wt); t=np.clip((m-0.004)/0.05,0,1); w=ds*(1-t*t*(3-2*t))
if g.get('dqt') is not None: g.remove(g['dqt'])
vg=g.new(name='dqt'); q=np.round(w*20).astype(int); print('changed',int(((ds-w)>0.05).sum()),'of',n)
for k in range(21):
    idx=np.nonzero(q==k)[0].tolist()
    if idx: vg.add(idx,k/20.0,'REPLACE')
bpy.ops.wm.save_as_mainfile(filepath=sys.argv[2],compress=True)
