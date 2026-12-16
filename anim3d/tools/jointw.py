import bpy, sys, numpy as np
bpy.ops.wm.open_mainfile(filepath=sys.argv[1]); P,C=sys.argv[2],sys.argv[3]
ob=bpy.data.objects['Body']; rig=bpy.data.objects['Rig']; me=ob.data
pb=rig.data.bones[P]; cb=rig.data.bones[C]; J=cb.head_local; ax=(pb.head_local-J).normalized()
print(P,C,'joint',tuple(round(x,3) for x in J),'axis',tuple(round(x,2) for x in ax))
kind=np.zeros(len(me.vertices),np.float32); me.attributes['kind'].data.foreach_get('value',kind)
gp=ob.vertex_groups[P].index; gc=ob.vertex_groups[C].index
rows=[]
for v in me.vertices:
    d=v.co-J; s=d.dot(ax); r=(d-ax*s).length
    if abs(s)>0.15 or r>0.08: continue
    w={g.group:g.weight for g in v.groups if g.weight>0}; tot=sum(w.values()) or 1
    a=w.get(gp,0); b=w.get(gc,0)
    if a+b<0.5*tot: continue
    rows.append((s,a/(a+b),kind[v.index]))
r=np.array(rows)
for k in (0,1):
    m=r[:,2]==k; print('kind',k)
    for lo in np.arange(-0.12,0.12,0.03):
        mm=m&(r[:,0]>=lo)&(r[:,0]<lo+0.03)
        if mm.sum(): print('  s [%+.2f,%+.2f) n%5d parent w %.2f'%(lo,lo+0.03,mm.sum(),r[mm,1].mean()))
