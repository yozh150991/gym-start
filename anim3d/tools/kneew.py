import bpy, sys, numpy as np
bpy.ops.wm.open_mainfile(filepath=sys.argv[1])
ob=bpy.data.objects['Body']; rig=bpy.data.objects['Rig']; me=ob.data
kn=rig.data.bones['shinL'].head_local; an=rig.data.bones['shinL'].tail_local; th=rig.data.bones['thighL'].head_local
gi={g.name:g.index for g in ob.vertex_groups}
kind=np.zeros(len(me.vertices),np.float32)
try: me.attributes['kind'].data.foreach_get('value',kind)
except Exception as e: print('nokind',e)
co=np.array([v.co for v in me.vertices]); 
# only left leg below hip, x>0.03
rows=[]
for v in me.vertices:
    c=v.co
    if c.x<0.02 or c.z>th.z: continue
    w={ob.vertex_groups[g.group].name:g.weight for g in v.groups if g.weight>0.001}
    tot=sum(w.values()) or 1
    rows.append((c.z-kn.z, w.get('thighL',0)/tot, w.get('shinL',0)/tot, kind[v.index], c.y-kn.y))
r=np.array(rows)
print('knee z %.3f ankle z %.3f'%(kn.z,an.z))
for k in sorted(set(r[:,3].astype(int))):
    m=r[:,3]==k
    print('kind',k,'n',m.sum())
    for lo,hi in ((-0.30,-0.20),(-0.20,-0.12),(-0.12,-0.06),(-0.06,0),(0,0.06),(0.06,0.12)):
        mm=m&(r[:,0]>=lo)&(r[:,0]<hi)
        if mm.sum(): 
            back=mm&(r[:,4]>0); 
            print('  dz [%.2f,%.2f) n%5d thigh w mean %.2f max %.2f | back side thigh %.2f'%(lo,hi,mm.sum(),r[mm,1].mean(),r[mm,1].max(), r[back,1].mean() if back.sum() else -1))
