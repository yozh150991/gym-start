import bpy, sys, math, json, addon_utils
import numpy as np
from mathutils import Vector, Matrix
addon_utils.enable('cycles')
bpy.ops.wm.open_mainfile(filepath=sys.argv[1]); OUT=sys.argv[2]; PS=[float(x) for x in sys.argv[3].split(',')]
SAMPLES=int(sys.argv[4]) if len(sys.argv)>4 else 32
VIEW=sys.argv[5] if len(sys.argv)>5 else 'main'
OPT=json.loads(sys.argv[6]) if len(sys.argv)>6 else {}
S=bpy.context.scene; rig=bpy.data.objects['Rig']; body=bpy.data.objects['Body']
meta=json.load(open(sys.argv[1].rsplit('/',1)[0]+'/model.json'))
J={k:Vector(v) for k,v in meta['J'].items()}
ZH=J['root'].z; Y0=J['root'].y; F=ZH-0.52
PB=rig.pose.bones
def upd(): bpy.context.view_layer.update()
def aim(name,d):
    upd(); pb=PB[name]; M=pb.matrix.copy(); cur=(M.to_3x3()@Vector((0,1,0))).normalized()
    q=cur.rotation_difference(Vector(d).normalized())
    pb.matrix=Matrix.Translation(M.translation)@q.to_matrix().to_4x4()@M.to_3x3().to_4x4(); upd()
def rot(name,ang,axis):
    upd(); pb=PB[name]; M=pb.matrix.copy()
    ax={'X':Vector((1,0,0)),'Y':Vector((0,1,0)),'Z':Vector((0,0,1))}[axis] if isinstance(axis,str) else Vector(axis).normalized()
    pb.matrix=Matrix.Translation(M.translation)@Matrix.Rotation(ang,4,ax)@M.to_3x3().to_4x4(); upd()
def ik2(Sv,T,l1,l2,pole):
    d=T-Sv; L=min(d.length,l1+l2-1e-4); u=d.normalized(); a=(l1*l1-l2*l2+L*L)/(2*L); h=math.sqrt(max(l1*l1-a*a,0))
    pole=Vector(pole); pp=(pole-pole.dot(u)*u).normalized(); return Sv+u*a+pp*h
FING=('index','middle','ring','little')
def grip(s):
    c=Vector((0,0,0))
    for f in FING:
        for k in range(3): c+=PB['%s%d%s'%(f,k,s)].head
        c+=PB['%s2%s'%(f,s)].tail
    c=c/16; ka=(PB['index0'+s].head-PB['little0'+s].head).normalized(); hd=PB['hand'+s].tail-PB['hand'+s].head; hd=(hd-hd.dot(ka)*ka).normalized(); pn=ka.cross(hd)
    return bar_axis_point(s)      # axis of the handle the fingers wrap around
WRAP=OPT.get('wrap',[0.0,0.034,0.028])
RB=OPT.get('rbar',0.015)      # grip radius of bars and handles (30 mm, real barbell 28-29 mm)
FT=OPT.get('ft',{'index':[47,72,38],'middle':[51,76,42],'ring':[53,78,42],'little':[55,75,41]})   # power grip on a ~30 mm cylinder (MP, PIP, DIP flexion, deg)
FITC={}
def _fit_bar(s):
    """centre of the cylinder the curled fingers hold, in hand coordinates (along the hand, toward the palm)"""
    ka,u,w=hand_frame(s); m=sum((PB['%s0%s'%(f,s)].head for f in FING),Vector())/4; P=[]
    for f in ('index','middle','ring'):
        for k in range(3):
            b=PB['%s%d%s'%(f,k,s)]
            for t in ((0.5,0.75,1.0) if k==0 else (0.0,0.33,0.66,1.0)): q=b.head.lerp(b.tail,t)-m; P.append((q.dot(u),q.dot(w)))
    P=np.array(P); R=RB+OPT.get('frad',0.009); RP=RB+OPT.get('prad',0.013); best=None
    hb=PB['hand'+s]; L_=(hb.tail-hb.head).length; Q=np.array([((hb.head.lerp(hb.tail,t)-m).dot(u),(hb.head.lerp(hb.tail,t)-m).dot(w)) for t in np.linspace(0.3,1.0,8)])
    for cx in np.arange(-0.05,0.05,0.001):
        for cy in np.arange(0.0,0.07,0.001):
            d=np.hypot(P[:,0]-cx,P[:,1]-cy); dq=np.hypot(Q[:,0]-cx,Q[:,1]-cy); c=np.sum(np.clip(d-R,0,None)**2)*0.3+20*np.sum(np.clip(R-d,0,None)**2)+20*np.sum(np.clip(RP-dq,0,None)**2)+3*(np.min(dq)-RP)**2
            if best is None or c<best[0]: best=(c,cx,cy)
    return best[1],best[2]

def hand_frame(s):
    sgn=1 if s=='L' else -1
    ka=(PB['index0'+s].head-PB['little0'+s].head).normalized(); u=PB['hand'+s].tail-PB['hand'+s].head; u=(u-u.dot(ka)*ka).normalized()
    w=(Matrix.Rotation(-sgn*math.pi/2,3,ka)@u).normalized(); return ka,u,w
def bar_axis_point(s):
    ka,u,w=hand_frame(s); m=sum((PB['%s0%s'%(f,s)].head for f in FING),Vector())/4
    return m+u*WRAP[0]+w*WRAP[1]
_WRAPC={}
def wrap_fingers(s):
    sgn=1 if s=='L' else -1; ka,u,w=hand_frame(s)
    for f in FING:
        prev=0.0
        for k in range(3):      # target flexion of each joint measured from a straight finger, minus what the rest pose already has
            b=PB['%s%d%s'%(f,k,s)]; d=b.tail-b.head; a=math.atan2(d.dot(w),d.dot(u)); cur=a-prev
            rot('%s%d%s'%(f,k,s),-sgn*(math.radians(FT[f][k])-cur),ka); upd()
            b=PB['%s%d%s'%(f,k,s)]; d=b.tail-b.head; prev=math.atan2(d.dot(w),d.dot(u))
            if OPT.get('fdbg'): print('JOINT',s,f,k,'rest %.0f -> %.0f'%(math.degrees(cur),math.degrees(prev-(a-cur))))
    if 'c' not in FITC: FITC['c']=_fit_bar(s); print('BARFIT',[round(x,4) for x in FITC['c']])
    WRAP[0],WRAP[1]=FITC['c']; WRAP[2]=RB+0.016
HX=OPT.get('hx',0.07); BZ=ZH+OPT.get('bz',0.25)
BAR0=Vector((0,Y0+OPT.get('y0',-0.56),BZ)); BAR1=Vector((0,Y0+OPT.get('y1',-0.19),BZ))
SQ=OPT.get('squeeze',0.0); CURL=OPT.get('curl',(0.5,0.55,0.45)); TW=math.radians(OPT.get('twist',90)); THUMB=OPT.get('thumb',(0.6,0.5,0.5))
GR={}; ERR={}; KA={}
def pose(p):
    for pb in PB: pb.matrix_basis=Matrix.Identity(4)
    upd()
    lean=math.radians(11+(-6-11)*p)
    rot('pelvis',lean*0.45,'X')
    for b in('spine1','spine2','spine3'): rot(b,lean*0.55/3,'X')
    rot('chest',math.radians(-4*p),'X')
    rot('neck',-lean*0.5,'X'); rot('head',-lean*0.4+math.radians(5*(p-0.45)),'X')
    bar=BAR0.lerp(BAR1,p)
    for sgn,s in((1,'L'),(-1,'R')):
        rot('clav'+s,math.radians(sgn*(-9+21*p)),'Z'); rot('clav'+s,-sgn*math.radians(3.5*(1-p)),'Y')
        hipp=PB['thigh'+s].head.copy(); ank=Vector((sgn*0.11,Y0-0.72,ZH-0.14))
        k=ik2(hipp,ank,PB['thigh'+s].bone.length,PB['shin'+s].bone.length,(sgn*0.1,0,1)); aim('thigh'+s,k-hipp); aim('shin'+s,ank-PB['shin'+s].head)
        aim('foot'+s,(0,-0.36,0.93))
        sh=PB['upper'+s].head.copy(); lu=PB['upper'+s].bone.length; lf=(PB['fore3'+s].bone.tail_local-PB['fore1'+s].bone.head_local).length
        gp=bar+Vector((sgn*HX,0,0)); dd=(gp-sh).normalized().lerp(Vector((0,-1,0)),p).normalized(); wr=gp-dd*0.07
        for it in range(7):
            for b in ('fore1','fore2','fore3','hand')+tuple('%s%d'%(f,k) for f in FING+('thumb',) for k in range(3)): PB[b+s].matrix_basis=Matrix.Identity(4)
            e=ik2(sh,wr,lu,lf,(sgn*0.40,0.75,-0.6)); aim('upper'+s,e-sh); aim('fore1'+s,wr-PB['fore1'+s].head)
            fd=(wr-PB['fore1'+s].head).normalized()
            for b in ('fore1','fore2','fore3'): rot(b+s,sgn*TW/3,fd)
            ka=(PB['index0'+s].head-PB['little0'+s].head).normalized()
            wrap_fingers(s)
            upd(); g_=grip(s); i1=PB['index1'+s]; tm=(i1.head+i1.tail)/2
            T=tm.copy()
            t0=PB['thumb0'+s]; d0=(t0.tail-t0.head).normalized(); aim('thumb0'+s,d0.lerp((T-t0.head).normalized(),0.5))
            t1=PB['thumb1'+s]; S1=t1.head.copy()
            _k,_u,_w=hand_frame(s); TAU=2*math.pi; Lt=t1.bone.length+PB['thumb2'+s].bone.length
            def _an(P): d=P-g_; return math.atan2(d.dot(_w),d.dot(_u))
            i0_=PB['index0'+s]; i1m=PB['index1'+s]; i2_=PB['index2'+s]; aS=_an(S1); aP=_an((i0_.head+i0_.tail)/2); aF=_an((i2_.head+i2_.tail)/2); aM=_an((i1m.head+i1m.tail)/2)
            dr=1 if (aM-aP)%TAU<(aF-aP)%TAU else -1
            RT=RB+OPT.get('trad',0.015); kz=((PB['index0'+s].head+PB['middle0'+s].head)/2-g_).dot(ka)
            for kk in range(int(OPT.get('tstart',2)),72):
                at=aF+dr*math.radians(5*kk); T=g_+(_u*math.cos(at)+_w*math.sin(at))*RT+ka*kz
                if (T-S1).length<=0.97*Lt: break
            for _z in range(15):      # use the slack: slide the tip diagonally toward the middle finger so the thumb lies snug instead of bulging
                if (T-S1).length>=0.95*Lt: break
                T=T-ka*0.001
            mid=aS+((at-aS)%TAU)/2 if ((aP-aS)%TAU>(at-aS)%TAU) else aS-((aS-at)%TAU)/2
            pl_=_u*math.cos(mid)+_w*math.sin(mid); e=ik2(S1,T,t1.bone.length,PB['thumb2'+s].bone.length,pl_); aim('thumb1'+s,e-S1); aim('thumb2'+s,T-PB['thumb2'+s].head)
            upd(); err=gp-grip(s)
            if err.length<0.001: break
            wr=wr+err
        GR[s]=grip(s); ERR[s]=(gp-GR[s]).length; KA[s]=(PB['index0'+s].head-PB['little0'+s].head).normalized()
    upd(); return GR['L'].copy(),GR['R'].copy()
# ---------- activation
pid=np.zeros(len(body.data.vertices),np.int32); body.data.attributes['pid'].data.foreach_get('value',pid)
PRIM=('latissimus dorsi','transverse part of','ascending part of','rhomboid','spinal part of','teres major')
SEC=('biceps brachii','brachialis','brachioradialis','infraspinatus','teres minor','descending part of')
lv=np.zeros(len(meta['parts']),np.float32)
for i,n in enumerate(meta['parts']):
    if any(k in n for k in PRIM) and ('trapezius' in n or 'deltoid' in n or 'part of' not in n): lv[i]=1.0
    elif any(k in n for k in SEC) and ('trapezius' in n or 'part of' not in n): lv[i]=0.5
body.data.attributes['act'].data.foreach_set('value',lv[pid])
# ---------- machine
def mat(name,col,rough=0.5,metal=0.0):
    m=bpy.data.materials.new(name); m.use_nodes=True; b=m.node_tree.nodes['Principled BSDF']
    b.inputs['Base Color'].default_value=(*col,1); b.inputs['Roughness'].default_value=rough; b.inputs['Metallic'].default_value=metal; return m
STEEL=mat('steel',(0.62,0.63,0.65),0.35,0.85); PAD=mat('pad',(0.02,0.02,0.022),0.55); PLATE=mat('plate',(0.045,0.045,0.05),0.4,0.6)
FLOOR=mat('floor',(0.80,0.80,0.80),0.6); CAB=mat('cable',(0.02,0.02,0.02),0.5); REDM=mat('pin',(0.8,0.1,0.05),0.4)
def box(name,c,size,m,rot_=None):
    bpy.ops.mesh.primitive_cube_add(size=1,location=c); o=bpy.context.object; o.name=name; o.scale=size
    if rot_: o.rotation_euler=rot_
    o.data.materials.append(m); bv=o.modifiers.new('b','BEVEL'); bv.width=0.008; bv.segments=2; return o
def cyl(name,a,b,r,m):
    a=Vector(a); b=Vector(b); d=b-a
    bpy.ops.mesh.primitive_cylinder_add(radius=r,depth=d.length,location=(a+b)/2,vertices=24); o=bpy.context.object; o.name=name
    o.rotation_euler=d.to_track_quat('Z','Y').to_euler(); o.data.materials.append(m); o['len0']=d.length
    for pl in o.data.polygons: pl.use_smooth=True
    return o
def setcyl(o,a,b):
    a=Vector(a); b=Vector(b); d=b-a; o.location=(a+b)/2; o.scale=(1,1,d.length/o['len0']); o.rotation_euler=d.to_track_quat('Z','Y').to_euler()
SY=Y0+0.02
box('seat',(0,SY,F+0.385),(0.36,0.44,0.075),PAD); box('seatpost',(0,SY,F+0.27),(0.07,0.07,0.17),STEEL)
box('rail',(0,Y0-0.72,F+0.17),(0.08,2.3,0.06),STEEL)
for y in(0.34,-1.78):
    box('foot',(0,Y0+y,F+0.025),(0.6,0.07,0.05),STEEL); box('leg',(0,Y0+y,F+0.09),(0.06,0.06,0.13),STEEL)
FPM=mat('fpm',(0.42,0.43,0.45),0.5,0.3)
for sx in(1,-1): box('fp',(sx*0.11,Y0-0.80,ZH-0.07),(0.15,0.025,0.36),FPM,(math.radians(21),0,0))
box('fpbar',(0,Y0-0.83,ZH-0.13),(0.40,0.04,0.04),STEEL); box('fppost',(0,Y0-0.83,(F+0.2+ZH-0.13)/2),(0.05,0.05,ZH-0.13-F-0.2),STEEL)
TY=Y0-1.62
for sx in(1,-1):
    cyl('up',(sx*0.22,TY,F),(sx*0.22,TY,F+1.95),0.028,STEEL); cyl('rod',(sx*0.09,TY,F+0.1),(sx*0.09,TY,F+1.9),0.01,STEEL)
box('top',(0,TY,F+1.95),(0.54,0.12,0.07),STEEL); box('base',(0,TY,F+0.05),(0.54,0.2,0.1),STEEL)
NPL=12; MOV=5; PH=0.042; plates=[]
for i in range(NPL): plates.append(box('pl',(0,TY,F+0.12+PH*i+PH/2),(0.3,0.13,PH-0.006),PLATE))
pin=cyl('pin',(0.15,TY,F+0.12+PH*(NPL-MOV)+PH/2),(0.21,TY,F+0.12+PH*(NPL-MOV)+PH/2),0.012,REDM)
PZ=BZ; PY=Y0-1.32
cyl('pul',(-0.02,PY,PZ-0.055),(0.02,PY,PZ-0.055),0.055,STEEL); box('pulpost',(0,PY,(F+0.2+PZ-0.055)/2),(0.05,0.05,PZ-0.055-F-0.2),STEEL)
cyl('pul2',(-0.02,TY+0.16,F+1.84),(0.02,TY+0.16,F+1.84),0.055,STEEL); cyl('pul3',(-0.02,TY,F+1.84),(0.02,TY,F+1.84),0.055,STEEL)
box('pularm',(0,TY+0.08,F+1.9),(0.04,0.22,0.03),STEEL)
cyl('c2',(0,PY+0.055,PZ-0.055),(0,TY+0.16+0.055,F+1.84),0.004,CAB)
hL=cyl('hL',(0,0,0),(0,0,0.13),RB,PAD); hR=cyl('hR',(0,0,0),(0,0,0.13),RB,PAD)
links=[cyl('lk%d'%i,(0,0,0),(0,0,0.1),0.006,STEEL) for i in range(4)]
c1=cyl('c1',(0,0,0),(0,0,1),0.005,CAB); c3=cyl('c3',(0,0,0),(0,0,1),0.005,CAB)
BOLT=mat('bolt',(0.18,0.18,0.19),0.3,0.9); RUB=mat('rub',(0.03,0.03,0.03),0.8)
def bolt(p,ax=(1,0,0),r=0.013):
    p=Vector(p); a=Vector(ax).normalized()*0.008; cyl('bolt',p-a,p+a,r,BOLT)
for y in (0.34,-1.78):
    for sx in (1,-1):
        box('cap',(sx*0.30,Y0+y,F+0.025),(0.045,0.08,0.056),RUB); bolt((sx*0.05,Y0+y,F+0.052),(0,0,1))
for sx in (1,-1):
    bolt((sx*0.042,SY,F+0.33)); bolt((sx*0.042,Y0-0.83,ZH-0.13)); bolt((sx*0.042,Y0-0.4,F+0.17)); bolt((sx*0.042,Y0-1.2,F+0.17))
    bolt((sx*0.25,TY,F+1.95),(1,0,0)); bolt((sx*0.25,TY,F+0.05),(1,0,0))
for (py,pz) in ((PY,PZ-0.055),(TY+0.16,F+1.84),(TY,F+1.84)): cyl('hub',(-0.032,py,pz),(0.032,py,pz),0.014,BOLT)
box('piping',(0,SY,F+0.385),(0.368,0.448,0.012),mat('pip',(0.09,0.09,0.10),0.5))
box('plateguard',(0,TY-0.075,F+1.0),(0.36,0.008,1.7),mat('guard',(0.5,0.52,0.55),0.2,0.2))
bpy.ops.mesh.primitive_plane_add(size=60,location=(0,0,F)); bpy.context.object.data.materials.append(FLOOR); bpy.context.object.is_shadow_catcher=True; S.render.film_transparent=True
w=bpy.data.worlds.new('w'); S.world=w; w.use_nodes=True; bg=w.node_tree.nodes['Background']; bg.inputs[0].default_value=(1,1,1,1); bg.inputs[1].default_value=OPT.get('world',0.34)
def look(o,frm,to): o.location=frm; o.rotation_euler=(Vector(to)-Vector(frm)).to_track_quat('-Z','Y').to_euler()
def light(frm,to,e,size,col=(1,1,1)):
    l=bpy.data.lights.new('l','AREA'); l.energy=e; l.size=size; l.color=col; o=bpy.data.objects.new('l',l); S.collection.objects.link(o); look(o,frm,to)
tgt=(0,Y0-0.5,F+0.8)
light((3.1,Y0+1.5,F+3.0),tgt,OPT.get('key',105),0.9); light((-2.5,Y0-1.5,F+2.6),tgt,15,3); light((0.2,Y0+1.3,F+3.6),(0,Y0,F+0.9),55,1.2); light((-2.4,Y0-2.4,F+2.0),(0,Y0-0.1,F+1.0),OPT.get('rim',110),0.9)
cam=bpy.data.cameras.new('c'); co=bpy.data.objects.new('c',cam); S.collection.objects.link(co); S.camera=co
if VIEW=='main': cam.lens=OPT.get('lens',86); look(co,(2.55,Y0+2.45,F+1.6),(0.0,Y0+OPT.get('ty',-0.36),F+OPT.get('tz',0.83)))
elif VIEW=='back': cam.lens=120; look(co,(2.55,Y0+2.45,F+1.6),(0.0,Y0-0.05,F+0.95))
elif VIEW=='side': cam.lens=60; look(co,(4.2,Y0-0.6,F+0.9),(0,Y0-0.6,F+0.75))
elif VIEW=='q34': cam.lens=60; look(co,(-2.6,Y0-2.6,F+1.6),(0,Y0-0.35,F+0.8))
elif VIEW=='front': cam.lens=60; look(co,(-1.6,Y0-3.2,F+1.5),(0,Y0-0.3,F+0.8))
S.render.engine='CYCLES'; S.cycles.device='CPU'; S.cycles.samples=SAMPLES; S.cycles.use_denoising=True; S.cycles.transparent_max_bounces=64; S.cycles.max_bounces=max(S.cycles.max_bounces,12); S.cycles.max_bounces=4
S.render.resolution_x=640; S.render.resolution_y=420; S.view_settings.view_transform='Standard'
glow=body.data.materials[0].node_tree.nodes['glow']
if OPT.get('nocloth'):
    _k=np.zeros(len(body.data.vertices),np.float32); body.data.attributes['kind'].data.foreach_get('value',_k)
    _c=np.zeros(len(_k),np.float32); body.data.attributes['cuff'].data.foreach_get('value',_c); _c[np.abs(_k-4)<0.5]=1.0; body.data.attributes['cuff'].data.foreach_set('value',_c)
g0l,g0r=pose(0.0); YS=((g0l+g0r)/2).y
MODEL_DIR=sys.argv[1].rsplit('/',1)[0]
if OPT.get('check'): exec(open(MODEL_DIR+'/collide.py').read())
for i,p in enumerate(PS):
    gl_,gr_=pose(p); b=(gl_+gr_)/2
    for o,g,s in ((hL,gl_,'L'),(hR,gr_,'R')): setcyl(o,g-KA[s]*0.065,g+KA[s]*0.065)
    apex=b+Vector((0,-0.13,0))
    ends=[gl_+KA['L']*0.065,gl_-KA['L']*0.065,gr_+KA['R']*0.065,gr_-KA['R']*0.065]
    for o,e in zip(links,ends): setcyl(o,e,apex)
    setcyl(c1,apex,(0,PY,PZ))
    lift=max(0.0,b.y-YS)
    for k,o in enumerate(plates):
        if k>=NPL-MOV: o.location.z=F+0.12+PH*k+PH/2+lift
    pin.location.z=F+0.12+PH*(NPL-MOV)+PH/2+lift
    setcyl(c3,(0,TY,F+1.84-0.055),(0,TY,F+0.12+PH*NPL+lift))
    glow.outputs[0].default_value=OPT.get('glow',0.07)*p
    if 'breath' in body.modifiers: body.modifiers['breath'].strength=OPT.get('breath',0.0045)*(1-p)
    print('grip err',p,{k:round(v,4) for k,v in ERR.items()},'bar',tuple(round(x,3) for x in b))
    if VIEW=='h1': cam.lens=120; look(co,gl_+Vector((0.7,-0.75,0.55)),gl_)
    if VIEW=='h2': cam.lens=120; look(co,gl_+Vector((-0.9,-0.5,0.35)),gl_)
    if VIEW=='h3': cam.lens=120; look(co,gl_+Vector((0.75,0.75,0.5)),gl_)
    if VIEW=='h4': cam.lens=120; look(co,gl_+Vector((0.1,-1.1,-0.1)),gl_)
    if VIEW=='d1': cam.lens=70; look(co,b+Vector((1.0,-0.9,0.75)),b)
    if VIEW=='d2': cam.lens=70; look(co,b+Vector((-1.3,-0.25,0.3)),b)
    if VIEW=='d3': cam.lens=60; look(co,b+Vector((0.0,-0.9,1.1)),b)
    if OPT.get('check'):
        bpy.context.view_layer.update(); collide('seated_row p=%.2f'%p); continue
    S.render.filepath='%s/%s_%03d.png'%(OUT,VIEW,i); bpy.ops.render.render(write_still=True)
    print('rendered',i,p)
