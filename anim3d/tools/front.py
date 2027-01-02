import bpy,sys,numpy as np
bpy.ops.wm.open_mainfile(filepath=sys.argv[-1]); b=bpy.data.objects['Body']; me=b.data
co=np.empty(len(me.vertices)*3); me.vertices.foreach_get('co',co); co=co.reshape(-1,3)
M=np.array(b.matrix_world); co=co@M[:3,:3].T+M[:3,3]
for x in (0.0,0.08,0.12,0.16):
    for z in (1.20,1.26,1.30,1.36,1.40):
        m=(abs(co[:,0]-x)<0.015)&(abs(co[:,2]-z)<0.015)
        print('x %.2f z %.2f front y %.3f'%(x,z,co[m,1].min() if m.any() else 9))
