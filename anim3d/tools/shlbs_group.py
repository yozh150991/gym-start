# shlbs_group.py MODEL.blend — bakes the 'dqs' vertex group into the model (run once; keep a backup of the .blend).
# Weight = how much dual-quaternion skinning a vertex gets: 0 within 9 cm of either shoulder joint (upperL/upperR head),
# 1 beyond 20 cm, smoothstep between. ex_an.py shoulder_lbs() blends a second, dual-quaternion armature modifier
# over a linear one with this group, so shoulders use linear skinning (no swollen lump with the arm overhead)
# while elbows, knees and wrists keep dual-quaternion volume.
import sys, bpy, numpy as np
path=sys.argv[1]; R0,R1=0.09,0.20
bpy.ops.wm.open_mainfile(filepath=path)
body=bpy.data.objects['Body']; rig=bpy.data.objects['Rig']
me=body.data; n=len(me.vertices); co=np.zeros(n*3,np.float32); me.vertices.foreach_get('co',co); co=co.reshape(-1,3)
d=np.full(n,9.0,np.float32)
for s in 'LR':
    J=np.array(rig.data.bones['upper'+s].head_local,np.float32); d=np.minimum(d,np.linalg.norm(co-J,axis=1))
t=np.clip((d-R0)/(R1-R0),0,1); w=t*t*(3-2*t)
old=body.vertex_groups.get('dqs')
if old is not None: body.vertex_groups.remove(old)
vg=body.vertex_groups.new(name='dqs'); q=np.round(w*20).astype(int)
for k in range(21):
    idx=np.nonzero(q==k)[0].tolist()
    if idx: vg.add(idx,k/20.0,'REPLACE')
print('dqs group:',n,'verts, linear-skinned (w<1):',int((q<20).sum()))
bpy.ops.wm.save_as_mainfile(filepath=path,compress=True)
print('saved',path)
