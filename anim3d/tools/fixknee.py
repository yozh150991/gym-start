import bpy, sys
"""re-centre the thigh/shin weight blend on the knee joint (skin + muscle layers had it 6-12 cm too low)"""
bpy.ops.wm.open_mainfile(filepath=sys.argv[1]); OUT=sys.argv[2]; LO=float(sys.argv[3]) if len(sys.argv)>3 else -0.04; HI=float(sys.argv[4]) if len(sys.argv)>4 else 0.04
ob=bpy.data.objects['Body']; rig=bpy.data.objects['Rig']; me=ob.data
n=0
for s in 'LR':
    kn=rig.data.bones['shin'+s].head_local; gt=ob.vertex_groups['thigh'+s]; gs=ob.vertex_groups['shin'+s]
    for v in me.vertices:
        dz=v.co.z-kn.z
        if dz<LO-0.10 or dz>HI+0.06: continue
        if (v.co.x>0)!=(kn.x>0): continue
        w={ob.vertex_groups[g.group].name:g.weight for g in v.groups if g.weight>0}
        a=w.get('thigh'+s,0.0); b=w.get('shin'+s,0.0); tot=sum(w.values())
        if a+b<0.98*tot or a+b<=0: continue          # only pure thigh/shin vertices
        t=min(1.0,max(0.0,(dz-LO)/(HI-LO))); t=t*t*(3-2*t)
        gt.add([v.index],(a+b)*t,'REPLACE'); gs.add([v.index],(a+b)*(1-t),'REPLACE'); n+=1
print('reweighted',n)
bpy.ops.wm.save_as_mainfile(filepath=OUT,compress=True)
