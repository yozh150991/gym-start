import bpy, sys, numpy as np
bpy.ops.wm.open_mainfile(filepath=sys.argv[1]); ob=bpy.data.objects['Body']; rig=bpy.data.objects['Rig']; me=ob.data
J=rig.data.bones['upperL'].head_local; gi={g.name:g.index for g in ob.vertex_groups}
kind=np.zeros(len(me.vertices),np.float32); me.attributes['kind'].data.foreach_get('value',kind)
print('shoulder',tuple(round(x,3) for x in J))
rows=[]
for v in me.vertices:
    d=v.co-J
    if d.length>0.16 or d.z>-0.02 or v.co.x<0.05: continue
    w={ob.vertex_groups[g.group].name:g.weight for g in v.groups if g.weight>0}; tot=sum(w.values()) or 1
    rows.append((d.x,d.y,d.z,w.get('upperL',0)/tot,kind[v.index]))
r=np.array(rows)
for k in (0,1):
    m=r[:,4]==k; print('kind',k,'n',m.sum())
    for lab,mm in (('medial x<-0.04 (torso side)',m&(r[:,0]<-0.04)),('under joint |x|<0.04',m&(np.abs(r[:,0])<0.04)),('lateral x>0.04 (arm)',m&(r[:,0]>0.04))):
        for zl,zh in ((-0.08,-0.02),(-0.16,-0.08)):
            q=mm&(r[:,2]>=zl)&(r[:,2]<zh)
            if q.sum(): print('  %-28s z[%.2f,%.2f) n%5d upper w mean %.2f'%(lab,zl,zh,q.sum(),r[q,3].mean()))
