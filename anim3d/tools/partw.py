# partw.py MODEL.blend SIDE — mean/max skin weight of each arm/shoulder bone for the torso muscles of one side.
# Shows which torso muscles get dragged by the arm (pullover: serratus and lat slid across the ribs with the arm overhead).
import bpy, sys, json, numpy as np
bpy.ops.wm.open_mainfile(filepath=sys.argv[1]); S=sys.argv[2] if len(sys.argv)>2 else 'left'; s='L' if S=='left' else 'R'
ob=bpy.data.objects['Body']; me=ob.data; parts=json.load(open(sys.argv[1].rsplit('/',1)[0]+'/model.json'))['parts']
pid=np.zeros(len(me.vertices),np.int32); me.attributes['pid'].data.foreach_get('value',pid)
names=[g.name for g in ob.vertex_groups]; gi={n:i for i,n in enumerate(names)}
bones=[b for b in ('upper'+s,'clav'+s,'chest','spine3','spine2') if b in gi]
keys=('serratus anterior','latissimus dorsi','sternocostal head of pectoralis major','abdominal part of pectoralis major','clavicular head of pectoralis major','pectoralis minor','external oblique','teres major','deltoid','infraspinatus','rhomboid')
for k in keys:
    ids=[i for i,n in enumerate(parts) if k in n and n.endswith(S)]
    if not ids: continue
    vs=np.nonzero(np.isin(pid,ids))[0]; W=np.zeros((len(vs),len(bones)))
    for j,v in enumerate(vs):
        for g in me.vertices[v].groups:
            n=names[g.group]
            if n in bones: W[j,bones.index(n)]=g.weight
    print('%-40s n%6d '%(k,len(vs))+'  '.join('%s %.2f/%.2f'%(b,W[:,i].mean(),W[:,i].max()) for i,b in enumerate(bones)))
