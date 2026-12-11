import os
import bpy, json, sys, math
import numpy as np
from mathutils import Vector
OUT=sys.argv[1]
for o in list(bpy.data.objects): bpy.data.objects.remove(o,do_unlink=True)
M=np.load(OUT+'/model.npz'); meta=json.load(open(OUT+'/model.json'))
v=M['v']; f=M['f']; W=M['w']; nv=len(v); nf=len(f)
me=bpy.data.meshes.new('body'); me.vertices.add(nv); me.vertices.foreach_set('co',v.ravel())
me.loops.add(nf*3); me.loops.foreach_set('vertex_index',f.ravel().astype(np.int32))
me.polygons.add(nf); me.polygons.foreach_set('loop_start',np.arange(0,nf*3,3,dtype=np.int32)); me.polygons.foreach_set('loop_total',np.full(nf,3,np.int32))
me.polygons.foreach_set('use_smooth',np.abs(M['kind'][f[:,0]]-2.0)>0.5); me.update(calc_edges=True); me.validate()
ob=bpy.data.objects.new('Body',me); bpy.context.scene.collection.objects.link(ob)
for k in ('kind','u','tn','sh','eye','lip','var','seam','nail','groove','na','cuff','tex'):
    a=me.attributes.new(k,'FLOAT','POINT'); a.data.foreach_set('value',M[k].astype(np.float32))
uvl=me.uv_layers.new(name='uv'); _li=np.zeros(len(me.loops),np.int32); me.loops.foreach_get('vertex_index',_li)
uvl.data.foreach_set('uv',np.stack([M['uvx'][_li],M['uvy'][_li]],1).astype(np.float32).ravel())
a=me.attributes.new('act','FLOAT','POINT'); a.data.foreach_set('value',np.zeros(nv,np.float32))
a=me.attributes.new('pid','INT','POINT'); a.data.foreach_set('value',M['pid'].astype(np.int32))
# hair on head skin
J={k:np.array(x) for k,x in meta['J'].items()}
kind=M['kind']; hair=np.zeros(nv,np.float32); z=v[:,2]; y=v[:,1]; top=float(z.max())
hair=M['brow'].astype(np.float32)
a=me.attributes.new('hair','FLOAT','POINT'); a.data.foreach_set('value',hair)
# weights
bones=meta['bones']
for bi,(bn,h,t,par) in enumerate(bones):
    vg=ob.vertex_groups.new(name=bn); w=W[:,bi]; q=np.round(w*20).astype(np.int32)
    for lv in range(1,21):
        idx=np.nonzero(q==lv)[0]
        if len(idx): vg.add(idx.tolist(),lv/20.0,'REPLACE')
arm=bpy.data.armatures.new('rig'); ao=bpy.data.objects.new('Rig',arm); bpy.context.scene.collection.objects.link(ao)
bpy.context.view_layer.objects.active=ao; bpy.ops.object.mode_set(mode='EDIT')
for bn,h,t,par in bones:
    eb=arm.edit_bones.new(bn); eb.head=h; eb.tail=t; eb.roll=0
for bn,h,t,par in bones:
    if par: arm.edit_bones[bn].parent=arm.edit_bones[par]
bpy.ops.object.mode_set(mode='OBJECT')
def ss_(a,b_,x): t=np.clip((x-a)/(b_-a),0,1); return t*t*(3-2*t)
bw=ss_(1.05,1.16,v[:,2])*(1-ss_(1.31,1.39,v[:,2]))*(0.3+0.7*ss_(0.03,-0.10,v[:,1]))*(1-ss_(0.15,0.20,np.abs(v[:,0])))*(M['na']>0.5)*(M['kind']<4.5)
vgb=ob.vertex_groups.new(name='breath'); qb=np.round(bw*20).astype(np.int32)
for lv in range(1,21):
    idx=np.nonzero(qb==lv)[0]
    if len(idx): vgb.add(idx.tolist(),lv/20.0,'REPLACE')
mdb=ob.modifiers.new('breath','DISPLACE'); mdb.direction='NORMAL'; mdb.vertex_group='breath'; mdb.mid_level=0.0; mdb.strength=0.0
ob.parent=ao; md=ob.modifiers.new('arm','ARMATURE'); md.object=ao; md.use_deform_preserve_volume=True
# material
mat=bpy.data.materials.new('anat'); mat.use_nodes=True; nt=mat.node_tree; nd=nt.nodes; lk=nt.links
bs=nd['Principled BSDF']; bs.inputs['Roughness'].default_value=0.42
def attr(n):
    a=nd.new('ShaderNodeAttribute'); a.attribute_name=n; return a.outputs['Fac']
def math_(op,a,b=None):
    m=nd.new('ShaderNodeMath'); m.operation=op
    for i,x in enumerate((a,b)):
        if x is None: continue
        if isinstance(x,(int,float)): m.inputs[i].default_value=x
        else: lk.new(x,m.inputs[i])
    return m.outputs[0]
def mix(fac,c1,c2):
    m=nd.new('ShaderNodeMix'); m.data_type='RGBA'
    if isinstance(fac,(int,float)): m.inputs[0].default_value=fac
    else: lk.new(fac,m.inputs[0])
    for s,c in ((6,c1),(7,c2)):
        if isinstance(c,tuple): m.inputs[s].default_value=c
        else: lk.new(c,m.inputs[s])
    return m.outputs[2]
def rng(x,a,b):
    r=nd.new('ShaderNodeMapRange'); r.inputs['From Min'].default_value=a; r.inputs['From Max'].default_value=b; lk.new(x,r.inputs['Value']); return r.outputs['Result']
kind=attr('kind'); u=attr('u'); tn=attr('tn'); act=attr('act'); hr=attr('hair'); var=attr('var'); seam=attr('seam')
u1=math_('ADD',math_('MULTIPLY',u,2*math.pi/2.7),math_('MULTIPLY',var,6.28))
sw=math_('ADD',math_('MULTIPLY',math_('SINE',u1),0.6),math_('MULTIPLY',math_('SINE',math_('ADD',math_('MULTIPLY',u1,1.83),1.3)),0.4))
st=rng(sw,-0.85,0.55)
gv=math_('ADD',0.88,math_('MULTIPLY',var,0.24))
def scale(col,f):
    m=nd.new('ShaderNodeMix'); m.data_type='RGBA'; m.blend_type='MULTIPLY'; m.inputs[0].default_value=1.0; lk.new(col,m.inputs[6])
    cb=nd.new('ShaderNodeCombineColor'); [lk.new(f,cb.inputs[i]) for i in range(3)]; lk.new(cb.outputs[0],m.inputs[7]); return m.outputs[2]
grey=scale(mix(st,(0.27,0.245,0.235,1),(0.50,0.465,0.45,1)),gv)
redhi=mix(var,(0.76,0.075,0.06,1),(0.90,0.15,0.065,1)); redlo=mix(var,(0.42,0.03,0.03,1),(0.54,0.06,0.03,1))
red=mix(st,redlo,redhi); soft=scale(mix(st,(0.60,0.25,0.20,1),(0.84,0.44,0.36,1)),gv)
mcol=mix(rng(act,0.05,0.5),grey,soft); mcol=mix(rng(act,0.55,0.95),mcol,red)
tcol=mix(rng(act,0.55,0.95),(0.62,0.605,0.585,1),(0.90,0.60,0.52,1))
c=mix(rng(tn,0.2,0.9),mcol,tcol)
def is_(k): return rng(math_('ABSOLUTE',math_('SUBTRACT',kind,k)),0.6,0.4)
c=mix(is_(1),c,(0.60,0.585,0.565,1)); c=mix(is_(2),c,(0.415,0.39,0.375,1))
c=mix(math_('MULTIPLY',is_(1),rng(attr('groove'),0.3,0.7)),c,(0.36,0.335,0.325,1))
c=mix(math_('MULTIPLY',rng(seam,0.1,0.85),0.18),c,(0.05,0.03,0.03,1))
tco=nd.new('ShaderNodeTexCoord'); nzs=nd.new('ShaderNodeTexNoise'); nzs.inputs['Scale'].default_value=38; nzs.inputs['Detail'].default_value=4; lk.new(tco.outputs['Object'],nzs.inputs['Vector'])
SK=meta.get('skin_rgb',[0.6,0.4,0.31]); skin0=mix(rng(nzs.outputs['Fac'],0.3,0.7),(SK[0]*0.92,SK[1]*0.92,SK[2]*0.92,1),(SK[0]*1.04,SK[1]*1.04,SK[2]*1.04,1))
skin=mix(rng(attr('lip'),0.2,0.9),skin0,(0.385,0.365,0.36,1)); ey=attr('eye'); skin=mix(rng(ey,0.2,0.3),skin,(0.66,0.66,0.66,1)); skin=mix(rng(ey,0.6,0.7),skin,(0.13,0.14,0.15,1)); skin=mix(rng(ey,0.85,0.95),skin,(0.005,0.005,0.006,1))
tcg=nd.new('ShaderNodeTexCoord'); nz=nd.new('ShaderNodeTexNoise'); nz.inputs['Scale'].default_value=900; nz.inputs['Detail'].default_value=3; lk.new(tcg.outputs['Object'],nz.inputs['Vector'])
nz2=nd.new('ShaderNodeTexNoise'); nz2.inputs['Scale'].default_value=160; lk.new(tcg.outputs['Object'],nz2.inputs['Vector'])
hfac=rng(math_('ADD',hr,math_('MULTIPLY',math_('SUBTRACT',nz2.outputs['Fac'],0.5),0.9)),0.35,0.6)
hcol=mix(rng(nz.outputs['Fac'],0.35,0.7),(0.10,0.09,0.085,1),(0.21,0.195,0.185,1))
skin=mix(rng(attr('nail'),0.3,0.7),skin,(min(1,SK[0]*1.25),min(1,SK[1]*1.3),min(1,SK[2]*1.35),1)); skin=mix(rng(attr('groove'),0.3,0.7),skin,(SK[0]*0.35,SK[1]*0.3,SK[2]*0.28,1))
skin=mix(hfac,skin,hcol)
c=mix(is_(3),c,skin); c=mix(is_(5),c,mix(var,(0.02,0.017,0.015,1),(0.13,0.10,0.08,1))); zmn=float(v[:,2].min()); zmx=float(v[:,2].max()); HZ=float(J['root'][2])
tcz=nd.new('ShaderNodeTexCoord'); sxyz=nd.new('ShaderNodeSeparateXYZ'); lk.new(tcz.outputs['Generated'],sxyz.inputs[0])
zlo=(HZ-0.150-zmn)/(zmx-zmn); zhi=(HZ+0.075-zmn)/(zmx-zmn)
pz=math_('MULTIPLY',math_('GREATER_THAN',sxyz.outputs['Z'],zlo),math_('LESS_THAN',sxyz.outputs['Z'],zhi))
paint=math_('MULTIPLY',math_('MULTIPLY',pz,math_('LESS_THAN',kind,2.5)),math_('GREATER_THAN',attr('na'),0.5))
shf=math_('MAXIMUM',rng(attr('sh'),0.4,0.6),paint); c=mix(shf,c,(0.012,0.012,0.014,1))
c=mix(math_('MULTIPLY',math_('MULTIPLY',rng(attr('sh'),0.4,0.6),rng(act,0.25,0.95)),0.9),c,(0.30,0.028,0.022,1))   # a working muscle under the shorts tints the fabric
rr=nd.new('ShaderNodeMapRange'); lk.new(shf,rr.inputs['Value']); rr.inputs['To Min'].default_value=0.34; rr.inputs['To Max'].default_value=0.7
rgh=math_('SUBTRACT',rr.outputs['Result'],math_('MULTIPLY',rng(ey,0.2,0.3),0.34)); lk.new(rgh,bs.inputs['Roughness'])
try:
    lk.new(math_('MULTIPLY',is_(3),0.18),bs.inputs['Subsurface Weight']); bs.inputs['Subsurface Radius'].default_value=(0.004,0.0025,0.002); bs.inputs['Subsurface Scale'].default_value=1.0
except Exception as e: print('sss',e)
bmp=nd.new('ShaderNodeBump'); bmp.inputs['Strength'].default_value=0.32; bmp.inputs['Distance'].default_value=0.0006
nzp=nd.new('ShaderNodeTexNoise'); nzp.inputs['Scale'].default_value=2200; nzp.inputs['Detail'].default_value=5; lk.new(tco.outputs['Object'],nzp.inputs['Vector']); nzq=nd.new('ShaderNodeTexVoronoi'); nzq.inputs['Scale'].default_value=1500; lk.new(tco.outputs['Object'],nzq.inputs['Vector'])
lk.new(math_('MULTIPLY',math_('ADD',nzp.outputs['Fac'],math_('MULTIPLY',nzq.outputs['Distance'],0.8)),is_(3)),bmp.inputs['Height']); lk.new(bmp.outputs['Normal'],bs.inputs['Normal'])
REFD=os.environ.get('HEADREF') or os.path.dirname(os.path.abspath(__file__))+'/headref'; uvn=nd.new('ShaderNodeUVMap'); uvn.uv_map='uv'; texa=attr('tex')
def img(fn):
    t=nd.new('ShaderNodeTexImage'); t.image=bpy.data.images.load(REFD+'/'+fn); t.image.pack(); lk.new(uvn.outputs['UV'],t.inputs['Vector']); return t
def ist(k): return rng(math_('ABSOLUTE',math_('SUBTRACT',texa,k)),0.6,0.4)
tS=img('tex-skin.jpg'); tE=img('tex-eyes.png'); tB=img('tex-brows.png'); tL=img('tex-lashes.png'); tH=img('tex-hair.png')
c=mix(ist(1),c,tS.outputs['Color']); c=mix(ist(2),c,tE.outputs['Color']); c=mix(ist(3),c,(0.055,0.04,0.03,1)); c=mix(ist(4),c,(0.02,0.018,0.016,1))
hm=nd.new('ShaderNodeMix'); hm.data_type='RGBA'; hm.blend_type='MULTIPLY'; hm.inputs[0].default_value=1.0; hm.inputs[6].default_value=(0.16,0.11,0.075,1); lk.new(tH.outputs['Color'],hm.inputs[7]); c=mix(ist(5),c,hm.outputs[2])
def keep(k,sock,lo=None,hi=None): return math_('MULTIPLY',ist(k),math_('SUBTRACT',1.0,sock if lo is None else rng(sock,lo,hi)))
cut=math_('ADD',math_('ADD',keep(2,tE.outputs['Alpha'],0.45,0.55),keep(3,tB.outputs['Alpha'])),math_('ADD',keep(4,tL.outputs['Alpha']),keep(5,tH.outputs['Alpha'],0.28,0.42)))
ao_=nd.new('ShaderNodeAmbientOcclusion'); ao_.inputs['Distance'].default_value=0.03; ao_.samples=8
aom=nd.new('ShaderNodeMix'); aom.data_type='RGBA'; aom.blend_type='MULTIPLY'; cuf=attr('cuff'); notskin=math_('LESS_THAN',kind,2.5)
lk.new(math_('MULTIPLY',math_('SUBTRACT',math_('SUBTRACT',0.8,math_('MULTIPLY',math_('MULTIPLY',is_(1),rng(attr('groove'),0.3,0.7)),0.55)),math_('MULTIPLY',math_('MULTIPLY',tn,is_(3)),0.7)),math_('SUBTRACT',1.0,rng(texa,0.4,0.6))),aom.inputs[0])
nzc=nd.new('ShaderNodeTexNoise'); nzc.inputs['Scale'].default_value=420; nzc.inputs['Detail'].default_value=3; lk.new(tco.outputs['Object'],nzc.inputs['Vector'])
fade=rng(math_('ADD',cuf,math_('MULTIPLY',math_('SUBTRACT',nzc.outputs['Fac'],0.5),0.22)),0.12,0.88)
lk.new(math_('MULTIPLY',math_('SUBTRACT',1.0,fade),math_('SUBTRACT',1.0,cut)),bs.inputs['Alpha']); lk.new(c,aom.inputs[6]); lk.new(math_('POWER',ao_.outputs['AO'],2.0),aom.inputs[7])
lk.new(aom.outputs[2],bs.inputs['Base Color'])
gl=nd.new('ShaderNodeValue'); gl.name='glow'; gl.outputs[0].default_value=0.0
em=mix(rng(act,0.55,0.95),(0,0,0,1),(1,0.15,0.06,1)); lk.new(em,bs.inputs['Emission Color']); lk.new(gl.outputs[0],bs.inputs['Emission Strength'])
me.materials.append(mat)
bpy.ops.wm.save_as_mainfile(filepath=OUT+'/anat.blend')
print('built',nv,nf,len(bones))
