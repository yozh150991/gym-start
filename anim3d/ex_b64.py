# batch 65: cardio machines — treadmill (walk, jog, run), upright bike, recumbent bike, elliptical, rower, stepper, step mill — and rope jumping.  Cyclic (cycleN), the rower is 'pull'
GRAPH=mat('graph',(0.10,0.105,0.115),0.45,0.3); BELT=mat('belt',(0.045,0.045,0.05),0.85); LINE=mat('bline',(0.30,0.31,0.33),0.8); SCRN=mat('screen',(0.02,0.05,0.09),0.15); GRIPM=mat('gripm',(0.025,0.025,0.028),0.8)
CARDP=('rectus femoris','vastus'); CARDS=('gluteus maximus','long head of biceps femoris','semitendinosus','semimembranosus','gastrocnemius','soleus')

def _per(K,t):
    """periodic Catmull-Rom (cubic Hermite, uneven keys) through (t, v) with period 1: smooth at every key, also across the end of the cycle"""
    t=t%1.0; n=len(K); T=[k[0] for k in K]; V=[k[1] for k in K]
    i=max(j for j in range(n) if T[j]<=t+1e-9)
    def g(j): return T[j%n]+(j//n),V[j%n]
    t0,v0=g(i-1); t1,v1=g(i); t2,v2=g(i+1); t3,v3=g(i+2); h=t2-t1; u=(t-t1)/h
    m1=(v2-v0)/(t2-t0)*h; m2=(v3-v1)/(t3-t1)*h
    return (2*u**3-3*u*u+1)*v1+(u**3-2*u*u+u)*m1+(-2*u**3+3*u*u)*v2+(u**3-u*u)*m2

def _ball_leg(s,sgn,ball,phi,x_out=0.06,pole=(0.12,-1,0.15),toe=None):
    """leg solved for the ball of the foot at 'ball' with the foot pitched by phi (+ toes up, - heel up); toe = direction of the toes (None: the foot's own flat line)"""
    fv=Vector(_foot_vec(sgn,phi,x_out)).normalized(); lf=PB['foot'+s].bone.length; leg(s,sgn,Vector(ball)-fv*lf,(sgn*pole[0],pole[1],pole[2]),tuple(fv))
    if toe is None: a=-R(phi); toe=(sgn*x_out,-math.cos(a),-math.sin(a))
    aim('toe'+s,toe)

BZ0=0.0225      # height of the ball joint above the surface the foot stands on

def _swing_arm(s,sgn,a,elb,inw=0.10,out=0.10):
    """free running or walking arm: upper arm swung by a (deg, + forward), elbow bent by elb; loose fist"""
    sh=PB['upper'+s].head.copy(); th=R(a); up=Vector((sgn*out,-math.sin(th),-math.cos(th))).normalized(); ph=th+R(elb); fo=Vector((-sgn*inw,-math.sin(ph),-math.cos(ph))).normalized(); lu=PB['upper'+s].bone.length; lf=(PB['fore3'+s].bone.tail_local-PB['fore1'+s].bone.head_local).length
    e=sh+up*lu; w=e+fo*lf; arm(s,sgn,w,tuple(e-(sh+w)/2),(-sgn,0,0),curl=CURL,grab=False); close_fingers(s,0.55)

def _treadmill(ZT,inc=0.0):
    """deck, belt, motor hood, uprights, console and side rails; returns the moving belt lines and their spacing"""
    yf=Y0-0.86; yb=Y0+0.72; ym=(yf+yb)/2; L=yb-yf
    box('tdeck',(0,ym,ZT/2+0.012),(0.74,L,ZT-0.035),GRAPH,bev=0.02); box('tbelt',(0,ym+0.02,ZT-0.008),(0.50,L-0.10,0.016),BELT)
    for sx in (1,-1): box('tside',(sx*0.315,ym,ZT+0.004),(0.11,L,0.022),STEEL)
    box('thood',(0,yf-0.10,ZT/2+0.05),(0.74,0.32,ZT+0.10),GRAPH,bev=0.04); cyl('troll',(-0.27,yb-0.01,ZT-0.035),(0.27,yb-0.01,ZT-0.035),0.040,GRAPH)
    for sx in (1,-1): beam('tup',(sx*0.36,yf-0.04,0.04),(sx*0.36,yf+0.02,ZT+1.02),0.055,STEEL); beam('trail',(sx*0.36,yf+0.02,ZT+0.96),(sx*0.36,yf+0.30,ZT+0.92),0.036,GRIPM)
    box('tcons',(0,yf+0.01,ZT+1.06),(0.80,0.10,0.26),GRAPH,rot_=(R(-28),0,0),bev=0.02); box('tscr',(0,yf+0.052,ZT+1.082),(0.40,0.02,0.17),SCRN,rot_=(R(-28),0,0),bev=0.004)
    return [box('tline',(0,0,-1),(0.49,0.012,0.002),LINE) for _ in range(12)],yf+0.10,yb-0.05

def _gait_tm(mode,trail=False):
    """walk / jog / run on a treadmill: the stance foot travels back with the belt at a constant speed, the belt lines move at the same speed"""
    OPT.setdefault('hinge',1); ZT=0.17 if not trail else 0.012; ln,y0,y1=_treadmill(ZT) if not trail else ([],0,0); activate(CARDP,CARDS)
    if mode=='walk':      # ball of the foot: (t, y), (t, height), (t, pitch); stance 0 .. 0.60
        sf=0.60; YF=-0.415; TR=0.52; YK=[(i*0.10,YF+TR*i/6) for i in range(7)]+[(0.72,-0.10),(0.84,-0.36),(0.94,-0.455)]
        ZK=[(0.0,0.030),(0.07,0.0),(0.2,0.0),(0.4,0.0),(0.60,0.004),(0.70,0.035),(0.80,0.045),(0.92,0.085)]; PK=[(0.0,16),(0.09,0),(0.25,0),(0.40,-3),(0.52,-22),(0.62,-46),(0.74,-30),(0.86,2),(0.94,17)]
        pz=0.800; bob=0.014; ph0=0.30; lean=3; arms=(22,4,18); fx=0.095
    elif mode=='jog':
        sf=0.36; YF=-0.345; TR=0.50; YK=[(i*0.09,YF+TR*i/4) for i in range(5)]+[(0.50,0.33),(0.64,0.14),(0.80,-0.27),(0.92,-0.40)]
        ZK=[(0.0,0.012),(0.06,0.0),(0.2,0.0),(0.36,0.006),(0.50,0.17),(0.62,0.25),(0.78,0.17),(0.90,0.09)]; PK=[(0.0,4),(0.08,0),(0.18,-4),(0.36,-50),(0.50,-78),(0.64,-62),(0.80,-14),(0.92,6)]
        pz=0.775; bob=0.026; ph0=0.43; lean=6; arms=(30,-6,88); fx=0.075
    else:
        sf=0.30; YF=-0.36; TR=0.58; YK=[(i*0.075,YF+TR*i/4) for i in range(5)]+[(0.44,0.47),(0.58,0.24),(0.74,-0.30),(0.90,-0.46)]
        ZK=[(0.0,0.012),(0.05,0.0),(0.16,0.0),(0.30,0.008),(0.44,0.27),(0.56,0.36),(0.72,0.29),(0.88,0.14)]; PK=[(0.0,0),(0.06,-3),(0.15,-8),(0.30,-56),(0.44,-92),(0.58,-84),(0.74,-26),(0.90,2)]
        pz=0.770; bob=0.034; ph0=0.40; lean=9; arms=(42,-10,95); fx=0.065
    SP=TR/sf; n=len(ln); m=max(1,round(SP/0.40)); gap=SP/m
    if trail: scr=_trail_ground(SP)
    def pose(p):
        t=p%1.0; reset(); c=math.cos(4*math.pi*(t-ph0)); w=math.cos(2*math.pi*t)      # w = 1: left foot in front
        move('pelvis',(0.012*math.sin(2*math.pi*t),Y0-0.02,ZT+pz+bob*c)); rot('pelvis',R(lean),'X'); rot('pelvis',R(-6*w),'Z'); rot('spine2',R(6*w),'Z'); rot('chest',R(6*w),'Z'); rot('neck',R(-lean*0.8),'X'); rot('neck',R(-6*w),'Z')
        for sgn,s,ph in ((1,'L',0.0),(-1,'R',0.5)):
            u=(t+ph)%1.0; f=_per(PK,u); st_=u<sf+0.02; b=(sgn*fx,Y0+_per(YK,u),ZT+BZ0+max(0.0,_per(ZK,u)))
            tw=1.0 if u<sf else max(0.0,1-(u-sf)/0.12); a=-R(f); own=Vector((sgn*0.06,-math.cos(a),-math.sin(a))); flat=Vector((sgn*0.06,-1,0)); _ball_leg(s,sgn,b,f,pole=(0.10,-1,0.25),toe=tuple(own.lerp(flat,tw) if f<0 else own))
        upd()
        for sgn,s in ((1,'L'),(-1,'R')): _swing_arm(s,sgn,arms[1]-sgn*arms[0]*math.cos(2*math.pi*(t-0.02)),arms[2]-sgn*(10 if mode!='walk' else 6)*w,inw=(0.02 if mode!='walk' else -0.06),out=(0.27 if mode!='walk' else 0.20))
        if OPT.get('gdbg'): print('GT %.3f'%t,[(s,round((PB['foot'+s].head-PB['thigh'+s].head).length,3)) for s in 'LR'])
        return dict(t=t)
    def update(st_,p):
        if trail: scr(st_['t'])
        for i,o in enumerate(ln): y=y0+((i*gap+SP*st_['t'])%(n*gap)); o.location=(0,y,ZT+0.0005 if y<y1 else -1)
    return dict(F=0.0,pose=pose,update=update,cam=tuple(OPT.get('tm_cam',((3.05,Y0-1.15,1.45),(0.0,Y0-0.13,0.91),32) if not trail else ((2.75,Y0-1.75,1.40),(0.0,Y0-0.05,0.86),35))))
@ex
def walking_treadmill():
    # Walking_Treadmill: heel strike, roll over the foot, push off; arms swing opposite to the legs
    return _gait_tm('walk')
@ex
def jogging_treadmill():
    # Jogging_Treadmill: midfoot landing under a slightly bent knee, short flight, elbows at 90 degrees
    return _gait_tm('jog')
@ex
def running_treadmill():
    # Running_Treadmill: longer stride, higher heel recovery, stronger arm drive
    return _gait_tm('run')

def _pedals(C,r,q):
    """crank, chain cover and two pedals; returns a function that sets them for the crank angle and gives the pedal centres"""
    cyl('ccov',(-0.045,C.y,C.z),(0.045,C.y,C.z),r+0.035,GRAPH); cr={s:cyl('crk'+s,(0,0,0),(0,0,1),0.013,STEEL) for s in 'LR'}; pd={s:box('ped'+s,(0,0,0),(0.10,0.095,0.022),GRIPM,bev=0.004) for s in 'LR'}; cyl('cax',(-0.075,C.y,C.z),(0.075,C.y,C.z),0.016,STEEL)
    def pos(t): return {s:C+Vector((sgn*q,-r*math.sin(2*math.pi*t+(0 if s=='L' else math.pi)),r*math.cos(2*math.pi*t+(0 if s=='L' else math.pi)))) for sgn,s in ((1,'L'),(-1,'R'))}
    def put(t,tilt):
        P=pos(t)
        for sgn,s in ((1,'L'),(-1,'R')): c=Vector((sgn*0.070,C.y,C.z)); setcyl(cr[s],c,Vector((sgn*0.070,P[s].y,P[s].z))); pd[s].location=P[s]; pd[s].rotation_euler=(R(-tilt[s]),0,0)
    return pos,put

def _cycle_legs(P,t,r,base,amp,x):
    """feet on the pedals: ball over the pedal axle, ankle a little toes-down at the bottom and back of the stroke"""
    tl={}
    for sgn,s in ((1,'L'),(-1,'R')):
        a=2*math.pi*t+(0 if s=='L' else math.pi); f=base+amp*math.cos(a+R(35)); tl[s]=f; fa=-R(f); n=Vector((0,math.sin(fa),math.cos(fa))) if False else Vector((0,-math.sin(R(f))*-1.0,math.cos(R(f)))); _ball_leg(s,sgn,P[s]+Vector((0,0,0.011))+n*BZ0,f,x_out=0.03,pole=(0.05,-1,0.6))
    return tl

SHRD=mat('shroud',(0.055,0.058,0.065),0.32,0.1); SHRL=mat('shroudl',(0.46,0.475,0.50),0.35,0.45); ACC=mat('accent',(0.02,0.22,0.55),0.35,0.2)

def _shroud(name,P,hw,m,bev=0.022,n=7,x=0.0):
    """closed plastic housing: the side outline P = [(y - Y0, z), ...] is rounded (closed Catmull-Rom), extruded to the half width hw and bevelled"""
    import bmesh; N=len(P); Q=[]
    for i in range(N):
        a,b,c,d=(Vector((0,)+tuple(P[(i+k)%N])) for k in (-1,0,1,2))
        for k in range(n): u=k/n; Q.append(0.5*(2*b+(c-a)*u+(2*a-5*b+4*c-d)*u*u+(3*b-a-3*c+d)*u**3))
    me=bpy.data.meshes.new(name); bm=bmesh.new(); vs=[bm.verts.new((x-hw,Y0+q.y,q.z)) for q in Q]; f=bm.faces.new(vs); r_=bmesh.ops.extrude_face_region(bm,geom=[f]); bmesh.ops.translate(bm,vec=(2*hw,0,0),verts=[v for v in r_['geom'] if isinstance(v,bmesh.types.BMVert)]); bmesh.ops.recalc_face_normals(bm,faces=bm.faces); bm.to_mesh(me); bm.free()
    o=bpy.data.objects.new(name,me); bpy.context.scene.collection.objects.link(o); me.materials.append(m); md=o.modifiers.new('bev','BEVEL'); md.width=bev; md.segments=5; md.limit_method='ANGLE'; md.angle_limit=R(50); md.harden_normals=False
    for q in me.polygons: q.use_smooth=True
    wn=o.modifiers.new('wn','WEIGHTED_NORMAL'); wn.keep_sharp=True; return o

def _gym_pedals(C,r,q,hw):
    """crank arms and wide pedals with a rubber strap over the forefoot, on a housing of half width hw"""
    cr={s:cyl('crk'+s,(0,0,0),(0,0,1),0.0135,STEEL) for s in 'LR'}; pd={s:box('ped'+s,(0,0,0),(0.105,0.105,0.024),GRIPM,bev=0.006) for s in 'LR'}; st={s:_tube('pst'+s,0.0055,RUB) for s in 'LR'}; cyl('cax',(-hw-0.018,C.y,C.z),(hw+0.018,C.y,C.z),0.022,STEEL)
    for sx in (1,-1): cyl('cring',(sx*(hw-0.002),C.y,C.z),(sx*(hw+0.005),C.y,C.z),0.115,SHRL); cyl('cring2',(sx*(hw-0.002),C.y,C.z),(sx*(hw+0.008),C.y,C.z),0.085,SHRD)
    def pos(t): return {s:C+Vector((sgn*q,-r*math.sin(2*math.pi*t+(0 if s=='L' else math.pi)),r*math.cos(2*math.pi*t+(0 if s=='L' else math.pi)))) for sgn,s in ((1,'L'),(-1,'R'))}
    def put(t,tilt):
        P=pos(t)
        for sgn,s in ((1,'L'),(-1,'R')):
            xa=sgn*(hw+0.016); setcyl(cr[s],Vector((xa,C.y,C.z)),Vector((xa,P[s].y,P[s].z))); pd[s].location=P[s]; f=R(tilt[s]); pd[s].rotation_euler=(-f,0,0); n=Vector((0,math.sin(f),math.cos(f))); fw=Vector((0,-math.cos(f),math.sin(f))); c=P[s]-fw*0.012
            _set_tube(st[s],[c+Vector((dx,0,0))+n*h for dx,h in ((-0.053,-0.004),(-0.055,0.034),(-0.034,0.066),(0.0,0.075),(0.034,0.068),(0.055,0.036),(0.053,-0.004))],rnd=0.02)
    return pos,put

def _stabiliser(y,w,wheels=False):
    cyl('stb',(-w/2,y,0.040),(w/2,y,0.040),0.030,SHRD)
    for sx in (1,-1):
        cyl('stbc',(sx*(w/2-0.045),y,0.036),(sx*(w/2+0.006),y,0.036),0.0355,RUB)
        if wheels: cyl('stbw',(sx*(w/2-0.085),y-0.040,0.034),(sx*(w/2-0.055),y-0.040,0.034),0.032,RUB)

@ex
def bicycling_stationary():
    # Bicycling_Stationary: upright gym bike with a closed housing, saddle high enough that the knee stays slightly bent at the bottom of the stroke, hands on the bars, back straight, smooth pedalling
    OPT.setdefault('hinge',1); OPT.setdefault('pronfix',1); activate(CARDP,CARDS); SY=Y0+0.17; SZ=0.888; C=Vector((0,Y0-0.13,0.29)); r=0.165; HW=0.052
    pos,put=_gym_pedals(C,r,0.127,HW); _stabiliser(Y0+0.36,0.50); _stabiliser(Y0-0.62,0.46,True); beam('bbase',(0,Y0+0.36,0.060),(0,Y0-0.62,0.060),0.060,SHRD)
    _shroud('bsh',[(0.20,0.075),(0.215,0.20),(0.175,0.40),(0.10,0.50),(-0.02,0.50),(-0.16,0.515),(-0.29,0.60),(-0.375,0.78),(-0.415,0.955),(-0.475,0.965),(-0.515,0.80),(-0.565,0.56),(-0.640,0.34),(-0.645,0.16),(-0.58,0.075),(-0.20,0.065)],HW,SHRL)
    _shroud('bsh2',[(0.185,0.090),(0.19,0.20),(0.06,0.285),(-0.13,0.44),(-0.33,0.43),(-0.52,0.40),(-0.622,0.31),(-0.625,0.17),(-0.57,0.090),(-0.20,0.080)],HW+0.004,SHRD,bev=0.012); _shroud('bsh3',[(-0.295,0.545),(-0.36,0.66),(-0.405,0.80),(-0.43,0.90),(-0.452,0.90),(-0.440,0.80),(-0.405,0.66),(-0.35,0.53)],HW+0.003,ACC,bev=0.004)
    ST=Vector((0,SY+0.030,SZ-0.035)); SB=Vector((0,Y0+0.095,0.44)); d=(ST-SB).normalized(); beam('bslv',SB-d*0.05,SB+d*0.215,0.058,SHRD); beam('bpst',SB+d*0.20,ST,0.040,STEEL); cyl('bknb',SB+d*0.185+Vector((0,0.02,0)),SB+d*0.185+Vector((0,0.085,0.012)),0.020,RUB)
    for k in range(4): cyl('bhol',SB+d*(0.245+0.035*k)+Vector((0.0195,0,0)),SB+d*(0.245+0.035*k)+Vector((0.0215,0,0)),0.0055,RUB)
    box('bsad',(0,SY-0.025,SZ-0.018),(0.105,0.25,0.055),PAD,bev=0.024); box('bsadr',(0,SY+0.085,SZ-0.014),(0.235,0.135,0.066),PAD,bev=0.030)
    H=Vector((0,Y0-0.50,1.13)); beam('bmst',(0,Y0-0.445,0.93),(0,H.y-0.012,H.z+0.015),0.060,SHRD); beam('bmst2',(0,H.y-0.01,H.z),(0,H.y-0.075,1.255),0.050,SHRD); cyl('bbar',H+Vector((-0.235,0,0)),H+Vector((0.235,0,0)),0.0165,GRIPM); hn={sx:_tube('bhn%d'%sx,0.0160,GRIPM) for sx in (1,-1)}
    for sx in (1,-1): _set_tube(hn[sx],[H+Vector((sx*0.225,0,0)),H+Vector((sx*0.250,-0.055,0.004)),H+Vector((sx*0.245,-0.175,0.045)),H+Vector((sx*0.185,-0.225,0.150)),H+Vector((sx*0.105,-0.205,0.185))],rnd=0.05)
    TI=(R(-32),0,0); box('bcon',(0,Y0-0.600,1.315),(0.34,0.060,0.235),SHRD,rot_=TI,bev=0.022); box('bscr',(0,Y0-0.572,1.333),(0.265,0.012,0.150),SCRN,rot_=TI,bev=0.004); box('bkey',(0,Y0-0.5225,1.2520),(0.20,0.010,0.030),SHRL,rot_=TI,bev=0.004)
    def pose(p):
        t=p%1.0; reset(); rot('pelvis',R(16),'X'); move('pelvis',(0,SY-0.015,SZ+0.105)); spine(9); rot('neck',R(-20),'X'); rot('pelvis',R(1.5*math.sin(2*math.pi*t)),'Y'); tl=_cycle_legs(pos(t),t,r,-10,9,0.115); upd(); g={}
        for sgn,s in ((1,'L'),(-1,'R')): g[s]=arm(s,sgn,H+Vector((sgn*0.17,0,0)),(sgn*0.6,0.5,-0.6),(0,-0.4,-1),bar=(1,0,0),sq=0.03)
        if OPT.get('gdbg'): print('BK %.3f'%t,[(s,round((PB['foot'+s].head-PB['thigh'+s].head).length,3)) for s in 'LR'])
        return dict(t=t,tl=tl,g=g)
    return dict(F=0.0,pose=pose,update=lambda st_,p: put(st_['t'],st_['tl']),cam=tuple(OPT.get('bk_cam',((2.85,Y0-1.45,1.30),(0.0,Y0-0.13,0.86),35))))

@ex
def recumbent_bike():
    # Recumbent_Bike: gym recumbent bike with a closed housing, seat with a backrest, pedals in front, back against the pad, hands on the side handles, smooth pedalling, knee never fully locked
    OPT.setdefault('hinge',1); OPT.setdefault('pronfix',1); activate(CARDP,CARDS); SY=Y0+0.42; SZ=0.50; C=Vector((0,Y0-0.245,0.42)); r=0.150; HW=0.052
    pos,put=_gym_pedals(C,r,0.120,HW); _stabiliser(Y0+0.74,0.54); _stabiliser(Y0-0.72,0.50,True); beam('rbase',(0,Y0+0.74,0.085),(0,Y0-0.30,0.085),0.085,SHRL); beam('rbas2',(0,Y0-0.30,0.070),(0,Y0-0.72,0.060),0.060,SHRD)
    _shroud('rsh',[(0.06,0.10),(0.045,0.30),(-0.02,0.52),(-0.13,0.635),(-0.30,0.66),(-0.43,0.76),(-0.475,0.90),(-0.535,0.905),(-0.60,0.74),(-0.69,0.50),(-0.735,0.28),(-0.71,0.11),(-0.55,0.075),(-0.20,0.075)],HW,SHRL)
    _shroud('rsh2',[(0.035,0.115),(0.02,0.29),(-0.10,0.46),(-0.26,0.575),(-0.44,0.56),(-0.62,0.48),(-0.71,0.28),(-0.69,0.125),(-0.55,0.090),(-0.20,0.090)],HW+0.004,SHRD,bev=0.012); _shroud('rsh3',[(-0.43,0.715),(-0.485,0.80),(-0.505,0.875),(-0.530,0.875),(-0.545,0.79),(-0.525,0.70)],HW+0.003,ACC,bev=0.004)
    beam('rmst',(0,Y0-0.50,0.88),(0,Y0-0.475,1.12),0.052,SHRD); TI=(R(-20),0,0); box('rcon',(0,Y0-0.475,1.215),(0.34,0.060,0.235),SHRD,rot_=TI,bev=0.022); box('rscr',(0,Y0-0.4435,1.2255),(0.265,0.012,0.150),SCRN,rot_=TI,bev=0.004)
    box('rseat',(0,SY-0.07,SZ-0.04),(0.42,0.42,0.085),PAD,bev=0.036); beam('rsp',(0,SY,0.10),(0,SY,SZ-0.08),0.085,SHRD); box('rcar',(0,SY,0.155),(0.13,0.26,0.075),SHRD,bev=0.015); box('rback',(0,SY+0.245,SZ+0.33),(0.40,0.075,0.52),PAD,rot_=(R(-20),0,0),bev=0.035); beam('rbp',(0,SY+0.12,SZ-0.07),(0,SY+0.30,SZ+0.22),0.045,STEEL)
    HB={sx:Vector((sx*0.285,SY-0.09,SZ+0.12)) for sx in (1,-1)}; hn={sx:_tube('rhn%d'%sx,0.015,STEEL) for sx in (1,-1)}
    for sx in (1,-1): _set_tube(hn[sx],[(sx*0.10,SY-0.02,SZ-0.095),(sx*0.285,SY-0.02,SZ-0.095),(sx*0.285,SY+0.045,SZ+0.118),(sx*0.285,SY-0.21,SZ+0.12)],rnd=0.05); cyl('rhg',(sx*0.285,SY+0.0,SZ+0.12),(sx*0.285,SY-0.205,SZ+0.12),0.0175,GRIPM)
    def pose(p):
        t=p%1.0; reset(); rot('pelvis',R(-22),'X'); move('pelvis',(0,SY+0.045,SZ+0.105)); spine(4); rot('neck',R(16),'X'); P=pos(t); tl={}
        for sgn,s in ((1,'L'),(-1,'R')):
            a=2*math.pi*t+(0 if s=='L' else math.pi); f=42+9*math.cos(a+R(120)); tl[s]=f; n=Vector((0,math.sin(R(f)),math.cos(R(f)))); _ball_leg(s,sgn,P[s]+n*(BZ0+0.011),f,x_out=0.03,pole=(0.05,-0.5,1.0))
        upd(); g={}
        for sgn,s in ((1,'L'),(-1,'R')): g[s]=arm(s,sgn,HB[sgn],(sgn*0.7,1.0,-0.2),(-sgn,0,0),bar=(0,1,0),sq=0.03)
        return dict(t=t,tl=tl,g=g)
    return dict(F=0.0,pose=pose,update=lambda st_,p: put(st_['t'],st_['tl']),cam=tuple(OPT.get('rb_cam',((2.90,Y0-1.45,1.35),(0.0,Y0+0.02,0.68),38))))

@ex
def elliptical_trainer():
    # Elliptical_Trainer: feet stay on the pedals, which travel along a flat ellipse; the arms push and pull the moving handles in opposition to the legs; torso tall
    OPT.setdefault('hinge',1); OPT.setdefault('pronfix',1); activate(CARDP,CARDS+('clavicular part of&deltoid','triceps brachii','latissimus dorsi')); ZP=0.30; AY=0.225; AZ=0.085; FY=Y0-0.10
    _stabiliser(Y0+0.80,0.60); _stabiliser(Y0-0.80,0.54,True); beam('ebase',(0,Y0+0.80,0.062),(0,Y0-0.80,0.062),0.062,SHRD); W=Vector((0,Y0+0.62,0.33)); HW=0.050
    _shroud('esh',[(0.30,0.075),(0.315,0.24),(0.355,0.44),(0.46,0.585),(0.62,0.635),(0.785,0.575),(0.885,0.44),(0.915,0.28),(0.895,0.12),(0.80,0.070),(0.55,0.065)],HW,SHRL); _shroud('esh2',[(0.335,0.095),(0.355,0.27),(0.42,0.44),(0.55,0.545),(0.71,0.54),(0.83,0.43),(0.875,0.27),(0.86,0.125),(0.79,0.090),(0.55,0.085)],HW+0.004,SHRD,bev=0.012)
    for sx in (1,-1): cyl('cring',(sx*(HW-0.002),W.y,W.z),(sx*(HW+0.006),W.y,W.z),0.125,SHRL); cyl('cring2',(sx*(HW-0.002),W.y,W.z),(sx*(HW+0.009),W.y,W.z),0.095,SHRD)
    M=Vector((0,Y0-0.608,1.02)); beam('emast',(0,Y0-0.68,0.55),(0,M.y,1.42),0.062,SHRD); _shroud('esh4',[(-0.56,0.075),(-0.575,0.30),(-0.605,0.62),(-0.625,0.80),(-0.690,0.80),(-0.715,0.60),(-0.765,0.30),(-0.785,0.075)],0.050,SHRL); cyl('epiv',(-0.29,M.y,M.z),(0.29,M.y,M.z),0.018,STEEL); box('econ',(0,M.y+0.005,1.505),(0.34,0.060,0.235),SHRD,rot_=(R(-24),0,0),bev=0.022); box('escr',(0,M.y+0.035,1.519),(0.265,0.012,0.150),SCRN,rot_=(R(-24),0,0),bev=0.004)
    pd={s:box('eped'+s,(0,0,0),(0.135,0.34,0.03),GRIPM,bev=0.008) for s in 'LR'}; lk={s:beam('elk'+s,(0,0,0),(0,0,1),0.034,STEEL) for s in 'LR'}; ck={s:cyl('eck'+s,(0,0,0),(0,0,1),0.014,STEEL) for s in 'LR'}; ha={s:beam('eha'+s,(0,0,0),(0,0,1),0.030,STEEL) for s in 'LR'}; hg={s:cyl('ehg'+s,(0,0,0),(0,0,1),0.017,GRIPM) for s in 'LR'}; LU=0.44; LD=0.70; fl={s:beam('efl'+s,(0,0,0),(0,0,1),0.030,STEEL) for s in 'LR'}
    def pose(p):
        t=p%1.0; reset(); c0=math.cos(4*math.pi*t); move('pelvis',(0,Y0+0.0,ZP+0.762+0.012*c0)); rot('pelvis',R(4),'X'); w=math.cos(2*math.pi*t); rot('pelvis',R(-4*w),'Z'); rot('spine2',R(5*w),'Z'); rot('chest',R(4*w),'Z'); rot('neck',R(-5*w),'Z'); P={}; g={}; q={}
        for sgn,s in ((1,'L'),(-1,'R')):
            a=2*math.pi*t+(0 if s=='L' else math.pi); y=FY-AY*math.cos(a); z=ZP+AZ*math.sin(a)*-1.0; f=-7-9*math.cos(a+math.pi); P[s]=(Vector((sgn*0.13,y,z)),f); n=Vector((0,math.sin(R(f)),math.cos(R(f)))); _ball_leg(s,sgn,Vector((sgn*0.13,y,z))+n*(BZ0+0.015),f,x_out=0.04,pole=(0.10,-1,0.3))
        upd()
        for sgn,s in ((1,'L'),(-1,'R')):
            h=R(-24+17*math.cos(2*math.pi*t+(math.pi if s=='L' else 0))*-1.0*-1.0); top=Vector((sgn*0.25,M.y+math.sin(-h)*LU,M.z+math.cos(h)*LU)); d=(top-Vector((sgn*0.25,M.y,M.z))).normalized(); q[s]=(top,d); g[s]=arm(s,sgn,top-d*0.05,(sgn*0.7,0.5,-0.8),(-sgn,0,0),bar=tuple(d),sq=0.03)
        if OPT.get('gdbg'): print('EL %.3f'%t,[(s,round((PB['foot'+s].head-PB['thigh'+s].head).length,3)) for s in 'LR'],[round((g[s]-PB['upper'+s].head).length,3) for s in 'LR'])
        return dict(P=P,q=q,t=t,g=g)
    def update(st_,p):
        for sgn,s in ((1,'L'),(-1,'R')):
            c,f=st_['P'][s]; pd[s].location=c+Vector((0,0.07,0)); pd[s].rotation_euler=(R(-f),0,0); a=2*math.pi*st_['t']+(0 if s=='L' else math.pi); k=Vector((sgn*0.13,W.y-0.17*math.cos(a),W.z-0.17*math.sin(a))); setbeam(lk[s],k,Vector((sgn*0.13,c.y-0.14,c.z-0.035))); setcyl(ck[s],Vector((sgn*0.066,W.y,W.z)),k-Vector((sgn*0.03,0,0)))
            top,d=st_['q'][s]; pv=Vector((sgn*0.25,M.y,M.z)); setbeam(ha[s],pv-d*LD,top-d*0.13); setbeam(fl[s],Vector((sgn*0.13,c.y-0.09,c.z-0.03)),pv-d*(LD-0.02)); setcyl(hg[s],top-d*0.14,top+d*0.05)
    return dict(F=0.0,pose=pose,update=update,cam=tuple(OPT.get('el_cam',((3.10,Y0-1.35,1.55),(0.0,Y0-0.05,1.02),35))))

@ex
def rowing_stationary():
    # Rowing_Stationary: catch (shins upright, arms straight, body leaning forward), legs push, then the body swings back, then the handle comes to the lower ribs; the way back is the exact reverse
    OPT.setdefault('hinge',1); OPT.setdefault('pronfix',1); OPT.setdefault('hingemax',30); activate(CARDP,CARDS+('biceps brachii','brachialis','latissimus dorsi','rhomboid','transverse part of&trapezius','longissimus','iliocostalis'),through=ERECT); SZ=0.40; FB=Vector((0,Y0-0.50,0.33)); FW=Vector((0,Y0-1.02,0.50))
    beam('wrail',(0,Y0-0.70,0.24),(0,Y0+0.95,0.27),0.06,STEEL); box('wft',(0,Y0-1.05,0.03),(0.56,0.08,0.06),GRAPH); box('wrt',(0,Y0+0.92,0.03),(0.40,0.08,0.06),GRAPH); beam('wrp',(0,Y0+0.92,0.05),(0,Y0+0.92,0.26),0.05,STEEL); beam('wfp',(0,Y0-1.05,0.05),(0,Y0-1.02,0.36),0.08,GRAPH)
    cyl('wfan',(-0.10,FW.y-0.02,FW.z),(0.10,FW.y-0.02,FW.z),0.27,GRAPH); cyl('wfan2',(-0.103,FW.y-0.02,FW.z),(0.103,FW.y-0.02,FW.z),0.20,STEEL); cyl('wfan3',(-0.106,FW.y-0.02,FW.z),(0.106,FW.y-0.02,FW.z),0.05,GRAPH); beam('wma',(0,FW.y+0.02,FW.z+0.22),(0,FW.y+0.24,FW.z+0.56),0.035,STEEL); box('wmon',(0,FW.y+0.25,FW.z+0.62),(0.20,0.04,0.17),GRAPH,rot_=(R(-12),0,0),bev=0.012); box('wscr',(0,FW.y+0.272,FW.z+0.625),(0.14,0.015,0.10),SCRN,rot_=(R(-12),0,0),bev=0.003)
    for sx in (1,-1): box('wpl',(sx*0.125,FB.y-0.02,FB.z-0.012),(0.125,0.32,0.022),GRIPM,rot_=(R(-45),0,0),bev=0.005); beam('wpb',(sx*0.05,FB.y-0.02,0.24),(sx*0.125,FB.y-0.02,FB.z-0.02),0.03,STEEL)
    seat=box('wseat',(0,0,0),(0.32,0.24,0.055),PAD,bev=0.02); car=box('wcar',(0,0,0),(0.12,0.20,0.06),STEEL); hd=cyl('whd',(0,0,0),(0,0,1),0.016,GRIPM); ch=cyl('wch',(0,0,0),(0,0,1),0.004,STEEL); CP=Vector((0,FW.y+0.16,FW.z+0.17)); box('wcp',(0,FW.y+0.10,FW.z+0.17),(0.08,0.14,0.07),GRAPH)
    def pose(p):
        e=smooth(p); a=smooth(min(1.0,p/0.72)); b=smooth(max(0.0,min(1.0,(p-0.34)/0.50))); c=smooth(max(0.0,(p-0.56)/0.44)); reset(); sy=Y0+0.02+0.300*a; rot('pelvis',R(24-42*b),'X'); move('pelvis',(0,sy,SZ+0.115)); spine(16-14*b); rot('neck',R(-18+22*b),'X'); f=45-26*(1-a)
        for sgn,s in ((1,'L'),(-1,'R')):
            ff=45.0; fv=Vector(_foot_vec(sgn,ff,0.03)).normalized(); lf=PB['foot'+s].bone.length; n=Vector((0,math.sin(R(ff)),math.cos(R(ff)))); ball=Vector((sgn*0.125,FB.y-0.075,FB.z+0.055))+n*(BZ0+0.0); hl=(1-a)*20      # heels lift a little at the catch, turning about the balls of the feet
            fv=Vector(_foot_vec(sgn,ff-hl,0.03)).normalized(); leg(s,sgn,ball-fv*lf,(sgn*0.12,-0.4,1.0),tuple(fv)); aim('toe'+s,(0,-math.cos(R(ff)),math.sin(R(ff))))
        upd(); sm=_shmid(); T3=tf('chest'); far=sm+Vector((0,-0.52,-0.20)); far.z=max(far.z,0.70); near=Vector((0,sm.y-0.245,SZ+0.33)); h=far.lerp(near,c); lim=0.565; d=h-sm; dd=math.sqrt(lim*lim-0.05**2); h=sm+d.normalized()*min(d.length,dd); g={}
        for sgn,s in ((1,'L'),(-1,'R')): rot('clav'+s,R(sgn*(8-20*c)),'Z')
        upd()
        for sgn,s in ((1,'L'),(-1,'R')): g[s]=arm(s,sgn,h+Vector((sgn*0.20,0,0)),(sgn*0.75,0.8,-0.45),(0,0.15,-1),bar=(1,0,0),sq=0.03)
        if OPT.get('gdbg'): print('RW %.3f'%p,'knee dist',round((PB['footL'].head-PB['thighL'].head).length,3),'h',tuple(round(v,3) for v in h),'arm',round((g['L']-PB['upperL'].head).length,3),'kneez',round(PB['shinL'].head.z,3))
        return dict(g=g,sy=sy)
    def update(st_,p):
        g=st_['g']; m=(g['L']+g['R'])/2; x=(g['L']-g['R']).normalized(); setcyl(hd,m-x*0.27,m+x*0.27); setcyl(ch,CP,m); seat.location=(0,st_['sy']+0.03,SZ-0.0275); car.location=(0,st_['sy']+0.03,SZ-0.085)
    return dict(F=0.0,pose=pose,update=update,cam=tuple(OPT.get('rw_cam',((3.15,Y0-0.75,1.25),(0.0,Y0-0.05,0.58),36))))

@ex
def stairmaster():
    # Stairmaster: two pedals go down and up in turn; the whole foot stays on the pedal, torso tall, hands resting lightly on the rails
    OPT.setdefault('hinge',1); OPT.setdefault('pronfix',1); activate(CARDP,CARDS); ZP=0.36; A=0.115; PV=Vector((0,Y0+0.62,0.34)); FY=Y0-0.12
    box('sbase',(0,Y0-0.10,0.04),(0.62,1.30,0.08),GRAPH,bev=0.03); box('sbody',(0,Y0-0.62,0.32),(0.40,0.30,0.52),GRAPH,bev=0.05); box('srear',(0,Y0+0.46,0.17),(0.44,0.20,0.24),GRAPH,bev=0.04); beam('smast',(0,Y0-0.62,0.50),(0,Y0-0.56,1.42),0.07,STEEL); box('scon',(0,Y0-0.56,1.50),(0.36,0.06,0.24),GRAPH,rot_=(R(-22),0,0),bev=0.015); box('sscr',(0,Y0-0.527,1.51),(0.25,0.02,0.14),SCRN,rot_=(R(-22),0,0),bev=0.003); HZ=1.23
    for sx in (1,-1): beam('srl1',(0,Y0-0.57,HZ),(sx*0.33,Y0-0.52,HZ),0.034,STEEL); cyl('srl2',(sx*0.33,Y0-0.53,HZ),(sx*0.33,Y0+0.02,HZ),0.018,GRIPM); beam('srl3',(sx*0.33,Y0+0.01,HZ),(sx*0.30,Y0+0.30,0.10),0.034,STEEL)
    pd={s:box('sp'+s,(0,0,0),(0.15,0.36,0.035),GRIPM,bev=0.008) for s in 'LR'}; ar={s:beam('sar'+s,(0,0,0),(0,0,1),0.036,STEEL) for s in 'LR'}
    def pose(p):
        t=p%1.0; w=math.cos(2*math.pi*t); reset(); move('pelvis',(-0.014*w,Y0+0.02,ZP+0.720)); rot('pelvis',R(9),'X'); rot('pelvis',R(-3*w),'Y'); rot('spine2',R(3*w),'Y'); rot('neck',R(-7),'X'); P={}
        for sgn,s in ((1,'L'),(-1,'R')): z=ZP+sgn*A*w; P[s]=Vector((sgn*0.125,FY,z)); _ball_leg(s,sgn,P[s]+Vector((0,0,BZ0+0.018)),0,x_out=0.04,pole=(0.10,-1,0.3))
        upd(); g={}
        for sgn,s in ((1,'L'),(-1,'R')): g[s]=arm(s,sgn,(sgn*0.33,Y0-0.32,HZ+0.004),(sgn*0.5,0.9,-0.5),(0,0,-1),bar=(0,1,0),sq=0.03)
        if OPT.get('gdbg'): print('ST %.3f'%t,[(s,round((PB['foot'+s].head-PB['thigh'+s].head).length,3)) for s in 'LR'])
        return dict(P=P,g=g)
    def update(st_,p):
        for sgn,s in ((1,'L'),(-1,'R')): c=st_['P'][s]; pd[s].location=c+Vector((0,0.06,0)); setbeam(ar[s],Vector((sgn*0.125,PV.y-0.10,0.24)),c+Vector((0,0.10,-0.035)))
    return dict(F=0.0,pose=pose,update=update,cam=tuple(OPT.get('sm_cam',((2.95,Y0-1.60,1.70),(0.0,Y0-0.06,1.02),35))))

@ex
def step_mill():
    # Step_Mill: revolving stairs come down toward the user, who climbs in place, stepping two steps' height each time with the whole forefoot on the step; hands lightly on the rails
    OPT.setdefault('hinge',1); OPT.setdefault('pronfix',1); activate(CARDP,CARDS); RS=0.200; RN=0.250; N=9; Z1=0.44; YS=Y0-0.13
    for sx in (1,-1):
        o=beam('mside',(sx*0.36,Y0+0.62,-0.02),(sx*0.36,Y0-0.92,1.21),0.075,GRAPH); beam('mfr',(sx*0.36,Y0-0.86,0.0),(sx*0.36,Y0-0.86,1.20),0.09,GRAPH); beam('mpo',(sx*0.36,Y0-0.86,1.15),(sx*0.36,Y0-0.80,2.02),0.045,STEEL); beam('mr0',(sx*0.36,Y0-0.82,1.86),(sx*0.36,Y0-0.30,1.54),0.034,STEEL); cyl('mr1',(sx*0.36,Y0-0.34,1.56),(sx*0.36,Y0+0.18,1.30),0.018,GRIPM); beam('mr2',(sx*0.36,Y0+0.17,1.305),(sx*0.36,Y0+0.36,0.17),0.034,STEEL)
    box('mbk',(0,Y0-1.03,0.62),(0.80,0.32,1.24),GRAPH,bev=0.03); box('mtop',(0,Y0-1.02,1.25),(0.82,0.36,0.05),GRAPH,bev=0.02); box('mcon',(0,Y0-0.82,2.02),(0.76,0.07,0.26),GRAPH,rot_=(R(-20),0,0),bev=0.02); box('mscr',(0,Y0-0.785,2.03),(0.34,0.02,0.15),SCRN,rot_=(R(-20),0,0),bev=0.003)
    st=[box('mst%d'%i,(0,0,-1),(0.63,RN+0.02,RS-0.004),BELT,bev=0.006) for i in range(N)]; ed=[box('med%d'%i,(0,0,-1),(0.632,0.022,0.03),LINE,bev=0.003) for i in range(N)]
    # one gait cycle = each foot takes one step = the stairs move by two steps; stance 0 .. 0.62 rides down with its step
    sf=0.62; v=2.0
    def pose(p):
        t=p%1.0; reset(); w=math.cos(2*math.pi*(t-0.05)); move('pelvis',(0.016*math.sin(2*math.pi*(t-0.06)),Y0+0.03,Z1+0.735+0.010*math.cos(4*math.pi*(t-0.30)))); rot('pelvis',R(10),'X'); rot('pelvis',R(-4*w),'Z'); rot('spine2',R(4*w),'Z'); rot('neck',R(-9),'X')
        for sgn,s,ph in ((1,'L',0.0),(-1,'R',0.5)):
            u=(t+ph)%1.0; k0=0.62      # steps above (+) the reference at touchdown
            K=[(i*sf/5,k0-v*sf*i/5) for i in range(6)]; ys=[(a,-RN*k) for a,k in K]; zs=[(a,RS*k) for a,k in K]; ye,ze=ys[-1][1],zs[-1][1]
            ys+=[(0.74,ye*0.62+0.03),(0.87,-0.105)]; zs+=[(0.72,ze+0.21),(0.85,RS*k0+0.085),(0.94,RS*k0+0.055)]; PK=[(0.0,0),(0.12,0),(0.40,-6),(0.54,-24),(0.64,-46),(0.76,-32),(0.88,-6)]; f=_per(PK,u); a=-R(f); own=Vector((0,-math.cos(a),-math.sin(a))); tw=1.0 if u<sf else max(0.0,1-(u-sf)/0.12)
            _ball_leg(s,sgn,(sgn*0.11,YS+_per(ys,u),Z1+BZ0+_per(zs,u)),f,x_out=0.04,pole=(0.10,-1,0.35),toe=tuple(own.lerp(Vector((0,-1,0)),tw) if f<0 else own))
        upd(); g={}
        for sgn,s in ((1,'L'),(-1,'R')): d=Vector((0,-0.52,0.26)).normalized(); g[s]=arm(s,sgn,Vector((sgn*0.36,Y0-0.27,1.525)),(sgn*0.5,0.9,-0.7),(0,-0.4,-1),bar=tuple(d),sq=0.03)
        if OPT.get('gdbg'): print('SM %.3f'%t,[(s,round((PB['foot'+s].head-PB['thigh'+s].head).length,3),tuple(round(x,2) for x in PB['toe'+s].head)) for s in 'LR'])
        return dict(t=t,g=g)
    def update(st_,p):
        for i in range(N):
            k=((i+0.62-v*st_['t']+3.0)%N)-3.0; y=YS-RN*k+0.045; z=Z1+RS*k; hid=k>3.72; st[i].location=(0,y,z-RS/2 if not hid else -1); ed[i].location=(0,y+RN/2,z-0.0145 if not hid else -1)
    return dict(F=0.0,pose=pose,update=update,cam=tuple(OPT.get('ml_cam',((3.30,Y0+0.30,1.75),(0.0,Y0-0.15,1.06),31))))

@ex
def rope_jumping():
    # Rope_Jumping: small jumps on the balls of the feet, one turn of the rope per jump, elbows close, the wrists turn the rope
    OPT.setdefault('pronfix',1); OPT.setdefault('hinge',1); activate(CARDP,('gastrocnemius','soleus','long head of biceps femoris','semitendinosus','clavicular part of&deltoid','flexor carpi','extensor carpi')); NS=30; seg=[cyl('jr%d'%i,(0,0,0),(0,0,1),0.0055,mat('jrope',(0.75,0.12,0.06),0.5)) for i in range(NS)]; hd={s:cyl('jh'+s,(0,0,0),(0,0,1),0.014,GRIPM) for s in 'LR'}
    def pose(p):
        t=p%1.0; air=0.36; u=(t-(0.5-air/2))/air; lf=0.075*4*u*(1-u) if 0<u<1 else 0.0; g_=1.0 if 0<u<1 else 0.0; c=math.cos(2*math.pi*(t-0.0)); kb=0.045*max(0.0,c)**1.0 if not g_ else 0.0; h1=22+16*(smooth(min(1,max(0,(t-0.18)/0.18))) if t<0.5 else 1-smooth(min(1,max(0,(t-0.62)/0.2))))
        reset(); move('pelvis',(0,Y0+0.01,0.836-kb+lf)); rot('pelvis',R(4),'X'); rot('neck',R(-3),'X')
        for sgn,s in ((1,'L'),(-1,'R')): _ball_leg(s,sgn,(sgn*0.065,Y0-0.13,BZ0+0.005+lf),-h1,x_out=0.05,pole=(0.10,-1,0.2),toe=(sgn*0.05,-1,-0.55*min(1.0,lf/0.03)))
        upd(); a=2*math.pi*(t-0.5); g={}; ax={}      # a = 0: the rope passes under the feet, moving backward ... it comes from the front overhead
        for sgn,s in ((1,'L'),(-1,'R')):
            sh=PB['upper'+s].head.copy(); w=Vector((sgn*0.40,sh.y-0.12,sh.z-0.40))+Vector((0,0.022*math.sin(a),-0.022*math.cos(a))); d=Vector((sgn*0.80,0.42*math.sin(a),-0.42*math.cos(a))).normalized(); g[s]=arm(s,sgn,w,(sgn*0.35,1.0,-0.3),(0,-0.2,1) if False else (-sgn*0.3,-1,0.2),bar=(sgn*0.9,-0.35,0.0),sq=0.03); ax[s]=d
        return dict(g=g,a=a,lf=lf,ax=ax)
    def update(st_,p):
        g=st_['g']; a=st_['a']; e={}
        for sgn,s in ((1,'L'),(-1,'R')): ka=(PB['index0'+s].head-PB['little0'+s].head).normalized(); e[s]=g[s]+ka*0.10; setcyl(hd[s],g[s]-ka*0.06,e[s])
        m=(e['L']+e['R'])/2; hw=(e['L']-e['R']).length/2; rd=Vector((0,math.sin(a),-math.cos(a))); D=(m.z-0.012) if math.cos(a)>0 else 0.98; w=0.5+0.5*math.cos(a); D=0.98+(m.z-0.012-0.98)*w; pts=[]
        for i in range(NS+1):
            x=-1+2*i/NS; y=1-abs(x)**2.6; pts.append(m+(e['L']-m)*(x*(1.0+0.0*y))+rd*D*y+Vector((x*0.10*math.sin(math.pi*min(1.0,abs(x)*1.0)),0,0)))
        for i in range(NS): setcyl(seg[i],pts[i],pts[i+1])
    return dict(F=0.0,pose=pose,update=update,cam=tuple(OPT.get('rj_cam',((2.30,Y0-2.75,1.35),(0.0,Y0+0.0,1.00),30))))
