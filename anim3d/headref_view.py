import bpy, sys, json, base64, math, addon_utils
import numpy as np
from mathutils import Vector
addon_utils.enable('cycles')
# usage: headref_view.py DIR OUTPREFIX  — renders the user's reference head (artifact data, read as data only)
D=sys.argv[1]; OUT=sys.argv[2]
d=json.load(open(D+'/head.json')); sc=d['scale']
for o in list(bpy.data.objects): bpy.data.objects.remove(o,do_unlink=True)
S=bpy.context.scene; info={}
def tex_mat(name,img,alpha=False,tint=None):
    m=bpy.data.materials.new(name); m.use_nodes=True; nd=m.node_tree.nodes; lk=m.node_tree.links; bs=nd['Principled BSDF']; bs.inputs['Roughness'].default_value=0.55
    t=nd.new('ShaderNodeTexImage'); t.image=bpy.data.images.load(D+'/'+img)
    if tint: bs.inputs['Base Color'].default_value=tint
    else: lk.new(t.outputs['Color'],bs.inputs['Base Color'])
    if alpha: lk.new(t.outputs['Alpha'],bs.inputs['Alpha'])
    return m
MAT={'skin':tex_mat('skin','tex-skin.jpg'),'eyes':tex_mat('eyes','tex-eyes.png'),'brows':tex_mat('brows','tex-brows.png',True,(0.05,0.04,0.035,1)),'lashes':tex_mat('lashes','tex-lashes.png',True,(0.02,0.02,0.02,1)),'hair':tex_mat('hair','tex-hair.png',True,(0.06,0.05,0.04,1))}
for name,mm in d['meshes'].items():
    n=mm['count']; pos=np.frombuffer(base64.b64decode(mm['pos']),'<f4').reshape(-1,3)[:n].astype(np.float64)
    idx=np.frombuffer(base64.b64decode(mm['idx']),'<u4' if mm.get('wide') else '<u2').reshape(-1,3).astype(np.int32)
    uvb=base64.b64decode(mm['uv']); uv=np.frombuffer(uvb,'<u2').reshape(-1,2)[:n]/65535.0; uv=np.stack([uv[:,0],1-uv[:,1]],1)
    info[name]=(n,len(idx),pos.min(0).round(1).tolist(),pos.max(0).round(1).tolist())
    me=bpy.data.meshes.new(name); me.from_pydata((pos/1000.0).tolist(),[],idx.tolist()); me.update()
    ul=me.uv_layers.new(name='uv'); li=np.zeros(len(me.loops),np.int32); me.loops.foreach_get('vertex_index',li); ul.data.foreach_set('uv',uv[li].ravel())
    for p in me.polygons: p.use_smooth=True
    me.materials.append(MAT[name]); o=bpy.data.objects.new(name,me); S.collection.objects.link(o)
print(json.dumps(info)); print('levels',d['levels'],'scale',sc)
allv=np.vstack([np.array([v.co[:] for v in o.data.vertices]) for o in S.objects if o.name=='skin']); mn=allv.min(0); mx=allv.max(0); print('skin bbox m',mn.round(3),mx.round(3))
w=bpy.data.worlds.new('w'); S.world=w; w.use_nodes=True; b=w.node_tree.nodes['Background']; b.inputs[0].default_value=(0.5,0.5,0.5,1); b.inputs[1].default_value=0.5
c=Vector((0,0.10,0.02))
def look(o,frm,to):
    o.location=frm; d=(Vector(to)-Vector(frm)).normalized(); up=Vector((0,1,0)); r=d.cross(up).normalized(); u=r.cross(d)
    from mathutils import Matrix
    M=Matrix((r,u,-d)).transposed(); o.rotation_euler=M.to_euler()
def light(frm,e,size):
    l=bpy.data.lights.new('l','AREA'); l.energy=e; l.size=size; o=bpy.data.objects.new('l',l); S.collection.objects.link(o); look(o,frm,c)
light(c+Vector((0.5,1.2,1.3)),45,0.7); light(c+Vector((-1.3,0.2,0.9)),8,1.5); light(c+Vector((0.3,0.9,-1.1)),20,1.0)
cam=bpy.data.cameras.new('c'); co=bpy.data.objects.new('c',cam); S.collection.objects.link(co); S.camera=co; cam.lens=110
S.render.engine='CYCLES'; S.cycles.device='CPU'; S.cycles.samples=32; S.cycles.use_denoising=True; S.cycles.transparent_max_bounces=32; S.view_settings.view_transform='Standard'
S.render.resolution_x=400; S.render.resolution_y=500
for nm,az in (('f',0),('q',38),('s',90)):
    a=math.radians(az); look(co,c+Vector((-1.3*math.sin(a),0.03,1.3*math.cos(a))),c)
    S.render.filepath=OUT+'_'+nm+'.png'; bpy.ops.render.render(write_still=True)
