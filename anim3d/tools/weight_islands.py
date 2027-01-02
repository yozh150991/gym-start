# usage: python3 -I tools/weight_islands.py anat.blend -> bones whose weights form more than one connected region (each stray island tears the muscles when the joint bends)
import bpy,numpy as np
from scipy import ndimage
bpy.ops.wm.open_mainfile(filepath=__import__('sys').argv[1]); b=bpy.data.objects['Body']; me=b.data; n=len(me.vertices)
co=np.empty(n*3); me.vertices.foreach_get('co',co); co=co.reshape(-1,3); gn={g.index:g.name for g in b.vertex_groups}; W={}
for v in me.vertices:
    for g in v.groups:
        if g.weight>0.02: W.setdefault(gn[g.group],[]).append((v.index,g.weight))
o=co.min(0)-0.05
for k,l in sorted(W.items()):
    a=np.array(l); i=a[:,0].astype(int); q=((co[i]-o)/0.012).astype(int); G=np.zeros(q.max(0)+2,bool); G[tuple(q.T)]=1
    lab,m=ndimage.label(G,np.ones((3,3,3))); L=lab[tuple(q.T)]
    if k in('dqs','breath') or m<2: continue
    c=np.bincount(L); big=c.argmax()
    for j in range(1,m+1):
        if j!=big and c[j]>=8:
            s=i[L==j]; print('IS',k,'n',c[j],'of',len(i),'wmax %.2f'%a[L==j,1].max(),'c',co[s].mean(0).round(3),'z',co[s,2].min().round(3),co[s,2].max().round(3))
