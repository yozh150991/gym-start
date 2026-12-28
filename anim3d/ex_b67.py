# batch 68: plyometric jumps — standing long jump, hurdle hops, cone hops (front, lateral), side long jump, lateral bound, diagonal bound, bench jump, lateral box jump, single-leg lateral hop.  Cyclic
CONE=mat('cone',(0.80,0.17,0.02),0.55); CONEB=mat('coneb',(0.75,0.75,0.75),0.6)

def _cone(h=0.23):
    e=group('cone'); bpy.ops.mesh.primitive_cone_add(radius1=0.075,radius2=0.018,depth=h,location=(0,0,h/2+0.012),vertices=32); o=bpy.context.object; o.name='cn'; o.data.materials.append(CONE); bpy.ops.object.shade_smooth(); attach(o,e); attach(box('cnb',(0,0,0.007),(0.19,0.19,0.014),CONE,bev=0.004),e)
    r=0.075-0.057*0.55; bpy.ops.mesh.primitive_cone_add(radius1=r+0.0085,radius2=r-0.0045,depth=h*0.20,location=(0,0,h*0.50+0.012),vertices=32); o=bpy.context.object; o.name='cnr'; o.data.materials.append(CONEB); bpy.ops.object.shade_smooth(); attach(o,e); return e

def _pput(o,d,x,y0,back=-1.70,front=2.60):
    """a prop d metres in front of the athlete: it enters the picture from outside the frame and shrinks away over the last 0.35 m of the track (nothing pops in or out)"""
    k=smooth(max(0.0,min(1.0,(d-back)/0.35))); o.location=(x,y0-d,TZ if back<d<front and k>0.01 else -3); o.scale=(max(k,0.01),)*3

def _hurdle(h=0.30,w=0.80):
    e=group('hurdle'); attach(cyl('hdb',(-w/2,0,h),(w/2,0,h),0.016,CONE),e)
    for sx in (1,-1): attach(cyl('hdp',(sx*w/2,0,h+0.004),(sx*w/2,0,0.02),0.014,CONEB),e); attach(cyl('hdf',(sx*w/2,-0.14,0.014),(sx*w/2,0.14,0.014),0.013,CONEB),e)
    return e

def _pput_x(o,d,lim=1.75):
    k=smooth(max(0.0,min(1.0,(lim-abs(d))/0.30))); o.location=(d,Y0-0.12,TZ if k>0.01 else -3); o.scale=(max(k,0.01),)*3

def _bench_prop(h=0.36):
    e=group('benchp'); attach(box('bpt',(0,0,h-0.035),(1.05,0.28,0.07),PAD,bev=0.02),e)
    for sx in (1,-1): attach(box('bpl',(sx*0.40,0,(h-0.07)/2),(0.05,0.05,h-0.07),STEEL),e); attach(box('bpf',(sx*0.40,0,0.018),(0.06,0.34,0.036),STEEL),e)
    return e

def _track_x(SP,gap=0.45,w=1.00,x0=-1.80,x1=1.80):
    """the turf strip for sideways travel (toward +x): lines run front to back and move toward -x by SP per cycle"""
    box('trk',((x0+x1)/2,Y0-0.12,TZ/2),(x1-x0,w,TZ),TRACK,bev=0.004); m=max(1,round(SP/gap)); g=SP/m; n=int((x1-x0)/g)+2; ln=[box('tkl%d'%i,(0,0,-1),(0.022,w-0.06,0.002),TLINE,bev=0.0005) for i in range(n)]
    def scr(u):
        for i,o in enumerate(ln): x=x1-(i*g+SP*u)%(n*g); o.location=(x,Y0-0.12,TZ+0.0006 if x0+0.03<x<x1-0.03 else -1)
    return scr

HOPQ=[(0.0,0.14),(0.17,0.60),(0.36,-0.05),(0.52,0.02),(0.86,0.02)]; HOPD=[(0.0,-0.06),(0.18,-0.12),(0.38,-0.17),(0.62,-0.08),(0.85,-0.03)]; HOPL=[(0.0,0.30),(0.09,0.02),(0.22,0.05),(0.37,1.0),(0.55,0.75),(0.85,0.40)]; HOPA=[(0.0,12),(0.18,-34),(0.40,48),(0.56,78),(0.80,38)]
LJQ=[(0.0,0.0),(0.06,0.0),(0.24,0.72),(0.29,0.72),(0.40,-0.05),(0.56,0.02),(0.64,0.40),(0.74,0.85),(0.96,0.0),(1.0,0.0)]; LJB=[(0.0,0.0),(0.24,0.02),(0.40,0.22),(0.64,0.80),(0.78,0.96),(0.92,1.0),(1.0,1.0)]; LJL=[(0.0,0.0),(0.28,0.0),(0.40,1.0),(0.52,0.45),(0.62,-0.22),(0.70,0.0),(1.0,0.0)]; LJA=[(0.0,4),(0.08,22),(0.27,-48),(0.41,105),(0.50,130),(0.66,62),(0.80,40),(0.96,4),(1.0,4)]

def _jumpbody(px,py,q,rise,arm_a,elb=34,lean=9,tilt=0.0,armo=0.12):
    reset(); move('pelvis',(px,py+0.14*max(0,q),TZ+0.812-0.34*q+rise)); rot('pelvis',R(lean+30*max(0,q)),'X')
    if tilt: rot('pelvis',R(tilt),'Y')
    rot('chest',R(-6*max(0,q)),'X'); rot('neck',R(-lean*0.6-18*max(0,q)),'X')

def _jumparms(a,elb=34,out=0.40):
    upd()
    for sgn,s in ((1,'L'),(-1,'R')): _swing_arm(s,sgn,a,elb+0.25*max(0,a),inw=-0.14+0.16*max(0.0,min(1.0,a/60)),out=out-0.16*max(0.0,min(1.0,a/90)))

def _two_foot(S,H,tuck,lateral=False,long=False,xw=0.135,props=None,gap=0.45):
    """both feet jump forward (or sideways) by S metres per cycle over obstacles that scroll past; long = one full standing jump with a pause, otherwise continuous rebounds (t = 0 is the landing)"""
    OPT.setdefault('hinge',1); scr=_track(S,gap=gap,w=1.15) if not lateral else _track_x(S,gap=gap); T0,T1=(0.40,0.64) if long else (0.38,1.0); obs=[props() for _ in range(8)] if props else []
    def pose(p):
        t=p%1.0
        if long: q=_keys(LJQ,t); b=_keys(LJB,t); hl=_keys(LJL,t); a=_keys(LJA,t); W=S*_keys([(0.0,0.0),(0.16,0.0),(0.84,1.0),(1.0,1.0)],t)
        else: q=_per(HOPQ,t); b=t+_per(HOPD,t); hl=max(0.0,_per(HOPL,t)); a=_per(HOPA,t); W=S*t
        v=(t-T0)/(T1-T0); fl=0<v<1; f=smooth(v)*0.6+v*0.4 if fl else (0.0 if t<=T0 else 1.0); par=4*v*(1-v) if fl else 0.0; lf=H*par; tk=tuck*par; reach=(0.16*math.sin(math.pi*min(1,max(0,(v-0.35)/0.65)))**1 if fl else 0.0) if long and not lateral else 0.0
        db=S*b-W; df=S*f-W; tilt=(8*par*(0.5-v)*2 if fl else 0)*(1 if lateral else 0)-(6*max(0,q) if lateral and t<T0 else 0)
        px,py=(0.0,Y0+0.0-db) if not lateral else (db,Y0+0.0); _jumpbody(px,py,q,lf-tk,a,lean=(9 if not long else 12) if not lateral else 7,tilt=-tilt)
        fz=TZ+BZ0+lf; pit=-50*hl if hl>=0 else -60*hl
        for sgn,s in ((1,'L'),(-1,'R')):
            an=-R(pit); own=Vector((sgn*0.10,-math.cos(an),-math.sin(an))); bx,by=(sgn*xw,Y0-0.145-df-reach) if not lateral else (df+sgn*xw,Y0-0.145); _ball_leg(s,sgn,(bx,by,fz),pit,x_out=0.12,pole=(0.22,-1,0.2),toe=tuple(own.lerp(Vector((sgn*0.10,-1,0)),1.0 if (lf<=1e-4 and pit<=0) else 0.25)))
        _jumparms(a)
        if OPT.get('gdbg'): print('JP %.3f q %.2f lf %.2f'%(t,q,lf),[(s,round((PB['foot'+s].head-PB['thigh'+s].head).length,3)) for s in 'LR'])
        return dict(W=W)
    def update(st_,p):
        W=st_['W']; scr(W/S)
        for i,o in enumerate(obs): d=(i-3.5)*S-W; _pput(o,d,0,Y0-0.10,back=-1.35) if not lateral else _pput_x(o,d)
    return dict(F=0.0,pose=pose,update=update,cam=tuple(OPT.get('tf_cam',((2.85,Y0-1.90,1.35),(0.0,Y0-0.05,0.92),33) if not lateral else ((0.85,Y0-3.45,1.35),(0.0,Y0-0.05,0.92),33))))
JP=('rectus femoris','vastus'); JS=('gluteus maximus','long head of biceps femoris','semitendinosus','semimembranosus','gastrocnemius','soleus'); JA=('adductor magnus','adductor longus','adductor brevis','gracilis')

@ex
def standing_long_jump():
    # Standing_Long_Jump: big arm swing and a countermovement, jump forward as far as possible, land with the feet in front and sink into the landing
    activate(JP,JS); return _two_foot(1.55,0.24,0.10,long=True,gap=0.52)
@ex
def hurdle_hops():
    # Hurdle_Hops: both feet over a row of low hurdles, arms swing, soft landing and an immediate rebound
    activate(('long head of biceps femoris','semitendinosus','semimembranosus'),JP+('gluteus maximus','gastrocnemius','soleus','gluteus medius')+JA[:2]); return _two_foot(1.20,0.46,0.20,props=lambda:_hurdle(0.28),gap=0.40)
@ex
def front_cone_hops():
    # Front_Cone_Hops_(or_hurdle_hops)
    activate(JP,JS); return _two_foot(0.80,0.36,0.13,props=_cone,gap=0.40)
@ex
def lateral_cone_hops():
    # Lateral_Cone_Hops: sideways over the cones
    activate(JA,('gluteus medius','gluteus maximus')+JP+JS[1:]); return _two_foot(0.72,0.36,0.13,lateral=True,props=_cone,xw=0.075,gap=0.36)
@ex
def side_standing_long_jump():
    # Side_Standing_Long_Jump: countermovement, then as far to the side as possible, facing the same way
    activate(JP,JS); return _two_foot(1.20,0.22,0.08,lateral=True,long=True,gap=0.40)
@ex
def bench_jump():
    # Bench_Jump: short squat with the arms back, jump over the bench, land with bent knees
    activate(JP,JS); OPT.setdefault('tf_cam',((3.05,Y0-1.95,1.45),(0.0,Y0-0.05,1.05),31)); return _two_foot(1.95,0.60,0.30,long=True,props=_bench_prop,gap=0.4875)

@ex
def lateral_bound():
    # Lateral_Bound: from one leg to the other, side to side; land in a quarter squat on the outside leg, the free leg behind, push off at once
    OPT.setdefault('hinge',1); activate(JA,('gluteus medius','gluteus maximus')+JP+JS[1:]); XF=0.52; scr=_track_x(0.90,gap=0.45,w=1.10); scr(0.0)
    BX=[(0.0,0.40),(0.14,0.455),(0.30,0.34),(0.50,-0.40),(0.64,-0.455),(0.80,-0.34)]; Q=[(0.0,0.20),(0.14,0.62),(0.31,0.06),(0.40,0.0),(0.50,0.20),(0.64,0.62),(0.81,0.06),(0.90,0.0)]
    FX=[(0.0,XF),(0.08,XF),(0.16,XF),(0.24,XF),(0.30,XF),(0.42,0.16),(0.54,-0.20),(0.68,-0.27),(0.82,-0.05),(0.93,0.42)]; FY=[(0.0,0.0),(0.10,0.0),(0.20,0.0),(0.30,0.0),(0.42,0.10),(0.55,0.27),(0.68,0.30),(0.82,0.14),(0.93,0.02)]; FZ=[(0.0,0.0),(0.08,0.0),(0.22,0.0),(0.30,0.01),(0.42,0.14),(0.56,0.15),(0.70,0.17),(0.82,0.16),(0.93,0.05)]; FP=[(0.0,-8),(0.08,0),(0.18,0),(0.30,-34),(0.42,-45),(0.58,-55),(0.72,-48),(0.90,-14)]
    def pose(p):
        t=p%1.0; q=_per(Q,t); x=_per(BX,t); air=0.075*max(0.0,math.sin(2*math.pi*((t-0.31)%0.5)/0.38)) if (t-0.31)%0.5<0.19 else 0.0; reset(); move('pelvis',(x,Y0+0.02+0.12*q,TZ+0.795-0.30*q+air)); rot('pelvis',R(12+26*q),'X'); rot('pelvis',R(-7*x/0.45),'Y'); rot('chest',R(-6*q),'X'); rot('neck',R(-8-14*q),'X')
        for sgn,s,ph in ((1,'L',0.0),(-1,'R',0.5)):
            u=(t+ph)%1.0; f=_per(FP,u); an=-R(f); own=Vector((sgn*0.08,-math.cos(an),-math.sin(an))); z=max(0.0,_per(FZ,u)); st_=u<0.31; _ball_leg(s,sgn,(sgn*_per(FX,u),Y0-0.145+_per(FY,u),TZ+BZ0+z),f,x_out=0.10,pole=(0.22 if st_ else 0.05,-1,0.2),toe=tuple(own.lerp(Vector((sgn*0.08,-1,0)),1.0 if st_ and f<=0 else 0.3)))
        upd(); w=x/0.45
        for sgn,s in ((1,'L'),(-1,'R')): _swing_arm(s,sgn,6-sgn*w*34,58,inw=-0.02,out=0.38)
        if OPT.get('gdbg'): print('LB %.3f'%t,[(s,round((PB['foot'+s].head-PB['thigh'+s].head).length,3)) for s in 'LR'])
        return {}
    return dict(F=0.0,pose=pose,update=lambda st_,p:None,cam=tuple(OPT.get('lb_cam',((0.85,Y0-3.45,1.35),(0.0,Y0-0.02,0.86),33))))

@ex
def alternate_leg_diagonal_bound():
    # Alternate_Leg_Diagonal_Bound: long bounds forward and to the side from leg to leg, the free knee drives up, a line on the ground shows the middle
    OPT.setdefault('hinge',1); activate(JP,JS+('gluteus medius','adductor magnus','adductor longus')); SP=2.05; scr=_track(SP,gap=0.5125,w=1.45,y0=-1.95,y1=1.45); box('mid',(0,Y0-0.25,TZ+0.0008),(0.035,3.36,0.0012),TLINE,bev=0.0003); sf=0.27; TR=SP*sf; YF=-0.37; YK=[(i*sf/4,YF+TR*i/4) for i in range(5)]+[(0.40,0.36),(0.54,0.13),(0.70,-0.26),(0.87,-0.44)]
    ZK=[(0.0,0.006),(0.05,0.0),(0.15,0.0),(0.27,0.010),(0.40,0.26),(0.54,0.36),(0.70,0.40),(0.87,0.17)]; PK=[(0.0,2),(0.05,0),(0.14,-4),(0.27,-54),(0.40,-80),(0.54,-62),(0.70,-14),(0.87,6)]; XK=[(0.0,0.33),(0.07,0.33),(0.14,0.33),(0.21,0.33),(0.27,0.33),(0.42,0.19),(0.56,-0.02),(0.70,-0.05),(0.87,0.22)]
    def pose(p):
        t=p%1.0; c=math.cos(4*math.pi*(t-0.385)); x=0.215*math.cos(2*math.pi*(t-0.135)); w=math.cos(2*math.pi*(t-0.02)); reset(); move('pelvis',(x,Y0-0.03,TZ+0.785+0.060*c)); rot('pelvis',R(9),'X'); rot('pelvis',R(5*math.sin(2*math.pi*(t-0.135))),'Y'); rot('pelvis',R(-6*w),'Z'); rot('spine2',R(7*w),'Z'); rot('chest',R(5*w),'Z'); rot('neck',R(-7),'X'); rot('neck',R(-6*w),'Z')
        for sgn,s,ph in ((1,'L',0.0),(-1,'R',0.5)):
            u=(t+ph)%1.0; f=_per(PK,u); tw=1.0 if u<sf else max(0.0,1-(u-sf)/0.12); an=-R(f); own=Vector((sgn*0.06,-math.cos(an),-math.sin(an))); _ball_leg(s,sgn,(sgn*_per(XK,u),Y0+_per(YK,u),TZ+BZ0+max(0.0,_per(ZK,u))),f,pole=(0.12,-1,0.25),toe=tuple(own.lerp(Vector((sgn*0.06,-1,0)),tw) if f<0 else own))
        upd()
        for sgn,s in ((1,'L'),(-1,'R')): _swing_arm(s,sgn,-4-sgn*44*w,84-sgn*10*w,inw=-0.02,out=0.36)
        if OPT.get('gdbg'): print('DB %.3f'%t,[(s,round((PB['foot'+s].head-PB['thigh'+s].head).length,3)) for s in 'LR'])
        return dict(t=t)
    return dict(F=0.0,pose=pose,update=lambda st_,p: scr(st_['t']),cam=tuple(OPT.get('db_cam',((2.05,Y0-2.90,1.60),(0.0,Y0-0.10,0.86),32))))

@ex
def lateral_box_jump():
    # Lateral_Box_Jump: beside a box; quarter squat, jump up and sideways onto it, down to the other side, back again without stopping
    OPT.setdefault('hinge',1); activate(JA,('gluteus medius','gluteus maximus')+JP+JS[1:]); BH=0.34; box('lbx',(0,Y0-0.10,BH/2),(0.56,0.62,BH),mat('blkw',(0.42,0.27,0.15),0.6),bev=0.012); X=[-0.62,0.0,0.62,0.0]; Z=[0.0,BH,0.0,BH]; SQ=[(0.0,0.16),(0.20,0.62),(0.50,-0.04),(0.75,0.04)]
    def pose(p):
        t=(p%1.0)*4; i=int(t)%4; u=t-int(t); j=(i+1)%4; q=_per([(a,b) for a,b in SQ],u); v=(u-0.50)/0.50; fl=v>0; f=smooth(v)*0.45+v*0.55 if fl else 0.0; up=Z[j]>Z[i]; par=4*v*(1-v) if fl else 0.0; zf=Z[i]+(Z[j]-Z[i])*(smooth(min(1.0,v*1.5)) if up else smooth(max(0.0,(v-0.33)/0.67))) if fl else Z[i]; lf=(0.16 if up else 0.09)*par; xf=X[i]+(X[j]-X[i])*f; g_=smooth(min(1.0,max(0.0,(u-0.22)/0.78))); xb=X[i]+(X[j]-X[i])*(0.12*min(1,max(0,(u-0.2)/0.3))+0.88*f if fl else 0.12*max(0,(u-0.2)/0.3)); zb=Z[i]+(Z[j]-Z[i])*(smooth(min(1.0,v*1.15)) if fl else 0.0); tk=(0.17 if up else 0.05)*par; hl=_per([(0.0,0.30),(0.10,0.02),(0.28,0.05),(0.49,1.0),(0.66,0.7),(0.88,0.40)],u); a=_per([(0.0,14),(0.22,-30),(0.52,50),(0.70,66),(0.88,34)],u); d=1 if X[j]>X[i] else -1
        _jumpbody(xb,Y0+0.0,q,zb+(0.10 if up else 0.05)*par,a,lean=8,tilt=-d*6*math.sin(math.pi*min(1,max(0,(u-0.2)/0.8))))
        for sgn,s in ((1,'L'),(-1,'R')): pit=-50*max(0,hl); an=-R(pit); own=Vector((sgn*0.10,-math.cos(an),-math.sin(an))); _ball_leg(s,sgn,(xf+sgn*0.120,Y0-0.145,TZ*(0 if Z[i] or fl else 0)+zf+lf+BZ0+0.010),pit,x_out=0.12,pole=(0.22,-1,0.2),toe=tuple(own.lerp(Vector((sgn*0.10,-1,0)),0.25 if fl else 1.0)))
        _jumparms(a)
        if OPT.get('gdbg'): print('BX %.3f'%p,'x %.2f z %.2f'%(xb,zb),[(s,round((PB['foot'+s].head-PB['thigh'+s].head).length,3)) for s in 'LR'])
        return {}
    return dict(F=0.0,pose=pose,update=lambda st_,p:None,cam=tuple(OPT.get('bx_cam',((1.05,Y0-3.75,1.60),(0.0,Y0-0.05,0.98),32))))

@ex
def single_leg_lateral_hop():
    # Single-Leg_Lateral_Hop: on the left leg, knee soft; hop sideways over a cone, rebound straight back, the other leg stays bent behind
    OPT.setdefault('hinge',1); activate(('rectus femoris&left','vastus&left'),('gluteus medius','adductor magnus left','adductor longus left','gastrocnemius&left','soleus&left','long head of biceps femoris left','semitendinosus left')); X=0.24; scr=_track_x(0.90,gap=0.45,w=1.10); scr(0.0); cn=_cone(0.20); cn.location=(0.06,Y0-0.12,TZ)
    def pose(p):
        t=(p%1.0)*2; i=int(t)%2; u=t-int(t); d=1 if i==0 else -1; q=_per([(0.0,0.12),(0.20,0.42),(0.42,-0.02),(0.72,0.02)],u); v=(u-0.42)/0.58; fl=v>0; f=smooth(v)*0.5+v*0.5 if fl else 0.0; par=4*v*(1-v) if fl else 0.0; xf=0.06-d*X+2*d*X*f; xb=0.06-0.075-d*X*0.86+2*d*X*0.86*(0.10*min(1,max(0,(u-0.18)/0.24))+0.90*f); lf=0.29*par; hl=max(0.0,_per([(0.0,0.35),(0.10,0.03),(0.24,0.05),(0.41,1.0),(0.60,0.75),(0.86,0.45)],u)); a=_per([(0.0,8),(0.20,-20),(0.45,36),(0.62,46),(0.85,22)],u)
        reset(); move('pelvis',(xb,Y0+0.0+0.10*max(0,q),TZ+0.800-0.30*q+lf-0.11*par)); rot('pelvis',R(12+26*max(0,q)),'X'); rot('pelvis',R(-3-d*5*math.sin(math.pi*min(1,max(0,(u-0.2)/0.8)))),'Y'); rot('chest',R(-5),'X'); rot('neck',R(-10-10*max(0,q)),'X'); pit=-48*hl; an=-R(pit); own=Vector((0.06,-math.cos(an),-math.sin(an))); _ball_leg('L',1,(xf,Y0-0.145,TZ+BZ0+lf),pit,x_out=0.06,pole=(0.12,-1,0.2),toe=tuple(own.lerp(Vector((0.06,-1,0)),0.25 if fl else 1.0)))
        upd(); hp=PB['thighR'].head.copy(); leg('R',-1,hp+Vector((-0.01,0.27+0.04*q,-0.46)),(-0.06,-1,-0.25),(0.0,0.35,-0.94)); upd()
        for sgn,s in ((1,'L'),(-1,'R')): _swing_arm(s,sgn,a,48,inw=0.0,out=0.34)
        if OPT.get('gdbg'): print('SH %.3f'%p,'xf %.2f'%xf,[(s,round((PB['foot'+s].head-PB['thigh'+s].head).length,3)) for s in 'LR'])
        return {}
    return dict(F=0.0,pose=pose,update=lambda st_,p:None,cam=tuple(OPT.get('so_cam',((1.10,Y0-3.10,1.30),(0.02,Y0-0.02,0.84),34))))
