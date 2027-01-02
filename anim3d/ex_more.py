# ex_more.py — exercises batch 1 (exec'd by ex_an.py; shares its globals)
# World: body faces -Y in rest; Y0/ZH = hip-root y/z. Lying supine = rot pelvis -90 about X (head -> +Y, face up).
IRON=mat('iron',(0.05,0.05,0.055),0.45,0.5); KNURL=mat('knurl',(0.55,0.56,0.58),0.45,0.85); DBH=mat('dbh',(0.035,0.035,0.04),0.6,0.2)
def group(name):
    e=bpy.data.objects.new(name,None); S.collection.objects.link(e); return e
def attach(o,e): o.parent=e; return o
def barbell(r_pl=0.16,half=1.0,nplate=1):
    """olympic-style bar along local X, centred at the empty's origin"""
    e=group('barbell')
    attach(cyl('bar',(-half*0.86,0,0),(half*0.86,0,0),RB,KNURL),e)
    for sx in (1,-1):
        attach(cyl('sleeve',(sx*half*0.86,0,0),(sx*half,0,0),0.025,STEEL),e); attach(cyl('collar',(sx*half*0.84,0,0),(sx*half*0.87,0,0),0.034,STEEL),e)
        for k in range(nplate):
            x0=half*0.875+k*0.034; attach(cyl('plate',(sx*x0,0,0),(sx*(x0+0.03),0,0),r_pl,IRON),e)
            attach(cyl('hub',(sx*(x0-0.002),0,0),(sx*(x0+0.032),0,0),0.045,BOLT),e)
        attach(cyl('clip',(sx*(half*0.875+nplate*0.034+0.002),0,0),(sx*(half*0.875+nplate*0.034+0.02),0,0),0.033,STEEL),e)
    return e
def dumbbell(r=0.05,hl=0.065,hw=0.07):
    e=group('dumbbell'); attach(cyl('dbh',(-hl,0,0),(hl,0,0),RB,KNURL),e)
    for sx in (1,-1): attach(cyl('dbhead',(sx*hl,0,0),(sx*(hl+hw),0,0),r,DBH),e)
    return e
def place(e,c,ax=(1,0,0)):
    """move a group so its local X runs along ax through c"""
    ax=Vector(ax).normalized(); e.location=c; e.rotation_euler=ax.to_track_quat('X','Z').to_euler()
def flat_bench(yc,BT,L=1.20,W=0.29,x=0.0):
    box('pad',(x,yc,BT-0.04),(W,L,0.08),PAD); box('frame',(x,yc,BT-0.10),(0.07,L-0.1,0.05),STEEL)
    for y in (yc-L/2+0.12,yc+L/2-0.12):
        box('leg',(x,y,(BT-0.12)/2),(0.06,0.056,BT-0.12),STEEL); box('foot',(x,y,0.025),(0.50,0.06,0.05),STEEL)
        for sx in (1,-1): box('cap',(x+sx*0.25,y,0.025),(0.045,0.07,0.056),RUB)
def supine(PZ,YH=None,tilt=0.0):
    reset(); rot('pelvis',R(-90+tilt),'X'); move('pelvis',(0,Y0 if YH is None else YH,PZ))
def feet_floor(YH,dy=0.44,wx=0.27):
    for sgn,s in ((1,'L'),(-1,'R')): leg(s,sgn,(sgn*wx,YH-dy,0.068),(sgn*0.35,-0.6,1.0),(sgn*0.05,-0.93,-0.36))
def shoulders(): return PB['upperL'].head.copy(),PB['upperR'].head.copy()
BENCH_ACT=(('pectoralis major',),('clavicular part of&deltoid','triceps brachii','anconeus','serratus anterior'))

@ex
def bench_press():
    BT=0.44; PZ=BT+0.122; YH=Y0; flat_bench(YH+0.30,BT)
    activate(*BENCH_ACT); bb=barbell()
    for sx in (1,-1):
        box('upr',(sx*0.56,YH+0.72,0.62),(0.06,0.06,1.24),STEEL); box('hook',(sx*0.56,YH+0.665,1.02),(0.07,0.06,0.05),STEEL); box('hk2',(sx*0.56,YH+0.64,1.05),(0.07,0.02,0.06),STEEL)
        box('ubase',(sx*0.56,YH+0.72,0.025),(0.12,0.55,0.05),STEEL)
    def pose(p):
        supine(PZ,YH); rot('neck',R(4),'X'); feet_floor(YH)
        shL,shR=shoulders(); sy=(shL.y+shR.y)/2; sz=(shL.z+shR.z)/2; e=p*p*(3-2*p)
        c=Vector((0,(sy-0.15)*(1-e)+(sy+0.005)*e,(PZ+0.170)*(1-e)+(sz+0.545)*e)); g={}
        for sgn,s in ((1,'L'),(-1,'R')):
            g[s]=arm(s,sgn,c+Vector((sgn*(0.36-0.02*e),0,0)),(sgn*0.9,-0.5,-0.45+0.3*e),(0,-1,0.15),sq=0.05,bar=(1,0,0))
        return dict(g=g)
    def update(st_,p):
        g=st_['g']; place(bb,(g['L']+g['R'])/2,g['L']-g['R'])
    return dict(F=0.0,pose=pose,update=update,cam=((2.45,YH-1.35,1.70),(0.0,YH+0.18,0.62),46))

def incline_bench(PH,ST,ang=30.0):
    """seat + back pad inclined ang deg; PH = pelvis-head world point; returns torso dir t and back normal n"""
    a=R(ang); t=Vector((0,math.cos(a),math.sin(a))); n=Vector((0,math.sin(a),-math.cos(a)))
    box('seat',(0,PH.y+0.01,ST-0.045),(0.30,0.32,0.08),PAD,(R(3),0,0))
    c=PH+n*(0.122+0.04)+t*0.44; box('back',c,(0.29,0.96,0.08),PAD,(a,0,0))
    box('spine',c+n*0.07,(0.07,0.90,0.05),STEEL,(a,0,0))
    low=c+n*0.07-t*0.42; box('post',(0,low.y,low.z/2),(0.06,0.06,low.z),STEEL); box('spost',(0,PH.y-0.02,(ST-0.08)/2),(0.06,0.06,ST-0.08),STEEL)
    hi=c+n*0.07+t*0.40; box('hpost',(0,hi.y,hi.z/2),(0.06,0.06,hi.z),STEEL)
    for y in (PH.y-0.10,hi.y): box('foot',(0,y,0.025),(0.50,0.06,0.05),STEEL); [box('cap',(sx*0.25,y,0.025),(0.045,0.07,0.056),RUB) for sx in (1,-1)]
    box('rail',(0,(PH.y-0.10+hi.y)/2,0.03),(0.07,hi.y-PH.y+0.10,0.05),STEEL)
    return t,n
def press_pose(PZ,YH,ang,bot,top,wb,wt,pole_b,pole_t,p,impl):
    """generic lying/inclined press; bot/top = bar centre in chest-local rest coords (x ignored) or world callables"""
    if ang==0: supine(PZ,YH)
    else: reset(); rot('pelvis',R(-90+ang),'X'); move('pelvis',(0,YH,PZ))
    rot('neck',R(4 if ang==0 else -6),'X'); feet_floor(YH,0.44 if ang==0 else 0.40)
    e=p*p*(3-2*p); Tc=tf('chest'); shL,shR=shoulders(); sm=(shL+shR)/2
    cb=Tc@Vector(bot); ct=sm+Vector(top); c=cb.lerp(ct,e); g={}
    for sgn,s in ((1,'L'),(-1,'R')):
        w=wb+(wt-wb)*e; pole=Vector(pole_b).lerp(Vector(pole_t),e)
        g[s]=arm(s,sgn,c+Vector((sgn*w,0,0)),(sgn*pole.x,pole.y,pole.z),(0,-1,0.15) if ang==0 else (0,-0.5,-0.5),sq=0.05,bar=(1,0,0) if impl=='bar' else None)
    return dict(g=g)
def upd_bar(bb):
    def f(st_,p): g=st_['g']; place(bb,(g['L']+g['R'])/2,g['L']-g['R'])
    return f
def upd_db(dbs):
    def f(st_,p):
        for s in 'LR': place(dbs[s],st_['g'][s],KA[s])
    return f
def rack(YH,yoff,hz,top=None):
    for sx in (1,-1):
        top_=top or hz+0.22
        box('upr',(sx*0.56,YH+yoff,top_/2),(0.06,0.06,top_),STEEL); box('hook',(sx*0.56,YH+yoff-0.055,hz),(0.07,0.06,0.05),STEEL); box('hk2',(sx*0.56,YH+yoff-0.08,hz+0.03),(0.07,0.02,0.06),STEEL)
        box('ubase',(sx*0.56,YH+yoff,0.025),(0.12,0.55,0.05),STEEL)

@ex
def incline_press():
    ST=0.45; PZ=ST+0.13; YH=Y0; PH=Vector((0,YH,PZ)); incline_bench(PH,ST); rack(YH,0.66,1.30)
    activate(('clavicular head of pectoralis major','sternocostal head of pectoralis major'),('clavicular part of&deltoid','triceps brachii','anconeus','serratus anterior','abdominal part of pectoralis major'))
    bb=barbell()
    def pose(p): return press_pose(PZ,YH,30,(0,-0.236-0.032,1.30),(0,0.0,0.545),0.36,0.34,(0.9,-0.1,-0.75),(0.9,0.0,-0.4),p,'bar')
    return dict(F=0.0,pose=pose,update=upd_bar(bb),cam=((2.55,YH-1.55,1.85),(0.0,YH+0.18,0.78),44))

@ex
def db_bench_press():
    BT=0.44; PZ=BT+0.122; YH=Y0; flat_bench(YH+0.30,BT)
    activate(*BENCH_ACT); dbs={s:dumbbell() for s in 'LR'}
    def pose(p): return press_pose(PZ,YH,0,(0,-0.23-0.075,1.19),(0,0.0,0.53),0.30,0.175,(0.9,-0.5,-0.45),(0.9,-0.3,-0.2),p,'db')
    return dict(F=0.0,pose=pose,update=upd_db(dbs),cam=((2.45,YH-1.35,1.70),(0.0,YH+0.18,0.62),46))

@ex
def db_incline_press():
    ST=0.45; PZ=ST+0.13; YH=Y0; PH=Vector((0,YH,PZ)); incline_bench(PH,ST)
    activate(('clavicular head of pectoralis major','sternocostal head of pectoralis major'),('clavicular part of&deltoid','triceps brachii','anconeus','serratus anterior'))
    dbs={s:dumbbell() for s in 'LR'}
    def pose(p): return press_pose(PZ,YH,30,(0,-0.236-0.075,1.27),(0,0.0,0.53),0.30,0.175,(0.9,-0.1,-0.75),(0.9,0.0,-0.4),p,'db')
    return dict(F=0.0,pose=pose,update=upd_db(dbs),cam=((2.55,YH-1.55,1.85),(0.0,YH+0.18,0.78),44))

FLAT=(0.08,0.10,0.05)
def flat_hand(s,fwd,palm=None):
    aim('hand'+s,fwd)
def floor_mat(yc,L=1.95,W=0.66): box('mat',(0,yc,0.006),(W,L,0.012),MATM,None,0.003)
def smooth(p): return p*p*(3-2*p)
ERECT=('longissimus thoracis','iliocostalis lumborum','iliocostalis thoracis','spinalis thoracis','multifidus lumborum')

@ex
def bird_dog():
    OPT.setdefault('pronfix',1); YH=Y0+0.30; PZ=0.485; floor_mat(YH-0.15)
    activate(('gluteus maximus',)+ERECT,('clavicular part of&deltoid','acromial part of&deltoid','long head of biceps femoris','semitendinosus','semimembranosus','gluteus medius'),through=ERECT)
    def pose(p):
        e=smooth(p); reset(); rot('pelvis',R(76),'X'); move('pelvis',(0,YH,PZ)); rot('neck',R(-14),'X'); rot('head',R(-4),'X')
        for sgn,s in ((1,'L'),(-1,'R')):
            hip=PB['thigh'+s].head.copy(); kneel=Vector((sgn*0.105,hip.y-0.01,0.05))
            sup=Vector((sgn*0.11,hip.y+0.39,0.085)); ext=Vector((sgn*0.10,hip.y+0.76,hip.z+0.03))
            if s=='L': a=sup.lerp(ext,e); leg(s,sgn,a,(0,-1.0+0.9*e,-1.0+0.6*e),Vector((0,1,-0.05)).lerp(Vector((0,0.25,-1)),e))
            else: leg(s,sgn,sup,(0,-1,-1),(0,1,-0.05))
        for sgn,s in ((1,'L'),(-1,'R')):
            sh=PB['upper'+s].head.copy(); sup=Vector((sgn*0.17,sh.y-0.02,0.045))
            if s=='R':
                ext=Vector((sgn*0.16,sh.y-0.60,sh.z+0.04)); w=sup.lerp(ext,e)
                arm(s,sgn,w,Vector((sgn*0.3,1.0,-1.0)).lerp(Vector((sgn*0.6,0.2,1.0)),e),Vector((0,1,0)).lerp(Vector((0,0,-1)),e),curl=FLAT,grab=False,via=tf('chest').to_3x3()@Vector((0,-1,0)),roll=OPT.get('bdroll',90)*e)      # flexion through the front + humeral rotation: no twisted shoulder, palm down
                fd=(PB['hand'+s].head-PB['fore1'+s].head).normalized(); flat_hand(s,Vector((0,-1,-0.06)).lerp(fd,e))
            else: arm(s,sgn,sup,(sgn*0.2,1,-1),(0,1,0),curl=FLAT,grab=False); flat_hand(s,(0,-1,-0.06))      # support hand: palm faces the feet before the wrist extends (not along the vertical forearm)
        return {}
    return dict(F=0.0,pose=pose,update=lambda st_,p:None,cam=((2.45,YH-1.55,1.25),(0.0,YH-0.28,0.45),44),glowf=lambda q:0.35+0.65*q)

@ex
def glute_bridge():
    OPT.setdefault('pronfix',1)      # forearm on the pronation side only (tools/twcheck.sh)
    YS=Y0+0.40; floor_mat(YS-0.25); D_=0.45; PM=R(21)
    activate(('gluteus maximus',),('long head of biceps femoris','semitendinosus','semimembranosus','gluteus medius','longissimus','iliocostalis','multifidus'),through=ERECT)
    def hipz(ph): return D_*math.sin(ph)+0.142*math.cos(ph)
    def pose(p):
        ph=PM*smooth(p); h=hipz(ph); yh=YS-D_*math.cos(ph)+0.122*math.sin(ph)
        reset(); rot('pelvis',R(-90)-ph,'X'); move('pelvis',(0,yh,h)); aim('neck',Vector((0,1,OPT.get('gb_n0',0.25))).lerp(Vector((0,1,OPT.get('gb_n1',0.60))),p)); aim('head',(0,1,OPT.get('gb_h',0.25)))      # head lifted a little: aimed flat it sank 2-3.6 cm into the floor (FLOOR check)
        yk=YS-D_*math.cos(PM)+0.122*math.sin(PM)-0.41*math.cos(PM)
        for sgn,s in ((1,'L'),(-1,'R')): leg(s,sgn,(sgn*0.13,yk,0.07),(sgn*0.15,-0.4,1.0))
        for sgn,s in ((1,'L'),(-1,'R')):
            sh=PB['upper'+s].head.copy(); arm(s,sgn,(sgn*0.25,sh.y-0.50,OPT.get('fh_z',0.05)),(sgn*1.0,0.2,0.5),(0,0,-1),curl=FLAT,grab=False); flat_hand(s,(sgn*0.05,-1,0.0))      # palms on the mat (were up to 18 mm under the floor)
        return {}
    return dict(F=0.0,pose=pose,update=lambda st_,p:None,cam=((2.45,Y0-1.35,1.25),(0.0,Y0+0.15,0.30),44))

@ex
def dead_bug():
    YH=Y0; PZ=0.142; floor_mat(YH+0.30)
    activate(('rectus abdominis','external oblique'),('iliacus','psoas','rectus femoris','clavicular part of&deltoid','serratus anterior'))
    def pose(p):
        e=smooth(p); supine(PZ,YH); rot('neck',R(10),'X')
        for sgn,s in ((1,'L'),(-1,'R')):
            hip=PB['thigh'+s].head.copy(); tab=Vector((sgn*0.11,hip.y-0.33,hip.z+0.41-0.06))
            if s=='L': ext=Vector((sgn*0.10,hip.y-0.75,0.16)); leg(s,sgn,tab.lerp(ext,e),(0,-0.6+0.6*e,1),Vector((0,-0.15,1.0)).lerp(Vector((0,-0.5,0.85)),e))
            else: leg(s,sgn,tab,(sgn*0.1,-0.6,1),(0,-0.15,1.0))
        for sgn,s in ((1,'L'),(-1,'R')):
            sh=PB['upper'+s].head.copy(); up=Vector((sgn*0.16,sh.y-0.02,sh.z+0.60))
            if s=='R': over=Vector((sgn*0.17,sh.y+0.60,0.16)); arm(s,sgn,up.lerp(over,e),(sgn*1,0,0),Vector((-sgn,0,0)),curl=FLAT,grab=False,via=(tf('chest').to_3x3()@Vector((0,-1,0)) if OPT.get('dbvia',1) else None))      # overhead through flexion (the straight-up path from the rest pose is undefined): palm keeps facing in
            else: arm(s,sgn,up,(sgn*1,0,0),(-sgn,0,0),curl=FLAT,grab=False)
            flat_hand(s,(PB['hand'+s].head-PB['fore1'+s].head).normalized())
        return {}
    return dict(F=0.0,pose=pose,update=lambda st_,p:None,cam=((2.40,YH-1.35,1.30),(0.0,YH+0.15,0.32),44))

@ex
def side_plank():
    OPT.setdefault('pronfix',1)      # forearm on the pronation side only (tools/twcheck.sh)
    floor_mat(Y0,0.70,2.0) if False else box('mat',(-0.25,Y0-0.05,0.006),(2.0,0.70,0.012),MATM,None,0.003)
    activate(('external oblique','rectus abdominis'),('gluteus medius','gluteus maximus','quadratus lumborum','acromial part of&deltoid','serratus anterior'))
    SHZ=OPT.get('sp_shz',0.34); ANK=OPT.get('sp_ank',0.065)
    def body_at(a,pz,px=0.0):
        reset(); rot('pelvis',R(-90)+a,'Y'); move('pelvis',(px,Y0,pz))
    def solve(a):     # pelvis height that puts the right shoulder at SHZ for torso angle a
        body_at(a,1.0); return 1.0+(SHZ-PB['upperR'].head.z)
    A1=R(17.0)
    for _ in range(12):          # full plank: also the right ankle on the floor
        pz=solve(A1); body_at(A1,pz); dz=PB['shinR'].tail.z-ANK
        if abs(dz)<0.002: break
        A1+=dz/1.25
    PZ1=solve(A1); body_at(A1,PZ1); ankR=PB['shinR'].tail.copy(); ankL=PB['shinL'].tail.copy(); shx=PB['upperR'].head.x
    def pose(p):
        e=smooth(p); a=A1*e+R(30)*(1-e); pz=solve(a); body_at(a,pz)
        dx=shx-PB['upperR'].head.x; move('pelvis',(dx,Y0,pz))
        for sgn,s,ak in ((1,'L',ankL),(-1,'R',ankR)): leg(s,sgn,ak,(0,-1,0.2),tuple(OPT.get('sp_fR',(-0.1,-0.99,0.0))) if s=='R' else tuple(OPT.get('sp_fL',(-0.1,-0.99,0.0))))      # feet forward on their outer edges: aimed down the lower foot was 8 cm in the floor
        sh=PB['upperR'].head.copy(); arm('R',-1,Vector((sh.x-0.02,sh.y-0.25,OPT.get('sp_wz',0.06))),(0,0.3,-1),(0,1,0),curl=FLAT,grab=False); flat_hand('R',(0,-1,-0.04))
        shL=PB['upperL'].head.copy(); up_=shL+Vector((0.0,-0.02,0.57)); arm('L',1,up_,(0,1,0.2),(0,-1,0),curl=FLAT,grab=False); flat_hand('L',(0,-0.05,1))
        rot('neck',R(-4),'Y')
        return {}
    return dict(F=0.0,pose=pose,update=lambda st_,p:None,cam=((0.45,Y0-3.05,1.15),(-0.18,Y0,0.42),32))

@ex
def db_row():
    OPT.setdefault('pronfix',1)      # forearm on the pronation side only (tools/twcheck.sh)
    BT=0.44; flat_bench(Y0-0.05,BT,x=0.12); PZ=BT+0.05+0.405; YH=Y0+0.20
    activate(('latissimus dorsi right','teres major right','rhomboid major right','rhomboid minor right','transverse part of trapezius right','ascending part of trapezius right','scapular spinal part of deltoid right'),('biceps brachii right','brachialis right','brachioradialis right','infraspinatus right','teres minor right'))
    db=dumbbell(0.055,0.065,0.08)
    def pose(p):
        e=smooth(p); reset(); rot('pelvis',R(78),'X'); rot('pelvis',R(-3),'Y'); move('pelvis',(0.02,YH,PZ)); rot('neck',R(-12),'X'); spine(0)
        hip=PB['thighL'].head.copy(); leg('L',1,(0.11,hip.y+0.40,BT+0.075),(0,-1,-1),(0,1,-0.1))
        leg('R',-1,(-0.30,YH-0.02,0.068),(-0.3,-1,0.4),(-0.2,-0.93,-0.36))
        shL=PB['upperL'].head.copy(); arm('L',1,(0.16,shL.y-0.04,BT+0.045),(0.2,1,-1),(0,1,0),curl=FLAT,grab=False); flat_hand('L',(0,-1,-0.05))
        sh=PB['upperR'].head.copy(); low=Vector((sh.x+0.03,sh.y-0.03,sh.z-OPT.get('dr_drop',0.555))); high=Vector((sh.x-0.035,sh.y+0.21,sh.z-0.16))
        rot('clavR',R(6*e),'Y')
        g=arm('R',-1,low.lerp(high,e),(-0.15,1.0,0.6),(1,0,0),sq=0.06)
        return dict(g=g)
    def update(st_,p): place(db,st_['g'],KA['R'])
    return dict(F=0.0,pose=pose,update=update,cam=((-2.25,Y0+1.55,1.75),(0.0,Y0-0.15,0.70),44))

@ex
def bent_row():
    OPT.setdefault('pronfix',1)      # forearm on the pronation side only (tools/twcheck.sh)
    YH=Y0+0.12; PZ=0.77
    activate(('latissimus dorsi','teres major','rhomboid','transverse part of&trapezius','ascending part of&trapezius','scapular spinal part of deltoid'),('biceps brachii','brachialis','brachioradialis','infraspinatus','teres minor','longissimus','iliocostalis'))
    bb=barbell()
    def pose(p):
        e=smooth(p); reset(); rot('pelvis',R(48),'X'); move('pelvis',(0,YH,PZ)); rot('spine3',R(-4),'X'); rot('neck',R(-22),'X')
        for sgn,s in ((1,'L'),(-1,'R')): leg(s,sgn,(sgn*0.15,Y0-0.03,0.068),(sgn*0.15,-1,0.1),(sgn*0.12,-0.93,-0.36))
        T2=tf('spine2'); belly=T2@Vector((0,-0.245,1.06)); g={}
        for sgn,s in ((1,'L'),(-1,'R')):
            sh=PB['upper'+s].head.copy(); low=Vector((sgn*0.25,sh.y-0.02,sh.z-OPT.get('br_drop',0.555))); high=Vector((sgn*0.25,belly.y,belly.z))
            g[s]=arm(s,sgn,low.lerp(high,e),(sgn*0.45,1.0,0.3),(0,1,0),sq=0.05,bar=(1,0,0))
        return dict(g=g)
    return dict(F=0.0,pose=pose,update=upd_bar(bb),cam=((2.35,Y0+1.75,1.85),(0.0,Y0-0.05,0.78),42))

# ======================= batch 2
LAT_ACT=(('latissimus dorsi','teres major','rhomboid','ascending part of&trapezius','transverse part of&trapezius'),('biceps brachii','brachialis','brachioradialis','scapular spinal part of deltoid','infraspinatus','teres minor'))
def stand_legs(YF=None,wx=0.14,pole_y=-1.0,foot_out=0.10):
    YF=Y0-0.02 if YF is None else YF
    for sgn,s in ((1,'L'),(-1,'R')): leg(s,sgn,(sgn*wx,YF,0.068),(sgn*0.25,pole_y,0.15),(sgn*foot_out,-0.93,-0.36))

@ex
def superman():
    floor_mat(Y0-0.15); PZ=0.152
    activate(ERECT+('gluteus maximus',),('ascending part of&trapezius','transverse part of&trapezius','scapular spinal part of deltoid','long head of biceps femoris','semitendinosus','semimembranosus'),through=ERECT)
    def pose(p):
        e=smooth(p); reset(); rot('pelvis',R(90-3*e),'X'); move('pelvis',(0,Y0+0.05,PZ))
        for b,k in (('spine1',5),('spine2',6),('spine3',6),('chest',4)): rot(b,R(-k*e),'X')
        rot('neck',R(-8-8*e),'X')
        for sgn,s in ((1,'L'),(-1,'R')):
            hip=PB['thigh'+s].head.copy(); leg(s,sgn,(sgn*0.11,hip.y+0.76,OPT.get('sm_az',0.085)+0.13*e),(0,0,-1),tuple(OPT.get('sm_fd',(0,0.94,-0.30))))      # feet lie back along the floor: pointing down they went 10 cm into it (FLOOR check)
        for sgn,s in ((1,'L'),(-1,'R')):
            sh=PB['upper'+s].head.copy(); arm(s,sgn,(sgn*0.24,sh.y-0.56,0.045+0.17*e),(sgn*0.5,0,1),(0,0,-1),curl=FLAT,grab=False); flat_hand(s,(0,-1,-0.05+0.15*e))
        return {}
    return dict(F=0.0,pose=pose,update=lambda st_,p:None,cam=((2.45,Y0-1.20,1.05),(0.0,Y0+0.0,0.18),40))

@ex
def smith_incline():
    ST=0.45; PZ=ST+0.13; YH=Y0; PH=Vector((0,YH,PZ)); incline_bench(PH,ST)
    activate(('clavicular head of pectoralis major','sternocostal head of pectoralis major'),('clavicular part of&deltoid','triceps brachii','anconeus','serratus anterior'))
    bb=barbell(); sl={sx:box('slide',(0,0,0),(0.07,0.09,0.12),STEEL) for sx in (1,-1)}
    st0={}
    def pose(p):
        e=smooth(p); r=press_pose(PZ,YH,30,(0,-0.236-0.032,1.30),(0,0,0.5),0.36,0.36,(0.9,-0.1,-0.75),(0.9,0.0,-0.4),0.0,'bar')
        if 'c' not in st0:
            st0['c']=(r['g']['L']+r['g']['R'])/2
            for sx in (1,-1):
                for y in (-0.06,0.06): box('rail',(sx*0.66,st0['c'].y+y,1.10),(0.045,0.045,2.20),STEEL)
                box('rbase',(sx*0.66,st0['c'].y,0.03),(0.12,0.70,0.06),STEEL)
            box('top',(0,st0['c'].y,2.20),(1.45,0.18,0.07),STEEL)
        c=st0['c']+Vector((0,0,OPT.get('si_up',0.37)*e)); g={}      # 0.50 was past full reach: fists up to 7 cm off the bar at the top, snapping (tools/jerkscan.py)
        for sgn,s in ((1,'L'),(-1,'R')): g[s]=arm(s,sgn,c+Vector((sgn*0.36,0,0)),Vector((sgn*0.9,-0.1,-0.75)).lerp(Vector((sgn*0.9,0.0,-0.4)),e),(0,-0.5,-0.5),sq=0.05,bar=(1,0,0))
        return dict(g=g)
    def update(st_,p):
        g=st_['g']; c=(g['L']+g['R'])/2; place(bb,c,Vector((1,0,0)))
        for sx in (1,-1): sl[sx].location=(sx*0.66,c.y,c.z)
    return dict(F=0.0,pose=pose,update=update,cam=((2.55,YH-1.65,1.85),(0.0,YH+0.18,0.85),42))

@ex
def close_pulldown():
    F=ZH-0.445; ty=Y0-1.05; H=2.25
    activate(*LAT_ACT)
    box('seat',(0,Y0+0.03,F+0.31),(0.36,0.40,0.07),PAD); box('seatpost',(0,Y0+0.03,F+0.16),(0.07,0.07,0.26),STEEL)
    box('rail',(0,Y0-0.50,F+0.04),(0.08,1.30,0.06),STEEL)
    for y in (0.20,-1.05): box('foot',(0,Y0+y,F+0.025),(0.62,0.07,0.05),STEEL); [box('cap',(sx*0.31,Y0+y,F+0.025),(0.045,0.08,0.056),RUB) for sx in (1,-1)]
    for sx in (1,-1): cyl('roll',(sx*0.05,Y0-0.27,ZH+0.115),(sx*0.26,Y0-0.27,ZH+0.115),0.055,PAD)
    cyl('rollbar',(-0.26,Y0-0.27,ZH+0.115),(0.26,Y0-0.27,ZH+0.115),0.014,STEEL); box('rollpost',(0,Y0-0.27,(F+0.07+ZH+0.115)/2),(0.05,0.05,ZH+0.115-F-0.07),STEEL)
    st=Stack(ty,F,H); py=Y0-0.06; pz=F+H-0.11
    beam('arm',(0,ty,F+H),(0,py+0.10,F+H),0.07,STEEL); pulley((0,py,pz)); cable((0,py+0.055,pz+0.055),(0,ty,pz+0.055))
    gL=cyl('gl',(0,0,0),(0.13,0,0),RB,PAD); gR=cyl('gr',(0,0,0),(0.13,0,0),RB,PAD); vL=cyl('vl',(0,0,0),(0,0,1),0.012,STEEL); vR=cyl('vr',(0,0,0),(0,0,1),0.012,STEEL); c1=cable((0,0,0),(0,0,1))
    Z0=ZH+1.00; Z1=ZH+0.47
    def pose(p):
        reset(); spine(-(6+10*p)); rot('chest',R(-6*p),'X'); rot('neck',R(4+3*p),'X'); rot('head',R(-10*(1-p)+4),'X')
        bz=Z0+(Z1-Z0)*p; by=Y0-0.06-0.20*p-0.05*math.sin(math.pi*p); g={}
        for sgn,s in ((1,'L'),(-1,'R')):
            rot('clav'+s,R(-sgn*(OPT.get('cpclav',25)-(OPT.get('cpclav',25)+8)*p)),'Y')
            leg(s,sgn,(sgn*0.12,Y0-0.40,F+0.065),(0,0,1))
            g[s]=arm(s,sgn,(sgn*0.075,by,bz),(sgn*0.8,0.45+0.3*p,-0.25-0.45*p),(-sgn,0,0),sq=0.05*p,bar=(0,1,0),via=(tf('chest').to_3x3()@Vector((0,-1,0)) if OPT.get('cpvia',1) else None),roll=OPT.get('cproll',-30)*(1-p))
        return dict(g=g)
    z_top=[None]
    def update(st_,p):
        gl,gr=st_['g']['L'],st_['g']['R']; ax=Vector((0,1,0))
        setcyl(gL,gl-ax*0.065,gl+ax*0.065); setcyl(gR,gr-ax*0.065,gr+ax*0.065)
        apex=(gl+gr)/2+Vector((0,0.0,0.16)); setcyl(vL,gl+ax*0.065,apex); setcyl(vR,gr+ax*0.065,apex); setcyl(c1,apex,(0,py,pz))
        if z_top[0] is None: z_top[0]=apex.z
        st.set(max(0.0,z_top[0]-apex.z))
    return dict(F=F,pose=pose,update=update,cam=((2.45,Y0+2.55,F+1.75),(0.0,Y0-0.30,F+1.02),49))

@ex
def assisted_pullup():
    HZ=2.05; HY=Y0-0.02
    activate(*LAT_ACT)
    for sx in (1,-1):
        box('upr',(sx*0.50,Y0+0.32,1.20),(0.08,0.08,2.40),STEEL); box('ubase',(sx*0.50,Y0+0.10,0.03),(0.12,1.10,0.06),STEEL)
        beam('harm',(sx*0.50,Y0+0.32,HZ),(sx*0.44,HY,HZ),0.05,STEEL); cyl('hgrip',(sx*0.44,HY,HZ),(sx*0.21,HY,HZ),RB,PAD)
    box('top',(0,Y0+0.32,2.40),(1.10,0.09,0.09),STEEL)
    pad=box('kpad',(0,0,0),(0.40,0.30,0.08),PAD); lever=beam('lever',(0,0,0),(0,0,1),0.05,STEEL)
    st=Stack(Y0+0.75,0.0,2.25)
    ZB=None
    def pose(p):
        e=smooth(p); reset(); spine(-4); rot('neck',R(-6*e),'X')
        pz=0.95+0.42*e; move('pelvis',(0,Y0+0.02,pz)); g={}
        for sgn,s in ((1,'L'),(-1,'R')):
            hip=PB['thigh'+s].head.copy(); knee=Vector((sgn*0.11,hip.y-0.03,hip.z-0.40)); ank=knee+Vector((0,0.34,-0.04))
            leg(s,sgn,ank,(0,-1,0),(0,0.95,-0.3))
            rot('clav'+s,R(-sgn*(18-14*e)),'Y')
            g[s]=arm(s,sgn,(sgn*0.30,HY,HZ),(sgn*1.0,0.25,-0.5),(0,-1,0),sq=0.05,bar=(1,0,0))
        return dict(g=g,k=(PB['shinL'].head+PB['shinR'].head)/2)
    def update(st_,p):
        k=st_['k']; pad.location=(0,k.y+0.12,k.z-0.095); setbeam(lever,Vector((0,k.y+0.12,k.z-0.13)),Vector((0,Y0+0.32,0.60)))
        st.set(0.25*smooth(p))
    return dict(F=0.0,pose=pose,update=update,cam=((2.55,Y0+2.85,1.75),(0.0,Y0+0.0,1.38),34))

@ex
def leg_extension():
    PZ=0.56; YH=Y0
    activate(('rectus femoris','vastus'),('sartorius','tensor fasciae'))
    box('seat',(0,YH-0.16,PZ-OPT.get('le_sz',0.185)),(0.38,0.46,0.08),PAD); box('back',(0,YH+0.19,PZ+0.30),(0.36,0.08,0.62),PAD,(R(-8),0,0))
    box('spost',(0,YH-0.10,(PZ-0.20)/2),(0.08,0.08,PZ-0.20),STEEL); box('bpost',(0,YH+0.27,(PZ+0.55)/2),(0.06,0.06,PZ+0.55),STEEL); box('base',(0,YH-0.10,0.03),(0.60,1.0,0.06),STEEL)
    HZ=PZ-OPT.get('le_hz',0.075)      # handle height: at PZ-0.10 the hands were 16 mm short of them
    for sx in (1,-1): cyl('hdl',(sx*0.25,YH-0.07,HZ),(sx*0.25,YH+0.16,HZ),RB,PAD); box('hpost',(sx*0.25,YH+0.135,HZ-0.07),(0.03,0.03,0.12),STEEL)      # post at the far end, clear of the fingers
    roll=cyl('roll',(-0.22,0,0),(0.22,0,0),0.05,PAD); lv={sx:beam('lv',(0,0,0),(0,0,1),0.04,STEEL) for sx in (1,-1)}; st=Stack(YH+0.62,0.0,1.4,x0=0.55)
    kn={}
    def pose(p):
        e=smooth(p); reset(); rot('pelvis',R(-4),'X'); move('pelvis',(0,YH,PZ)); spine(0); ph=R(5+80*e)
        for sgn,s in ((1,'L'),(-1,'R')):
            aim('thigh'+s,(sgn*0.03,-1,-0.03)); sd=Vector((0,-math.sin(ph),-math.cos(ph))); aim('shin'+s,sd); aim('foot'+s,sd.cross(Vector((1,0,0)))+sd*OPT.get('lepf',0.35))      # toes forward/up: foot square to the shin on the front side
            kn[s]=PB['shin'+s].head.copy()
            arm(s,sgn,(sgn*OPT.get('le_hx',0.25),YH+OPT.get('le_hy',0.035),PZ-OPT.get('le_hz',0.075)),(sgn*1,0.3,-0.2),(-sgn,0,0),bar=(0,1,0))
        a=(PB['shinL'].tail+PB['shinR'].tail)/2; n=Vector((0,-math.cos(ph),math.sin(ph)))
        return dict(a=a,n=n,ph=ph,sd=Vector((0,-math.sin(ph),-math.cos(ph))))
    def update(st_,p):
        c=st_['a']+st_['n']*0.075-st_['sd']*OPT.get('lepu',0.09)      # pad on the front of the lower shin, above the instep
        setcyl(roll,c+Vector((-0.22,0,0)),c+Vector((0.22,0,0))); kc=(kn['L']+kn['R'])/2
        for sx in (1,-1): setbeam(lv[sx],Vector((sx*0.24,kc.y,kc.z)),c+Vector((sx*0.24,0,0)))
        st.set(0.28*smooth(p))
    return dict(F=0.0,pose=pose,update=update,cam=((2.35,YH-1.85,1.35),(0.0,YH-0.25,0.55),44))

@ex
def lateral_raise():
    activate(('acromial part of deltoid',),('clavicular part of deltoid','scapular spinal part of deltoid','supraspinatus','descending part of&trapezius'))
    dbs={s:dumbbell(0.045,0.06,0.06) for s in 'LR'}
    def pose(p):
        e=smooth(p); reset(); stand_legs(); g={}
        for sgn,s in ((1,'L'),(-1,'R')):
            sh=PB['upper'+s].head.copy(); lo=Vector((sgn*0.22,sh.y-0.06,sh.z-0.58)); a=R(12+78*e); L=0.57
            hi=sh+Vector((sgn*math.sin(a)*L,-0.06,-math.cos(a)*L)); w=hi
            g[s]=arm(s,sgn,w,(sgn*0.3,0.6,-0.4+0.5*e),Vector((-sgn,0,0)).lerp(Vector((0,0,-1)),e),sq=0.04)
        return dict(g=g)
    return dict(F=0.0,pose=pose,update=upd_db(dbs),cam=((1.95,Y0-2.95,1.45),(0.0,Y0,0.98),38))

@ex
def back_squat():
    OPT.setdefault("devmax",50)      # wide grip, forearms angled out: more ulnar deviation so the bar lies across the palm
    activate(('rectus femoris','vastus','gluteus maximus'),('adductor magnus','longissimus','iliocostalis','soleus','gastrocnemius'),through=ERECT)
    bb=barbell(0.225,1.05,1)
    for sx in (1,-1):
        box('upr',(sx*0.62,Y0+0.52,0.90),(0.07,0.07,1.80),STEEL); box('hook',(sx*0.62,Y0+0.46,1.38),(0.07,0.07,0.05),STEEL); box('ubase',(sx*0.62,Y0+0.52,0.03),(0.12,0.80,0.06),STEEL)
    def pose(p):
        e=smooth(p); reset(); pz=0.82-0.32*e; py=Y0+0.02+0.20*e
        rot('pelvis',R(4+36*e),'X'); move('pelvis',(0,py,pz)); rot('neck',R(-12*e),'X'); rot('head',R(-6*e),'X')
        for sgn,s in ((1,'L'),(-1,'R')): leg(s,sgn,(sgn*0.20,Y0-0.04,0.068),(sgn*0.45,-1,0.1),(sgn*0.30,-0.88,-0.36))
        Tc=tf('chest'); c=Tc@Vector((0,0.045,1.395)); g={}; ax=(Tc.to_3x3()@Vector((1,0,0))).normalized()
        for sgn,s in ((1,'L'),(-1,'R')):
            rot('clav'+s,R(sgn*-10),'Z'); g[s]=arm(s,sgn,c+ax*sgn*0.42,Tc.to_3x3()@Vector((sgn*0.6,0.5,-1.0)),Tc.to_3x3()@Vector((0,-1,0.6)),sq=0.0,bar=ax,curl=CURL_RING,roll=OPT.get('sqroll',-35))      # humeral external rotation holds the low bar; forearm stays near 0 instead of -36 supination
        return dict(g=g,c=c,ax=ax)
    def update(st_,p): place(bb,st_['c'],st_['ax'])
    return dict(F=0.0,pose=pose,update=update,cam=((2.45,Y0-1.85,1.40),(0.0,Y0+0.08,0.85),40))

@ex
def romanian_deadlift():
    OPT.setdefault('pronfix',1)      # forearm on the pronation side only (tools/twcheck.sh)
    activate(('long head of biceps femoris','semitendinosus','semimembranosus','gluteus maximus'),('short head of biceps femoris','adductor magnus','longissimus','iliocostalis','multifidus'),through=ERECT)
    bb=barbell(0.225,1.05,1)
    def pose(p):
        e=smooth(p); reset(); pz=0.81-0.06*e; py=Y0+0.24*e
        rot('pelvis',R(2+66*e),'X'); move('pelvis',(0,py,pz)); rot('spine3',R(-3*e),'X'); rot('neck',R(-30*e),'X')
        for sgn,s in ((1,'L'),(-1,'R')): leg(s,sgn,(sgn*0.14,Y0-0.03,0.068),(sgn*0.15,-1,0.05),(sgn*0.10,-0.93,-0.36))
        sm=_shmid(); Lh=OPT.get('rdl_L',0.592); y=sm.y; z=sm.z-Lh      # the bar hangs from the shoulders at arm's length (a fixed bar path left it up to 7 cm out of reach)
        for _ in range(3):
            for s_ in 'LR':           # ... and slides down the front of the legs, never through them
                for b_,r_ in (('thigh',0.09),('shin',0.095)):
                    a_=PB[b_+s_].head; t_=PB[b_+s_].tail
                    if min(a_.z,t_.z)<=z<=max(a_.z,t_.z): k_=(z-a_.z)/(t_.z-a_.z+1e-9); y=min(y,a_.y+(t_.y-a_.y)*k_-r_-0.05)
            z=sm.z-math.sqrt(max(0.0,Lh*Lh-(sm.y-y)**2))
        c=Vector((0,y,z)); g={}
        for sgn,s in ((1,'L'),(-1,'R')): g[s]=arm(s,sgn,c+Vector((sgn*0.23,0,0)),(sgn*0.6,1.0,0.0),(0,1,0),sq=0.05,bar=(1,0,0))
        return dict(g=g)
    return dict(F=0.0,pose=pose,update=upd_bar(bb),cam=((2.55,Y0-1.65,1.30),(0.0,Y0+0.05,0.75),35))

@ex
def db_lunge():
    activate(('rectus femoris','vastus','gluteus maximus'),('adductor magnus','long head of biceps femoris','semitendinosus','gastrocnemius','soleus'))
    dbs={s:dumbbell(0.05,0.06,0.07) for s in 'LR'}
    def pose(p):
        e=smooth(p); reset(); pz=0.72-0.27*e; move('pelvis',(0,Y0+0.03,pz)); rot('pelvis',R(-3),'X'); g={}
        leg('L',1,(0.12,Y0-0.40,0.068),(0.1,-1,0.2),(0.06,-0.93,-0.36))
        leg('R',-1,(-0.12,Y0+0.55,0.152),(0,-1,-0.6),(0,-0.55,-0.83)); aim('toeR',(0,-1,0.02))
        for sgn,s in ((1,'L'),(-1,'R')):
            sh=PB['upper'+s].head.copy(); g[s]=arm(s,sgn,(sgn*0.25,sh.y+0.0,sh.z-OPT.get('dl2_drop',0.590)),(sgn*0.3,1,0),(-sgn,0,0),sq=0.04)
        return dict(g=g)
    return dict(F=0.0,pose=pose,update=upd_db(dbs),cam=((2.85,Y0-1.40,1.30),(0.0,Y0+0.05,0.82),35))

@ex
def calf_raise():
    SZ=0.10; box('step',(0,Y0-0.30,SZ/2),(0.60,0.26,SZ),GREY,None,0.01)
    activate(('medial head of gastrocnemius','lateral head of gastrocnemius','soleus'),('fibularis longus','tibialis posterior','flexor hallucis longus'))
    dbs={s:dumbbell(0.05,0.06,0.07) for s in 'LR'}
    def pose(p):
        e=smooth(p); reset(); a=R(-14+44*e); lf=PB['footL'].bone.length
        ball=Vector((0,Y0-0.20,SZ+0.035)); ank=ball+Vector((0,math.cos(a)*lf,math.sin(a)*lf))
        move('pelvis',(0,ank.y+0.03,ank.z+0.745)); g={}
        for sgn,s in ((1,'L'),(-1,'R')):
            leg(s,sgn,(sgn*0.13,ank.y,ank.z),(sgn*0.2,-1,0.1),(sgn*0.08,-math.cos(a),-math.sin(a))); aim('toe'+s,(sgn*0.05,-1,0.02))
            sh=PB['upper'+s].head.copy(); g[s]=arm(s,sgn,(sgn*0.25,sh.y+0.01,sh.z-OPT.get('cr_drop',0.590)),(sgn*0.3,1,0),(-sgn,0,0),sq=0.04)
        return dict(g=g)
    return dict(F=0.0,pose=pose,update=upd_db(dbs),cam=((2.45,Y0-2.05,1.15),(0.0,Y0-0.02,0.78),33))

# ======================= batch 3
def bench_x(xc,yc,BT,L=1.20,W=0.30):
    """flat bench running along X"""
    box('pad',(xc,yc,BT-0.04),(L,W,0.08),PAD); box('frame',(xc,yc,BT-0.10),(L-0.1,0.07,0.05),STEEL)
    for x in (xc-L/2+0.12,xc+L/2-0.12):
        box('leg',(x,yc,(BT-0.12)/2),(0.056,0.06,BT-0.12),STEEL); box('foot',(x,yc,0.025),(0.06,0.50,0.05),STEEL)

@ex
def hip_thrust():
    OPT.setdefault('pronfix',1)      # forearm on the pronation side only (tools/twcheck.sh)
    BT=0.42; YE=Y0+0.40; bench_x(0,YE+0.16,BT); D_=0.43; OFF=0.135
    activate(('gluteus maximus',),('long head of biceps femoris','semitendinosus','semimembranosus','gluteus medius','rectus femoris','vastus'))
    bb=barbell(0.225,1.05,1)
    def place_body(ph):      # ph: torso angle above horizontal toward the head (positive = shoulders higher)
        t=Vector((0,math.cos(ph),math.sin(ph))); n=Vector((0,math.sin(ph),-math.cos(ph)))
        E=Vector((0,YE,BT+0.005)); H=E-t*D_-n*OFF
        reset(); rot('pelvis',R(-90)+ph,'X'); move('pelvis',(0,H.y,H.z)); return H
    H1=place_body(R(-2)); yk=H1.y-0.41*math.cos(R(-2))
    def pose(p):
        e=smooth(p); ph=R(28)*(1-e)+R(-2)*e; H=place_body(ph); aim('neck',Vector((0,1,0.15)).lerp(Vector((0,0.6,0.8)),e)); aim('head',Vector((0,1,0.3)).lerp(Vector((0,0.5,0.86)),e))
        for sgn,s in ((1,'L'),(-1,'R')): leg(s,sgn,(sgn*0.17,yk,0.068),(sgn*0.2,-0.4,1.0),(sgn*0.08,-0.93,-0.36))
        TP=tf('pelvis'); c=TP@Vector((0,-0.262,0.815)); ax=Vector((1,0,0)); g={}
        for sgn,s in ((1,'L'),(-1,'R')): g[s]=arm(s,sgn,c+ax*sgn*0.36,(sgn*1,0.3,-0.3),(0,0,-1),sq=0.05,bar=(1,0,0))
        return dict(c=c)
    return dict(F=0.0,pose=pose,update=lambda st_,p:place(bb,st_['c'],Vector((1,0,0))),cam=((2.55,Y0-1.45,1.25),(0.0,Y0+0.15,0.45),40))

@ex
def deadlift():
    OPT.setdefault('pronfix',1)      # forearm on the pronation side only (tools/twcheck.sh)
    activate(('gluteus maximus','long head of biceps femoris','semitendinosus','semimembranosus','rectus femoris','vastus'),('adductor magnus','longissimus','iliocostalis','multifidus','descending part of&trapezius','latissimus dorsi'),through=ERECT)
    bb=barbell(0.225,1.05,1)
    def pose(p):
        e=smooth(p); pz=0.52+0.295*e; py=Y0+0.20*(1-e); reset(); zb=0.225*(1-e)+0.73*e
        rot('pelvis',math.acos(max(-1.0,min(1.0,(zb+OPT.get('dl_sd',0.572)-pz)/0.507))),'X'); move('pelvis',(0,py,pz)); rot('neck',R(-28*(1-e)),'X')
        for sgn,s in ((1,'L'),(-1,'R')): leg(s,sgn,(sgn*0.14,Y0-0.03,0.068),(sgn*0.10,-1,0.05),(sgn*0.10,-0.93,-0.36))
        z=0.225*(1-e)+0.73*e; y=(Y0-0.115)*(1-e)+(Y0-0.165)*e-0.035*math.sin(math.pi*e)
        for s_ in 'LR':           # the bar slides up the front of the legs, never through them
            for b_,r_ in (('thigh',0.09),('shin',0.095)):
                a_=PB[b_+s_].head; t_=PB[b_+s_].tail
                if min(a_.z,t_.z)<=z<=max(a_.z,t_.z): k_=(z-a_.z)/(t_.z-a_.z+1e-9); y=min(y,a_.y+(t_.y-a_.y)*k_-r_-0.05)
        c=Vector((0,y,z)); g={}
        for sgn,s in ((1,'L'),(-1,'R')): g[s]=arm(s,sgn,c+Vector((sgn*0.29,0,0)),(sgn*0.5,1.0,0.0),(0,1,0),sq=0.05,bar=(1,0,0))
        return dict(g=g)
    return dict(F=0.0,pose=pose,update=upd_bar(bb),cam=((2.75,Y0-1.95,1.30),(0.0,Y0+0.05,0.68),36))

@ex
def pec_deck():
    F=ZH-0.445; seat_back(F); st=Stack(Y0+0.92,F,1.85)
    activate(('pectoralis major',),('clavicular part of&deltoid','short head of biceps brachii','serratus anterior'))
    hd={s:cyl('h'+s,(0,0,0),(0,0,0.16),RB,PAD) for s in 'LR'}; lv={s:beam('lv'+s,(0,0,0),(0,0,1),0.04,STEEL) for s in 'LR'}
    box('yoke',(0,Y0+0.24,ZH+0.85),(0.34,0.06,0.06),STEEL); box('ypost',(0,Y0+0.24,ZH+0.62),(0.06,0.06,0.46),STEEL)
    def pose(p):
        e=smooth(p); reset(); spine(-3); g={}
        for sgn,s in ((1,'L'),(-1,'R')):
            rot('clav'+s,R(sgn*(10-14*e)),'Z')
            sh=PB['upper'+s].head.copy(); th=R(88-74*e); Rr=0.56
            w=sh+Vector((sgn*math.sin(th)*Rr,-math.cos(th)*Rr,-0.03))
            g[s]=arm(s,sgn,w,(sgn*0.25,1.0,-0.35),(-sgn*math.cos(th),-math.sin(th),0),sq=0.05)
        sit(F); return dict(g=g)
    def update(st_,p):
        for sgn,s in ((1,'L'),(-1,'R')):
            gp=st_['g'][s]; ka=KA[s]; ka=ka if ka.z>0 else -ka; setcyl(hd[s],gp-ka*0.08,gp+ka*0.08)
            setbeam(lv[s],Vector((sgn*0.17,Y0+0.24,ZH+0.85)),gp+ka*0.08)
        st.set(0.30*smooth(p))
    return dict(F=F,pose=pose,update=update,cam=((-2.35,Y0-2.75,F+1.55),(0.0,Y0-0.05,F+0.95),56))

@ex
def db_shrug():
    activate(('descending part of trapezius',),('levator scapulae','transverse part of&trapezius'))
    dbs={s:dumbbell(0.055,0.06,0.08) for s in 'LR'}
    def pose(p):
        e=smooth(p); reset(); stand_legs(); g={}
        for sgn,s in ((1,'L'),(-1,'R')):
            rot('clav'+s,R(-sgn*24*e),'Y'); sh=PB['upper'+s].head.copy()
            g[s]=arm(s,sgn,sh+Vector((sgn*0.11,0.0,-OPT.get('ds_drop',0.583))),(sgn*0.3,1,0),(-sgn,0,0),sq=0.05)
        return dict(g=g)
    return dict(F=0.0,pose=pose,update=upd_db(dbs),cam=((2.05,Y0+2.55,1.75),(0.0,Y0,1.15),40))

@ex
def hammer_curl():
    activate(('brachioradialis','brachialis'),('long head of biceps brachii','short head of biceps brachii','extensor carpi radialis'))
    dbs={s:dumbbell(0.05,0.06,0.07) for s in 'LR'}
    def pose(p):
        e=smooth(p); reset(); stand_legs(); g={}
        for sgn,s in ((1,'L'),(-1,'R')):
            sh=PB['upper'+s].head.copy(); E_=sh+Vector((sgn*0.05,0.03,-PB['upper'+s].bone.length)); th=R(10+125*e)
            g[s]=arm(s,sgn,E_+Vector((sgn*0.06*(1-e),-math.sin(th)*0.30,-math.cos(th)*0.30)),(sgn*0.1,1,-0.6),(-sgn,0,0),sq=0.05)
        return dict(g=g)
    return dict(F=0.0,pose=pose,update=upd_db(dbs),cam=((2.25,Y0-2.65,1.45),(0.0,Y0,0.95),38))

@ex
def skull_crusher():
    OPT.setdefault('pronfix',1)      # forearm pronates (the rest pose is supinated), never twists the other way
    BT=0.44; PZ=BT+0.122; YH=Y0; flat_bench(YH+0.30,BT)
    activate(('long head of triceps brachii','lateral head of triceps brachii','medial head of triceps brachii'),('anconeus',))
    bb=barbell(0.12,0.62,1)
    for o in list(bb.children):      # EZ bar: the straight middle is replaced by angled grip sections
        if o.name.startswith('bar'): bpy.data.objects.remove(o,do_unlink=True)
    ez={k:cyl('ez'+k,(0,0,0),(0,0,0.1),RB,KNURL) for k in ('gL','gR','mid','oL','oR')}
    EZD=math.radians(OPT.get('ezd',-28))
    def pose(p):
        e=smooth(p); supine(PZ,YH); rot('neck',R(4),'X'); feet_floor(YH); g={}
        th=R(OPT.get('sk_thmin',0)+(100-OPT.get('sk_thmin',0))*(1-e))      # sk_thmin: stop short of a locked elbow (at 5 deg the grip went out of reach and the elbow snapped onto the line)
        for sgn,s in ((1,'L'),(-1,'R')):
            sh=PB['upper'+s].head.copy(); u=Vector((sgn*0.0,0.20,1)).normalized(); E_=sh+u*PB['upper'+s].bone.length+Vector((-sgn*0.03,0,0))
            ph=R(11)+th; f=Vector((0,math.sin(ph),math.cos(ph)))
            lf_=(PB['fore3'+s].bone.tail_local-PB['fore1'+s].bone.head_local).length
            mid_=(sh+E_+f*lf_)/2; bx=Matrix.Rotation(sgn*EZD,3,f)@Vector((1,0,0))      # angled EZ grip: less pronation than a straight bar
            g[s]=arm(s,sgn,E_+f*(lf_+0.075)+Vector((-sgn*0.03,0,0)),(Vector((0,-u.z,u.y)) if OPT.get('sk_fixpole') else E_-mid_),-f.cross(bx),sq=0.0,bar=bx,curl=CURL_RING)      # sk_fixpole: a fixed pole square to the upper arm (E_-mid_ shrinks to nothing as the arm straightens and the elbow popped 2 cm)
        return dict(g=g)
    def update(st_,p):
        g=st_['g']; c=(g['L']+g['R'])/2; ax=(g['L']-g['R']).normalized(); place(bb,c,ax); ends={}
        for sgn,s in ((1,'L'),(-1,'R')):
            k=KA[s] if KA[s].dot(ax*sgn)>0 else -KA[s]; a=g[s]-k*0.095; b=g[s]+k*0.075
            setcyl(ez['g'+s],a,b); setcyl(ez['o'+s],b,c+ax*sgn*0.62*0.86); ends[s]=a
        setcyl(ez['mid'],ends['L'],ends['R'])
    return dict(F=0.0,pose=pose,update=update,cam=((2.45,YH-1.05,1.60),(0.0,YH+0.40,0.75),44))

@ex
def floor_crunch():
    YH=Y0; PZ=0.142; floor_mat(YH+0.25)
    activate(('rectus abdominis',),('external oblique',))
    def pose(p):
        e=smooth(p); supine(PZ,YH)
        for b,k in (('spine2',9),('spine3',11),('chest',9)): rot(b,R(k*e),'X')
        rot('neck',R(6+12*e),'X')
        for sgn,s in ((1,'L'),(-1,'R')):
            hip=PB['thigh'+s].head.copy(); leg(s,sgn,(sgn*0.14,hip.y-0.42,0.07),(sgn*0.2,-0.4,1.0),(sgn*0.05,-0.93,-0.36))
        Tc=tf('chest'); Rc=Tc.to_3x3()
        for sgn,s in ((1,'L'),(-1,'R')):
            lo_=s=='R'
            arm(s,sgn,Tc@Vector((-sgn*0.09,(-0.31 if lo_ else -0.345),1.24 if lo_ else 1.30)),Rc@Vector((sgn*0.40,-0.8,-1.0)),Rc@Vector((0,1,0)),grab=False)
            ka_=(PB['index0'+s].head-PB['little0'+s].head).normalized(); rot('hand'+s,-sgn*R(40),ka_)
        return {}
    return dict(F=0.0,pose=pose,update=lambda st_,p:None,cam=((2.45,YH-1.35,1.25),(0.0,YH+0.18,0.30),42))

@ex
def hanging_knee_raise():
    BZ=2.48
    activate(('rectus abdominis','iliacus','psoas'),('rectus femoris','external oblique','tensor fasciae'))
    for sx in (1,-1): box('upr',(sx*0.62,Y0+0.0,BZ/2+0.05),(0.07,0.07,BZ+0.10),STEEL); box('ubase',(sx*0.62,Y0,0.03),(0.12,0.90,0.06),STEEL)
    cyl('pbar',(-0.66,Y0-0.02,BZ),(0.66,Y0-0.02,BZ),RB,KNURL)
    def pose(p):
        e=smooth(p); a=R(105*e); b=R(10+80*e); pz=BZ-0.62-0.507-0.02; py=Y0
        for it in range(4):       # hang from the bar: move the body until both fists close on it
            reset(); move('pelvis',(0,py,pz)); rot('pelvis',R(-10*e),'X'); g={}
            for sgn,s in ((1,'L'),(-1,'R')):
                aim('thigh'+s,(sgn*0.03,-math.sin(a),-math.cos(a))); aim('shin'+s,(0,-math.sin(a-b),-math.cos(a-b))); aim('foot'+s,(0,-math.sin(a-b+R(70)),-math.cos(a-b+R(70))))
                g[s]=arm(s,sgn,(sgn*0.29,Y0-0.02,BZ),(sgn*1,0.2,-0.3),(0,-1,0),bar=(1,0,0))
            d=Vector((0,Y0-0.02,BZ))-(g['L']+g['R'])/2-Vector((0,0,0)); d.x=0
            if d.length<0.002: break
            pz+=d.z; py+=d.y
        return dict(g=g)
    return dict(F=0.0,pose=pose,update=lambda st_,p:None,cam=((2.85,Y0-2.45,1.70),(0.0,Y0,1.42),35))

@ex
def goblet_squat():
    activate(('rectus femoris','vastus','gluteus maximus'),('adductor magnus','longissimus','iliocostalis','soleus'))
    db=dumbbell(0.065,0.07,0.08)
    def pose(p):
        e=smooth(p); reset(); pz=0.82-0.34*e; py=Y0+0.02+0.16*e
        rot('pelvis',R(3+26*e),'X'); move('pelvis',(0,py,pz)); rot('chest',R(-6*e),'X'); rot('neck',R(-10*e),'X')
        for sgn,s in ((1,'L'),(-1,'R')): leg(s,sgn,(sgn*0.21,Y0-0.04,0.068),(sgn*0.5,-1,0.1),(sgn*0.32,-0.88,-0.36))
        Tc=tf('chest'); Rc=Tc.to_3x3(); c=Tc@Vector((0,-OPT.get('gb_cy',0.29),1.215)); up=(Rc@Vector((0,0,1))).normalized(); g={}
        fw=(Rc@Vector((0,-1,0))).normalized(); xs=(Rc@Vector((1,0,0))).normalized()
        HC=c+up*(0.07+0.04); HR=0.065; HH=0.08      # top head of the vertical dumbbell
        def dcyl(q):
            v=q-HC; a=v.dot(up); r=(v-up*a).length; aa=abs(a)-HH/2; rr=r-HR
            return max(aa,rr) if (aa<=0 and rr<=0) else math.hypot(max(aa,0.0),max(rr,0.0))
        for sgn,s in ((1,'L'),(-1,'R')):      # goblet hold: palms up flat under the top head, fingers wrap its rim
            hd_=(fw*OPT.get('gbf2',0.55)+xs*sgn*0.85).normalized()
            P=HC-up*(HH/2+OPT.get('gbpt',0.024))+xs*sgn*OPT.get('gbx2',0.066)-hd_*OPT.get('gbin',0.035)
            W=P-hd_*0.045
            for _ in range(4):
                arm(s,sgn,W,Rc@Vector((sgn*0.4,-0.2,-1)),up,grab=False)
                aim('hand'+s,hd_); upd()
                ka_,u_,w_=hand_frame(s); bd=(PB['hand'+s].tail-PB['hand'+s].head).normalized()      # roll about the hand bone itself so the palm faces straight up
                w2=(w_-w_.dot(bd)*bd).normalized(); wp=(up-up.dot(bd)*bd).normalized()
                rot('hand'+s,math.atan2(bd.dot(w2.cross(wp)),w2.dot(wp)),bd); upd()
                g_=palm_dist(s,dcyl,pt=OPT.get('gbpt',0.024))
                if OPT.get('gbdbg'): ka_,u_,w_=hand_frame(s); hb_=PB['hand'+s]; print('GB',s,'gap %.3f'%g_,'axial %.3f'%((hb_.head.lerp(hb_.tail,0.6)-HC).dot(up)),'w.up %.2f'%w_.dot(up),'u.up %.2f'%u_.dot(up))
                if abs(g_)<0.0015: break
                W=W+up*g_      # palm onto the bottom face (inside -> down, gap -> up)
            close_fingers(s,OPT.get('gbclose',0.75)); cup_shape(s,dcyl,ft=OPT.get('gbft',0.012))
            KA[s]=(PB['index0'+s].head-PB['little0'+s].head).normalized()
        return dict(c=c,up=up)
    return dict(F=0.0,pose=pose,update=lambda st_,p:place(db,st_['c'],st_['up']),cam=((1.25,Y0-2.78,1.30),(0.0,Y0+0.0,0.84),38))      # front three-quarter: both hands under the top head are visible (from the side only one hand showed and the grip was unclear); dumbbell against the chest (0.36 left it floating ~10 cm in front; 0.26 put the lower head into the abs)

@ex
def chest_supported_row():
    F=ZH-0.445; PZ=ZH
    activate(('latissimus dorsi','teres major','rhomboid','transverse part of&trapezius','ascending part of&trapezius','scapular spinal part of deltoid'),('biceps brachii','brachialis','brachioradialis','infraspinatus','teres minor'))
    box('seat',(0,Y0+0.03,F+0.31),(0.36,0.40,0.07),PAD); box('seatpost',(0,Y0+0.03,F+0.16),(0.07,0.07,0.26),STEEL)
    box('cpad',(0,Y0-0.33,ZH+0.40),(0.32,0.08,0.42),PAD,(R(-12),0,0)); box('cpost',(0,Y0-0.42,(F+ZH+0.20)/2),(0.06,0.06,ZH+0.20-F),STEEL)
    box('base',(0,Y0-0.30,F+0.03),(0.08,1.10,0.06),STEEL)
    hd={s:cyl('h'+s,(0,0,0),(0,0,0.15),RB,PAD) for s in 'LR'}; lv={s:beam('lv'+s,(0,0,0),(0,0,1),0.045,STEEL) for s in 'LR'}
    def pose(p):
        e=smooth(p); reset(); spine(8); g={}
        for sgn,s in ((1,'L'),(-1,'R')):
            rot('clav'+s,R(sgn*(-10+18*e)),'Z')
            sh=PB['upper'+s].head.copy(); lo=Vector((sgn*0.23,sh.y-0.56,sh.z-0.10)); hi=Vector((sgn*0.25,sh.y-0.13,sh.z-0.17))
            g[s]=arm(s,sgn,lo.lerp(hi,e),(sgn*0.5,1,-0.2),(-sgn,0,0),sq=0.05)
        sit(F); return dict(g=g)
    def update(st_,p):
        for sgn,s in ((1,'L'),(-1,'R')):
            gp=st_['g'][s]; ka=KA[s]; ka=ka if ka.z>0 else -ka; setcyl(hd[s],gp-ka*0.075,gp+ka*0.075)
            setbeam(lv[s],Vector((sgn*0.30,Y0-0.55,F+0.10)),gp-ka*0.075+Vector((sgn*0.03,0,0)))
    return dict(F=F,pose=pose,update=update,cam=((2.35,Y0+2.35,F+1.65),(0.0,Y0-0.15,F+0.95),48))

# ======================= batch 4 (2026-12-11)
def _bisect(f,lo,hi,target,n=22):
    """f monotonic on [lo,hi]; returns x with f(x)~target (f is evaluated in pose order, so the last call leaves that pose)"""
    flo=f(lo); inc=f(hi)>flo
    for _ in range(n):
        m=(lo+hi)/2; v=f(m)
        if (v<target)==inc: lo=m
        else: hi=m
    f((lo+hi)/2)
def _shmid(): return (PB['upperL'].head+PB['upperR'].head)/2
def _hang_z(sh,x,y,L=None):
    """height of a hanging hand's grip point at (x, y) for a straight arm from shoulder sh (reach 0.594 = elbow 172 deg; 0.555 left it bent to 140)"""
    L=OPT.get('hangL',0.594) if L is None else L; return sh.z-math.sqrt(max(0.01,L*L-(x-sh.x)**2-(y-sh.y)**2))

@ex
def push_up():
    OPT.setdefault('pronfix',1); floor_mat(Y0+0.10)
    activate(('pectoralis major','triceps brachii'),('clavicular part of&deltoid','anconeus','serratus anterior','rectus abdominis'))
    TY=Y0+0.62; HY=[None]
    def body(beta):
        reset(); rot('pelvis',beta,'X'); move('pelvis',(0,Y0,ZH)); rot('neck',R(-14),'X'); rot('head',R(-6),'X')
        for sgn,s in ((1,'L'),(-1,'R')): aim('thigh'+s,PB['thigh'+s].tail-PB['thigh'+s].head); aim('foot'+s,(0,-0.30,-0.95)); aim('toe'+s,(0,-1,0.15))
        upd(); toe=(PB['toeL'].tail+PB['toeR'].tail)/2; P=PB['pelvis'].head.copy(); move('pelvis',P+Vector((0,TY-toe.y,OPT.get('toe_z',0.046)-toe.z)))      # toe-tip bone 4.6 cm up: at 1.2 cm the toes sank 3.4 cm into the floor (FLOOR check)
        return _shmid().z
    def pose(p):
        e=smooth(p)
        if HY[0] is None: _bisect(body,R(45),R(89),OPT.get('puhi',0.555)); HY[0]=_shmid().y-0.01
        _bisect(body,R(45),R(89),OPT.get('pulo',0.215)+(OPT.get('puhi',0.555)-OPT.get('pulo',0.215))*e)
        for sgn,s in ((1,'L'),(-1,'R')):
            arm(s,sgn,Vector((sgn*0.25,HY[0],OPT.get('pu_wz',0.062))),(sgn*0.55,1.0,0.35),OPT.get('pu_pdir',(0,1,0)),curl=FLAT,grab=False); flat_hand(s,(0,-1,-0.04))      # palm faces the feet before the wrist extends: pdir must not lie along the vertical forearm, or the twist flips sign between frames
        return {}
    return dict(F=0.0,pose=pose,update=lambda st_,p:None,cam=((2.55,Y0-1.85,1.05),(0.0,Y0+0.10,0.30),48))

@ex
def pull_up():
    BZ=2.30
    activate(*LAT_ACT)
    for sx in (1,-1): box('upr',(sx*0.62,Y0+0.0,BZ/2+0.05),(0.07,0.07,BZ+0.10),STEEL); box('ubase',(sx*0.62,Y0,0.03),(0.12,0.90,0.06),STEEL)
    cyl('pbar',(-0.66,Y0-0.02,BZ),(0.66,Y0-0.02,BZ),RB,KNURL)
    def legs():
        for sgn,s in ((1,'L'),(-1,'R')): aim('thigh'+s,(sgn*0.03,-0.18,-1)); aim('shin'+s,(0,0.35,-1)); aim('foot'+s,(0,-0.45,-0.9))
    def pose(p):
        e=smooth(p); py=Y0+0.01+0.07*e
        def at(pz):
            reset(); move('pelvis',(0,py,pz)); rot('spine3',R(-5*e),'X'); rot('neck',R(-8*e),'X'); legs(); return _shmid().z
        z_hang=BZ-0.585; z_top=BZ-OPT.get('pu_top',0.12)
        _bisect(at,0.6,2.0,z_hang+(z_top-z_hang)*e); g={}
        for sgn,s in ((1,'L'),(-1,'R')):
            rot('clav'+s,R(-sgn*(16-12*e)),'Y')
            g[s]=arm(s,sgn,(sgn*0.31,Y0-0.02,BZ),(sgn*1.0,0.3,-0.5),(0,-1,0),bar=(1,0,0))
        return dict(g=g)
    return dict(F=0.0,pose=pose,update=lambda st_,p:None,cam=((2.75,Y0-2.55,1.55),(0.0,Y0,1.45),36))

@ex
def dips():
    HB=1.12; YB=Y0
    activate(('triceps brachii',),('sternocostal head of pectoralis major','clavicular part of&deltoid','anconeus'))
    for sx in (1,-1):
        cyl('dbar',(sx*0.25,YB-0.38,HB),(sx*0.25,YB+0.36,HB),RB,KNURL)
        for y in (YB-0.36,YB+0.34): box('dpost',(sx*0.25,y,HB/2),(0.06,0.06,HB),STEEL)
        box('dbase',(sx*0.25,YB,0.025),(0.12,0.86,0.05),STEEL)
    def pose(p):
        e=smooth(p); lean=R(22-16*e); tz=HB+0.27+(0.56-0.27)*e; ty=YB-0.06*(1-e)
        def at(pz):
            reset(); rot('pelvis',lean,'X'); move('pelvis',(0,ty+0.0,pz)); rot('neck',R(-lean*0.0),'X')
            for sgn,s in ((1,'L'),(-1,'R')): aim('thigh'+s,(sgn*0.04,-0.30,-1)); aim('shin'+s,(0,1,-0.55)); aim('foot'+s,(0,0.35,-1))
            return _shmid().z
        _bisect(at,0.3,2.0,tz)
        d=ty-_shmid().y; P=PB['pelvis'].head.copy(); move('pelvis',P+Vector((0,d,0)))
        for sgn,s in ((1,'L'),(-1,'R')): aim('thigh'+s,(sgn*0.04,-0.30,-1)); aim('shin'+s,(0,1,-0.55)); aim('foot'+s,(0,0.35,-1))
        g={}
        for sgn,s in ((1,'L'),(-1,'R')): g[s]=arm(s,sgn,(sgn*0.25,YB,HB),(sgn*0.15,1.0,-0.15),(-sgn,0,0),bar=(0,1,0))
        return dict(g=g)
    return dict(F=0.0,pose=pose,update=lambda st_,p:None,cam=((2.55,Y0-2.35,1.45),(0.0,Y0,1.05),40))

@ex
def overhead_press():
    activate(('clavicular part of&deltoid','acromial part of&deltoid'),('triceps brachii','descending part of&trapezius','serratus anterior','supraspinatus'))
    bb=barbell(0.20,1.0,1)
    def pose(p):
        e=smooth(p); reset(); stand_legs(); sm=_shmid()
        P0=Vector((0,sm.y-0.17,sm.z+0.10)); P1=Vector((0,sm.y-0.19,sm.z+0.38)); P2=Vector((0,sm.y-0.015,sm.z+0.575))
        c=P0*(1-e)**2+P1*2*e*(1-e)+P2*e*e
        rot('neck',R(10*math.sin(math.pi*min(1,e*1.4))),'X'); g={}
        for sgn,s in ((1,'L'),(-1,'R')):
            g[s]=arm(s,sgn,c+Vector((sgn*0.27,0,0)),Vector((sgn*0.45,-1.0,-0.7)).lerp(Vector((sgn*1.0,0.1,-0.3)),e),(0,-1,0.3),bar=(1,0,0))
        return dict(g=g)
    return dict(F=0.0,pose=pose,update=upd_bar(bb),cam=((2.35,Y0-2.85,1.45),(0.0,Y0,1.15),40))

@ex
def db_shoulder_press():
    ST=0.45; PZ=ST+0.13; YH=Y0; PH=Vector((0,YH,PZ)); incline_bench(PH,ST,80)
    activate(('clavicular part of&deltoid','acromial part of&deltoid'),('triceps brachii','descending part of&trapezius','serratus anterior'))
    dbs={s:dumbbell(0.05,0.065,0.07) for s in 'LR'}
    def pose(p):
        e=smooth(p); reset(); rot('pelvis',R(-10),'X'); move('pelvis',(0,YH,PZ)); rot('neck',R(-4),'X')
        for sgn,s in ((1,'L'),(-1,'R')): leg(s,sgn,(sgn*0.24,YH-0.46,0.068),(sgn*0.3,-1,0.4),(sgn*0.08,-0.93,-0.36))
        g={}
        for sgn,s in ((1,'L'),(-1,'R')):
            sh=PB['upper'+s].head.copy(); lo=Vector((sgn*0.30,sh.y-0.09,sh.z+0.07)); hi=Vector((sgn*0.20,sh.y-0.04,sh.z+0.57))
            g[s]=arm(s,sgn,lo.lerp(hi,e),(sgn*1.0,0.15,-0.6),(0,-1,0.1))
        return dict(g=g)
    return dict(F=0.0,pose=pose,update=upd_db(dbs),cam=((2.35,YH-2.55,1.55),(0.0,YH+0.10,1.05),40))

@ex
def db_fly():
    BT=0.44; PZ=BT+0.122; YH=Y0; flat_bench(YH+0.30,BT)
    activate(('pectoralis major',),('clavicular part of&deltoid','biceps brachii','coracobrachialis'))
    dbs={s:dumbbell(0.05,0.065,0.07) for s in 'LR'}
    def pose(p):
        e=smooth(p); supine(PZ,YH); rot('neck',R(4),'X'); feet_floor(YH); g={}
        ph=R(OPT.get('fly_lo',76)*(1-e)+6*e)
        for sgn,s in ((1,'L'),(-1,'R')):
            sh=PB['upper'+s].head.copy(); L=0.56
            w=sh+Vector((sgn*math.sin(ph)*L,0.03,math.cos(ph)*L))
            g[s]=arm(s,sgn,w,(sgn*0.35,0.35,-1.0),Vector((-sgn*math.cos(ph),0,math.sin(ph))))
        return dict(g=g)
    return dict(F=0.0,pose=pose,update=upd_db(dbs),cam=((2.45,YH-1.35,1.70),(0.0,YH+0.18,0.62),46))

@ex
def reverse_fly():
    activate(('scapular spinal part of deltoid',),('rhomboid','transverse part of&trapezius','infraspinatus','teres minor','acromial part of deltoid'))
    dbs={s:dumbbell(0.045,0.06,0.06) for s in 'LR'}
    YH=Y0+0.14; PZ=0.76
    def pose(p):
        e=smooth(p); reset(); rot('pelvis',R(56),'X'); move('pelvis',(0,YH,PZ)); rot('spine3',R(-4),'X'); rot('neck',R(-24),'X')
        for sgn,s in ((1,'L'),(-1,'R')): leg(s,sgn,(sgn*0.15,Y0-0.03,0.068),(sgn*0.15,-1,0.1),(sgn*0.12,-0.93,-0.36))
        g={}; a=R(6+72*e)
        for sgn,s in ((1,'L'),(-1,'R')):
            sh=PB['upper'+s].head.copy(); L=OPT.get('rf2_L',0.54)
            w=sh+Vector((sgn*(0.04+math.sin(a)*L),-0.02,-math.cos(a)*L))
            g[s]=arm(s,sgn,w,(sgn*0.3,0.25,1.0),Vector((-sgn*math.cos(a),0,-math.sin(a))))
        return dict(g=g)
    return dict(F=0.0,pose=pose,update=upd_db(dbs),cam=((2.35,Y0+1.95,1.85),(0.0,Y0-0.05,0.85),42))

@ex
def barbell_curl():
    activate(('biceps brachii','brachialis'),('brachioradialis','flexor carpi','pronator teres','clavicular part of&deltoid'))
    bb=barbell(0.15,0.72,1)
    def pose(p):
        e=smooth(p); reset(); spine(4); stand_legs(); g={}
        for sgn,s in ((1,'L'),(-1,'R')):
            sh=PB['upper'+s].head.copy(); E_=sh+Vector((sgn*0.03,-0.025,-PB['upper'+s].bone.length)); th=R(22+116*e)
            g[s]=arm(s,sgn,E_+Vector((sgn*0.02,-math.sin(th)*0.30,-math.cos(th)*0.30)),(sgn*0.1,1,-0.6),(0,-math.cos(th),math.sin(th)),bar=(1,0,0))
        return dict(g=g)
    return dict(F=0.0,pose=pose,update=upd_bar(bb),cam=((-2.45,Y0-2.55,1.45),(0.0,Y0-0.10,0.98),42))

@ex
def inverted_row():
    BZ=OPT.get('ir_bz',0.98)
    activate(('latissimus dorsi','rhomboid','transverse part of&trapezius','scapular spinal part of deltoid'),('biceps brachii','brachialis','teres major','infraspinatus','rectus abdominis','gluteus maximus'))
    HEEL=Vector((0,Y0-0.55,OPT.get('ir_hz',0.075))); BY=[None]
    for sx in (1,-1): box('upr',(sx*0.64,0,BZ/2+0.15),(0.07,0.07,BZ+0.30),STEEL); box('ubase',(sx*0.64,0,0.03),(0.12,0.70,0.06),STEEL)
    rbar=cyl('rbar',(-0.70,0,BZ),(0.70,0,BZ),RB,KNURL); posts=[o for o in bpy.data.objects if o.name.startswith(('upr','ubase'))][-4:]
    def body(beta):
        reset(); rot('pelvis',beta,'X'); move('pelvis',(0,Y0,0.5)); rot('neck',R(10),'X')
        for sgn,s in ((1,'L'),(-1,'R')): aim('foot'+s,(0,-0.45,0.89))
        upd(); an=(PB['footL'].head+PB['footR'].head)/2; P=PB['pelvis'].head.copy(); move('pelvis',P+(HEEL-an))
    def pose(p):
        e=smooth(p)
        if BY[0] is None:
            def f(b): body(b); return BZ-_shmid().z
            _bisect(f,R(-89),R(-35),OPT.get('ir_by',0.14)); BY[0]=_shmid().y-0.11
        def g_(b): body(b); return (Vector((0,BY[0],BZ))-_shmid()).length
        _bisect(g_,R(-89),R(-35),0.545+(OPT.get('ir_d1',0.17)-0.545)*e)
        g={}
        for sgn,s in ((1,'L'),(-1,'R')): g[s]=arm(s,sgn,(sgn*OPT.get('ir_x',0.30),BY[0],BZ),(sgn*OPT.get('ir_px',0.6),0.1,-1.0),(0,-1,0),bar=(1,0,0))
        return dict(g=g,by=BY[0])
    def update(st_,p):
        y=st_['by']; setcyl(rbar,Vector((-0.70,y,BZ)),Vector((0.70,y,BZ)))
        for o in posts: o.location.y=y
    return dict(F=0.0,pose=pose,update=update,cam=((2.75,Y0-1.15,1.45),(0.0,Y0+0.30,0.55),42))

@ex
def lying_leg_raise():
    OPT.setdefault('pronfix',1)      # forearm on the pronation side only (tools/twcheck.sh)
    YH=Y0; PZ=0.142; floor_mat(YH+0.10)
    activate(('rectus abdominis','iliacus','psoas'),('rectus femoris','external oblique','tensor fasciae','sartorius'))
    def pose(p):
        e=smooth(p); supine(PZ,YH); rot('neck',R(6),'X'); a=R(4+84*e)
        for sgn,s in ((1,'L'),(-1,'R')):
            d=Vector((sgn*0.02,-math.cos(a),math.sin(a))); aim('thigh'+s,d)
            d2=Vector((0,-math.cos(a-R(4)),math.sin(a-R(4)))); aim('shin'+s,d2)
            ant=Vector((0,math.sin(a),math.cos(a))); aim('foot'+s,ant+d2*0.9)
        for sgn,s in ((1,'L'),(-1,'R')):
            hip=PB['thigh'+s].head.copy(); arm(s,sgn,Vector((sgn*0.25,hip.y+0.06,OPT.get('fh_z',0.055))),(sgn*0.3,0.2,1.0),(0,0,-1),curl=FLAT,grab=False); flat_hand(s,(0,-1,0.0))
        return {}
    return dict(F=0.0,pose=pose,update=lambda st_,p:None,cam=((2.55,YH-1.65,1.15),(0.0,YH-0.12,0.38),40))

# ======================= batch 5 (2026-12-11)
def _hang(BZ,gx,pdir,top,via=None,pole=(1.0,0.3,-0.5)):
    """body hanging from a bar at BZ: shoulders rise from dead hang to BZ-top"""
    def legs():
        for sgn,s in ((1,'L'),(-1,'R')): aim('thigh'+s,(sgn*0.03,-0.18,-1)); aim('shin'+s,(0,0.35,-1)); aim('foot'+s,(0,-0.45,-0.9))
    def pose(p):
        e=smooth(p); py=Y0+0.01+0.07*e
        def at(pz):
            reset(); move('pelvis',(0,py,pz)); rot('spine3',R(-5*e),'X'); rot('neck',R(-8*e),'X'); legs(); return _shmid().z
        z_hang=BZ-0.585; z_top=BZ-top
        _bisect(at,0.6,2.0,z_hang+(z_top-z_hang)*e); g={}
        for sgn,s in ((1,'L'),(-1,'R')):
            rot('clav'+s,R(-sgn*(16-12*e)),'Y')
            g[s]=arm(s,sgn,(sgn*gx,Y0-0.02,BZ),(sgn*pole[0],pole[1],pole[2]),pdir,bar=(1,0,0),via=via)
        return dict(g=g)
    return pose
def _pullbar(BZ):
    for sx in (1,-1): box('upr',(sx*0.62,Y0+0.0,BZ/2+0.05),(0.07,0.07,BZ+0.10),STEEL); box('ubase',(sx*0.62,Y0,0.03),(0.12,0.90,0.06),STEEL)
    cyl('pbar',(-0.66,Y0-0.02,BZ),(0.66,Y0-0.02,BZ),RB,KNURL)

@ex
def chin_up():
    BZ=2.30; _pullbar(BZ)
    activate(('latissimus dorsi','biceps brachii','brachialis','teres major'),('rhomboid','ascending part of&trapezius','brachioradialis','scapular spinal part of deltoid','infraspinatus'))
    return dict(F=0.0,pose=_hang(BZ,0.20,(0,1,0),OPT.get('cu_top',0.12),via=((0,-1,0.2) if OPT.get('cuvia',1) else None),pole=tuple(OPT.get('cupole',(0.35,-1.0,-0.4)))),update=lambda st_,p:None,cam=((2.75,Y0-2.55,1.55),(0.0,Y0,1.45),36))

@ex
def close_grip_bench():
    OPT.setdefault('pronfix',1)      # overhand: forearm near full pronation, never the supination side (twcheck)
    BT=0.44; PZ=BT+0.122; YH=Y0; flat_bench(YH+0.30,BT)
    activate(('triceps brachii',),('pectoralis major','clavicular part of&deltoid','anconeus'))
    bb=barbell()
    for sx in (1,-1):
        box('upr',(sx*0.56,YH+0.72,0.62),(0.06,0.06,1.24),STEEL); box('hook',(sx*0.56,YH+0.665,1.02),(0.07,0.06,0.05),STEEL); box('hk2',(sx*0.56,YH+0.64,1.05),(0.07,0.02,0.06),STEEL)
        box('ubase',(sx*0.56,YH+0.72,0.025),(0.12,0.55,0.05),STEEL)
    def pose(p):
        supine(PZ,YH); rot('neck',R(4),'X'); feet_floor(YH)
        shL,shR=shoulders(); sy=(shL.y+shR.y)/2; sz=(shL.z+shR.z)/2; e=smooth(p)
        c=Vector((0,(sy-0.19)*(1-e)+(sy-0.01)*e,(PZ+0.165)*(1-e)+(sz+0.545)*e)); g={}
        for sgn,s in ((1,'L'),(-1,'R')):
            g[s]=arm(s,sgn,c+Vector((sgn*0.205,0,0)),(sgn*0.45,-0.8,-0.6),(0,-1,0.15),bar=(1,0,0))
        return dict(g=g)
    return dict(F=0.0,pose=pose,update=upd_bar(bb),cam=((2.45,YH-1.35,1.70),(0.0,YH+0.18,0.62),46))

@ex
def front_raise():
    OPT.setdefault('pronfix',1)      # overhand: forearm near full pronation, never the supination side (twcheck)
    activate(('clavicular part of deltoid',),('acromial part of deltoid','clavicular head of pectoralis major','serratus anterior','descending part of&trapezius'))
    dbs={s:dumbbell(0.045,0.06,0.06) for s in 'LR'}
    def pose(p):
        e=smooth(p); reset(); stand_legs(); g={}; a=R(20+70*e)
        for sgn,s in ((1,'L'),(-1,'R')):
            sh=PB['upper'+s].head.copy(); L=0.57
            w=sh+Vector((sgn*0.05,-math.sin(a)*L,-math.cos(a)*L))
            g[s]=arm(s,sgn,w,(sgn*0.7,0.3,-0.4),Vector((0,math.cos(a),-math.sin(a))))
        return dict(g=g)
    return dict(F=0.0,pose=pose,update=upd_db(dbs),cam=((2.75,Y0-2.35,1.45),(0.0,Y0-0.12,1.00),38))

@ex
def step_up():
    H=0.38; BX=0.10; box('box',(BX,Y0-0.36,H/2),(0.36,0.42,H),GREY,None,0.012)
    activate(('rectus femoris','vastus','gluteus maximus'),('iliacus','psoas','long head of biceps femoris','semitendinosus','gastrocnemius'))
    def pose(p):
        e=smooth(p); reset()
        pz=0.89+(H+0.835-0.89)*e; py=(Y0-0.04)+(-0.33)*e; lean=R(14*(1-e)+3*e)
        rot('pelvis',lean,'X'); move('pelvis',(0,py,pz)); rot('neck',R(-lean*0.6),'X')
        leg('L',1,(0.13,Y0-0.38,H+0.068),(0.15,-1,0.2),(0.06,-0.93,-0.36))
        hip=PB['thighR'].head.copy(); A0=Vector((-0.13,Y0+0.02,0.068)); A1=hip+Vector((-0.02,-0.44,-0.42))
        k=max(0.0,min(1.0,(e-0.15)/0.85)); A=A0.lerp(A1,k); A.z=max(A.z,0.068)+0.10*math.sin(math.pi*k)
        leg('R',-1,A,(0,-1,0.35),Vector((-0.06,-0.93,-0.36)).lerp(Vector((0,-0.55,-0.83)),k))
        for sgn,s in ((1,'L'),(-1,'R')):
            sh=PB['upper'+s].head.copy(); sw=(0.12 if s=='L' else -0.12)*(2*e-1)
            arm(s,sgn,sh+Vector((sgn*0.07,sw,-0.57)),(sgn*0.2,1,0),(-sgn,0,0),curl=(0.25,0.35,0.25),grab=False)
        return {}
    return dict(F=0.0,pose=pose,update=lambda st_,p:None,cam=((OPT.get('sucx',3.05),Y0-OPT.get('sucy',0.95),1.30),(0.0,Y0-0.20,0.98),OPT.get('sulens',31)))      # side-on: the trailing foot on the floor is visible (front-on the box hid it), head stays in frame at the top

@ex
def seated_calf_raise():
    OPT.setdefault('pronfix',1)      # forearm on the pronation side only (tools/twcheck.sh)
    ST=0.46; SY=Y0+0.10
    box('seat',(0,SY,ST-0.04),(0.38,0.36,0.08),PAD); box('spost',(0,SY,(ST-0.08)/2),(0.07,0.07,ST-0.08),STEEL)
    box('base',(0,Y0-0.20,0.03),(0.60,0.90,0.06),STEEL); box('block',(0,Y0-0.47,0.10),(0.44,0.16,0.08),GREY,None,0.01)
    CPY=Y0-OPT.get('cpy',0.02); box('cpost',(0.37,CPY,0.40),(0.06,0.06,0.74),STEEL)      # lever post beside the seat, behind the shins: it must not hide the calves
    pad=box('kpad',(0,0,0),(0.44,0.12,0.09),PAD); arm_=beam('karm',(0,0,0),(0,0,1),0.05,STEEL)
    activate(('soleus',),('medial head of gastrocnemius','lateral head of gastrocnemius','fibularis longus'))
    def pose(p):
        e=smooth(p); reset(); move('pelvis',(0,SY,ST+0.10)); a=R(-18+46*e); lf=PB['footL'].bone.length
        for sgn,s in ((1,'L'),(-1,'R')):
            ball=Vector((sgn*0.12,Y0-0.47,0.14+0.07)); ank=ball+Vector((0,math.cos(a)*lf,math.sin(a)*lf))
            leg(s,sgn,ank,(sgn*0.1,-1,0.6),(sgn*0.04,-math.cos(a),-math.sin(a))); aim('toe'+s,(0,-1,0.02))
            sh=PB['upper'+s].head.copy(); kn=PB['shin'+s].head.copy()
            arm(s,sgn,kn+Vector((sgn*0.13,0.12,0.205)),(sgn*0.5,0.6,-0.3),(0,0,-1),curl=(0.4,0.5,0.35),grab=False)
        k=(PB['shinL'].head+PB['shinR'].head)/2
        return dict(k=k)
    def update(st_,p):
        k=st_['k']; pad.location=(0,k.y+0.10,k.z+OPT.get('kpz',0.135)); setbeam(arm_,Vector((0.37,k.y+0.10,k.z+OPT.get('kpz',0.135))),Vector((0.37,CPY,0.77)))
    return dict(F=0.0,pose=pose,update=update,cam=((OPT.get('sccx',2.55),Y0-OPT.get('sccy',1.05),0.95),(0.0,Y0-0.22,0.55),OPT.get('sclens',33)))      # more from the side: calves in view

@ex
def incline_db_fly():
    ST=0.45; PZ=ST+0.13; YH=Y0; PH=Vector((0,YH,PZ)); incline_bench(PH,ST)
    activate(('clavicular head of pectoralis major','sternocostal head of pectoralis major'),('clavicular part of&deltoid','biceps brachii','coracobrachialis'))
    dbs={s:dumbbell(0.05,0.065,0.07) for s in 'LR'}; A=R(30)
    t=Vector((0,math.cos(A),math.sin(A))); nu=Vector((0,-math.sin(A),math.cos(A))); X=Vector((1,0,0))
    def pose(p):
        e=smooth(p); reset(); rot('pelvis',R(-90+30),'X'); move('pelvis',(0,YH,PZ)); rot('neck',R(-6),'X'); feet_floor(YH,0.40)
        ph=R(74*(1-e)+6*e); g={}
        for sgn,s in ((1,'L'),(-1,'R')):
            sh=PB['upper'+s].head.copy(); L=0.56
            w=sh+X*sgn*math.sin(ph)*L+nu*math.cos(ph)*L+t*0.03
            g[s]=arm(s,sgn,w,X*sgn*0.35+t*0.35-nu,X*(-sgn*math.cos(ph))+nu*math.sin(ph))
        return dict(g=g)
    return dict(F=0.0,pose=pose,update=upd_db(dbs),cam=((2.55,YH-1.55,1.85),(0.0,YH+0.18,0.78),44))

@ex
def good_morning():
    OPT.setdefault("devmax",50)
    activate(('long head of biceps femoris','semitendinosus','semimembranosus','gluteus maximus'),('adductor magnus','longissimus','iliocostalis','multifidus'),through=ERECT)
    bb=barbell(0.20,1.05,1)
    def pose(p):
        e=smooth(p); reset(); pz=0.83-0.05*e; py=Y0+0.02+0.17*e
        rot('pelvis',R(4+68*e),'X'); move('pelvis',(0,py,pz)); rot('neck',R(OPT.get('gm_neck',2)),'X')
        for sgn,s in ((1,'L'),(-1,'R')): leg(s,sgn,(sgn*0.15,Y0-0.03,0.068),(sgn*0.2,-1,0.05),(sgn*0.12,-0.93,-0.36))
        Tc=tf('chest'); c=Tc@Vector((0,0.045,1.395)); g={}; ax=(Tc.to_3x3()@Vector((1,0,0))).normalized()
        for sgn,s in ((1,'L'),(-1,'R')):
            rot('clav'+s,R(sgn*-10),'Z'); g[s]=arm(s,sgn,c+ax*sgn*0.42,Tc.to_3x3()@Vector((sgn*0.6,0.5,-1.0)),Tc.to_3x3()@Vector((0,-1,0.6)),bar=ax,curl=CURL_RING,roll=OPT.get('sqroll',-35))      # humeral external rotation holds the low bar; forearm stays near 0 instead of -36 supination
        return dict(g=g,c=c,ax=ax)
    def update(st_,p): place(bb,st_['c'],st_['ax'])
    return dict(F=0.0,pose=pose,update=update,cam=((2.75,Y0-1.65,1.40),(0.0,Y0+0.10,0.90),38))

@ex
def sumo_deadlift():
    OPT.setdefault('pronfix',1); OPT.setdefault('hingemax',180)      # full hinge alignment: knees over the toes need 80-108 deg of thigh roll (a cap leaves the quads facing inward)      # overhand: forearm near full pronation, never the supination side (twcheck)
    activate(('gluteus maximus','adductor magnus','vastus','rectus femoris'),('long head of biceps femoris','semitendinosus','longissimus','iliocostalis','descending part of&trapezius','adductor longus'),through=ERECT)
    bb=barbell(0.225,1.05,1)
    def bar_y(z,y):
        for s_ in 'LR':           # the bar stays in front of the shins/thighs
            for b_,r_ in (('thigh',0.09),('shin',0.095)):
                a_=PB[b_+s_].head; t_=PB[b_+s_].tail
                if min(a_.z,t_.z)<=z<=max(a_.z,t_.z): k_=(z-a_.z)/(t_.z-a_.z+1e-9); y=min(y,a_.y+(t_.y-a_.y)*k_-r_-0.05)
        return y
    def pose(p):
        e=smooth(p); lo=OPT.get('sumo_lo',0.52); hi=OPT.get('sumo_hi',0.775); pz=lo+(hi-lo)*e; py=Y0+0.10*(1-e); zb=0.225*(1-e)+0.74*e; y0=(Y0-0.12)*(1-e)+(Y0-0.15)*e
        def at(th):
            reset(); rot('pelvis',th,'X'); move('pelvis',(0,py,pz)); rot('neck',R(-24*(1-e)),'X')
            ta_=R(OPT.get('sumo_toe',35)); sw_=OPT.get('sumo_w',0.34)      # toes turned out ta_; knees track over the toes at every depth (a fixed pole pushed them past the feet at the bottom and let them cave in on the way up)
            for sgn,s in ((1,'L'),(-1,'R')):
                an_=(sgn*sw_,Y0-0.06,0.068); leg(s,sgn,an_,knee_over_toes(s,sgn,an_,math.degrees(ta_)),(sgn*math.sin(ta_)*0.93,-math.cos(ta_)*0.93,-0.36))
            return -(_shmid()-Vector((0,bar_y(zb,y0),zb))).length
        _bisect(at,R(0),R(75),-0.590)
        z=min(zb,_shmid().z-0.590); c=Vector((0,bar_y(z,y0),z)); g={}
        for sgn,s in ((1,'L'),(-1,'R')): g[s]=arm(s,sgn,c+Vector((sgn*0.19,0,0)),(sgn*0.4,1.0,0.0),(0,1,0),bar=(1,0,0))
        return dict(g=g)
    return dict(F=0.0,pose=pose,update=upd_bar(bb),cam=((1.50,Y0-2.83,1.25),(0.0,Y0+0.0,0.62),34))      # front three-quarter: from the old side camera the near thigh pointed at the lens and the quads read as a shapeless blob

@ex
def russian_twist():
    YH=Y0+0.05; floor_mat(YH)
    activate(('external oblique','internal oblique'),('rectus abdominis','iliacus','psoas'))
    ball=bpy.data.objects.new('ball',None)
    bpy.ops.mesh.primitive_uv_sphere_add(radius=0.11,segments=32,ring_count=16); mb=bpy.context.object; mb.name='mball'; mb.data.materials.append(DBH); bpy.ops.object.shade_smooth()
    def pose(p):
        e=smooth(p); reset(); rot('pelvis',R(-48),'X'); move('pelvis',(0,YH+0.10,0.135)); tw=R(OPT.get('rt_ang',38))*(2*e-1)
        ax=(PB['spine1'].tail-PB['spine1'].head).normalized()
        for b in ('spine1','spine2','spine3','chest'): rot(b,tw/4,(PB[b].tail-PB[b].head).normalized())
        rot('neck',R(-10),'X')
        for sgn,s in ((1,'L'),(-1,'R')):
            hip=PB['thigh'+s].head.copy(); leg(s,sgn,Vector((sgn*0.13,hip.y-0.52,0.075)),(sgn*0.15,-0.3,1.0),(sgn*0.05,-0.93,-0.36))
        Tc=tf('chest'); R3=Tc.to_3x3(); xs=(R3@Vector((1,0,0))).normalized(); fw=(R3@Vector((0,-1,0))).normalized(); td=(PB['chest'].head-PB['spine1'].head).normalized(); c=PB['spine2'].head+fw*OPT.get('rt_fw',0.30)-td*0.04
        BR=OPT.get('rt_r',0.11)
        for sgn,s in ((1,'L'),(-1,'R')):
            w=c+xs*sgn*0.15-fw*0.03
            for _ in range(4):      # move the wrist until the palm lies on the ball surface (not in it, not floating)
                arm(s,sgn,w,R3@Vector((sgn*0.8,0.3,-0.6)),-xs*sgn,grab=False)
                gp_,n_=palm_gap(s,c,BR)
                if abs(gp_)<0.001: break
                w=w-n_*gp_
            cup_ball(s,c,BR)      # fingers follow the ball surface instead of a fixed curl (fingers went into the ball)
        return dict(c=c)
    def update(st_,p): mb.location=st_['c']
    return dict(F=0.0,pose=pose,update=update,cam=((2.30,Y0-1.75,1.05),(0.0,Y0+0.05,0.38),42))

@ex
def mountain_climbers():
    OPT.setdefault('pronfix',1); floor_mat(Y0+0.10)
    activate(('rectus abdominis','iliacus','psoas','rectus femoris'),('external oblique','serratus anterior','clavicular part of&deltoid','gluteus maximus'))
    TY=Y0+0.62; HY=[None]; BETA=[None]
    def body(beta):
        reset(); rot('pelvis',beta,'X'); move('pelvis',(0,Y0,ZH)); rot('neck',R(-14),'X'); rot('head',R(-6),'X')
        for sgn,s in ((1,'L'),(-1,'R')): aim('foot'+s,(0,-0.30,-0.95)); aim('toe'+s,(0,-1,0.15))
        upd(); toe=(PB['toeL'].tail+PB['toeR'].tail)/2; P=PB['pelvis'].head.copy(); move('pelvis',P+Vector((0,TY-toe.y,OPT.get('toe_z',0.046)-toe.z)))      # toe-tip bone 4.6 cm up: at 1.2 cm the toes sank 3.4 cm into the floor (FLOOR check)
        return _shmid().z
    def pose(p):
        e=smooth(p)
        if BETA[0] is None:
            _bisect(body,R(45),R(89),0.56); BETA[0]=PB['pelvis'].matrix.copy(); HY[0]=_shmid().y-0.01
            BETA.append([PB['foot'+s].head.copy() for s in 'LR'])
        def bump(x): x=max(0.0,min(1.0,x)); return 0.5-0.5*math.cos(2*math.pi*x)
        KK={'R':bump(2*e),'L':bump(2*e-1)}; K=max(KK.values())
        reset(); PB['pelvis'].matrix=BETA[0]; upd()
        piv=_shmid(); X=Vector((1,0,0))      # small pike: the body turns about the shoulder line so the hips rise and the swinging knee clears the mat
        PB['pelvis'].matrix=Matrix.Translation(piv)@Matrix.Rotation(R(OPT.get('mc_pa',9)*K+OPT.get('mc_pb',9)*math.sin(math.pi*K)),4,X)@Matrix.Translation(-piv)@BETA[0]; upd()      # hips highest mid-swing, when the thigh points down
        rot('neck',R(-14),'X'); rot('head',R(-6),'X')
        ext={s:BETA[1][i] for i,s in enumerate('LR')}
        # one leg at a time: right knee to the chest and back, then the left; the other foot stays on the floor
        for sgn,s in ((1,'L'),(-1,'R')):
            k=KK[s]; leg(s,sgn,ext[s],(0,-1,-0.05),Vector((0,-0.30,-0.95))); aim('toe'+s,(0,-1,0.15))
            if k>0:      # joint angles, not an ankle target: IK flipped the knee to the mat and then up into the torso as the foot passed under the hip
                rot('thigh'+s,-sgn*R(OPT.get('mc_aa',12)*k+OPT.get('mc_ab',18)*math.sin(math.pi*k)),'Y')      # knee swings a little out mid-way, ends toward the elbow
                rot('thigh'+s,-R(OPT.get('mc_hip',130))*k,X); rot('shin'+s,R(OPT.get('mc_knee',140))*(1-(1-k)**2),X)      # the heel lifts first (knee leads the hip), so the foot never drags through the mat
                rot('foot'+s,R(OPT.get('mc_ank',-35))*k,X); rot('toe'+s,R(OPT.get('mc_toe',20))*k,X)
        for sgn,s in ((1,'L'),(-1,'R')):
            arm(s,sgn,Vector((sgn*0.25,HY[0],OPT.get('pu_wz',0.062))),(sgn*0.55,1.0,0.35),OPT.get('pu_pdir',(0,1,0)),curl=FLAT,grab=False); flat_hand(s,(0,-1,-0.04))      # palm faces the feet before the wrist extends: pdir must not lie along the vertical forearm, or the twist flips sign between frames
        return {}
    return dict(F=0.0,pose=pose,update=lambda st_,p:None,cam=((2.55,Y0-1.85,1.05),(0.0,Y0+0.10,0.30),48),glowf=lambda q:0.9)      # the legs work in turn: glow stays on
