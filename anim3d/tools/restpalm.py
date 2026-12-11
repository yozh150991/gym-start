import bpy, sys, math
from mathutils import Vector, Matrix
bpy.ops.wm.open_mainfile(filepath=sys.argv[1]); rig=bpy.data.objects['Rig']; B=rig.data.bones
for s,sgn in (('L',1),('R',-1)):
    ka=(B['index0'+s].head_local-B['little0'+s].head_local).normalized(); u=(B['hand'+s].tail_local-B['hand'+s].head_local); u=(u-u.dot(ka)*ka).normalized()
    w=(Matrix.Rotation(-sgn*math.pi/2,3,ka)@u).normalized()
    fd=(B['fore3'+s].tail_local-B['fore1'+s].head_local).normalized()
    th=B['thumb0'+s].head_local
    print(s,'forearm dir',tuple(round(x,2) for x in fd),'palm normal',tuple(round(x,2) for x in w),'index->little',tuple(round(x,2) for x in -ka),'thumb x %.3f'%th.x, 'hand x %.3f'%B['hand'+s].head_local.x)
