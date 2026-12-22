# ======================= batch 48 (2026-12-22)
def _mball(r=0.12):
    bpy.ops.mesh.primitive_uv_sphere_add(radius=r,segments=32,ring_count=16); mb=bpy.context.object; mb.name='mball'; mb.data.materials.append(DBH); bpy.ops.object.shade_smooth(); return mb

def _hold_ball(c,BR,R3,pole=(0.8,0.3,-0.6),tw=None):
    """both palms on the sides of a ball at c (palm surface on the ball, fingers cupped round it)"""
    xs=(R3@Vector((1,0,0))).normalized(); fw=(R3@Vector((0,-1,0))).normalized()
    for sgn,s in ((1,'L'),(-1,'R')):
        w=c+xs*sgn*(BR+0.04)-fw*0.03
        for _ in range(4):
            arm(s,sgn,w,R3@Vector((sgn*pole[0],pole[1],pole[2])),-xs*sgn,grab=False,tw=tw)
            gp_,n_=palm_gap(s,c,BR)
            if abs(gp_)<0.001: break
            w=w-n_*gp_
        cup_ball(s,c,BR)

@ex
def crucifix():
    # Crucifix: standing, a weight in each hand; raise the arms out to the sides until they are parallel to the floor and hold them there as long
    # as possible without letting them drop (shown as the raise into the hold and the lowering)
    activate(('acromial part of deltoid','supraspinatus'),('clavicular part of deltoid','descending part of&trapezius','flexor carpi','extensor carpi radialis'))
    dbs={s:dumbbell(0.05,0.065,0.07) for s in 'LR'}
    def pose(p):
        e=smooth(min(1.0,p/0.55)); reset(); stand_legs(); rot('chest',R(-3*e),'X'); g={}
        for sgn,s in ((1,'L'),(-1,'R')):
            sh=PB['upper'+s].head.copy(); a=R(12+78*e); L=0.57
            w=sh+Vector((sgn*math.sin(a)*L,-0.02,-math.cos(a)*L))      # straight arms out to the sides, parallel to the floor in the hold
            g[s]=arm(s,sgn,w,(sgn*0.3,0.6,-0.4+0.5*e),Vector((-sgn,0,0)).lerp(Vector((0,0,-1)),e),sq=0.04)
        return dict(g=g)
    return dict(F=0.0,pose=pose,update=upd_db(dbs),cam=tuple(OPT.get('cx_cam',((1.95,Y0-2.95,1.45),(0.0,Y0,1.10),38))))

@ex
def isometric_chest_squeezes():
    # Isometric_Chest_Squeezes: standing, elbows bent 90 deg, palms pressed together in front of the chest with the fingers pointing forward;
    # press the hands into each other contracting the chest, building the tension slowly, hold, release
    OPT.setdefault('pronfix',1)
    activate(('pectoralis major',),('clavicular part of&deltoid','triceps brachii','serratus anterior'))
    def pose(p):
        e=smooth(p); reset(); stand_legs(); Tc=tf('chest'); R3=Tc.to_3x3()
        for sgn,s in ((1,'L'),(-1,'R')):
            w=Tc@Vector((sgn*(OPT.get('ic_x',0.045)-0.012*e),-OPT.get('ic_y',0.36),OPT.get('ic_z',1.26)))      # wrists in front of the sternum, palms meet in the middle
            arm(s,sgn,w,R3@Vector((sgn*1.0,0.2,-0.55-0.25*e)),R3@Vector((-sgn,0,0)),grab=False,curl=FLAT); flat_hand(s,R3@Vector((-sgn*0.12,-1,0.10)))      # fingers forward, elbows lift a little as the squeeze builds
        return {}
    return dict(F=0.0,pose=pose,update=lambda st_,p:None,cam=tuple(OPT.get('ic_cam',((1.45,Y0-2.35,1.55),(0.0,Y0,1.25),32))))

@ex
def overhead_slam():
    # Overhead_Slam: medicine ball in both hands, feet shoulder width; reach the ball overhead extending the whole body, then slam it into the
    # floor in front as hard as possible, catch it on the bounce and come back up (cycle2, one rep)
    OPT.setdefault('pronfix',1)
    activate(('latissimus dorsi','rectus abdominis'),('teres major','long head of triceps brachii','gluteus maximus','external oblique','pectoralis major'),through=ERECT)
    BR=0.12; mb=_mball(BR)
    SQ=[(0.0,0.10),(0.30,0.0),(0.50,0.95),(0.62,0.80),(0.74,0.55),(1.0,0.10)]      # knee bend
    HG=[(0.0,0.08),(0.30,-0.06),(0.50,0.95),(0.62,0.85),(0.74,0.55),(1.0,0.08)]      # hip hinge
    TOE=[(0.0,0.0),(0.20,0.0),(0.30,1.0),(0.38,0.0),(1.0,0.0)]
    OFF=[(0.0,(0,-0.30,-0.26)),(0.30,(0,-0.08,0.60)),(0.44,(0,-0.45,-0.05)),(0.56,(0,-0.40,-0.48)),(0.64,(0,-0.42,-0.50)),(0.85,(0,-0.36,-0.40)),(1.0,(0,-0.30,-0.26))]      # hands relative to the shoulders
    PR=Vector((0,Y0-0.46,0.98)); PF=Vector((0,Y0-0.58,BR)); PC=Vector((0,Y0-0.47,0.64)); TR,TH,TC=0.47,0.53,0.72      # release, floor hit, catch
    def offs(t):
        ks=[k for k,_ in OFF]; i=max(j for j in range(len(ks)) if ks[j]<=t) if t<1.0 else len(ks)-2; i=min(i,len(ks)-2)
        u=smooth((t-ks[i])/(ks[i+1]-ks[i])); return Vector(OFF[i][1]).lerp(Vector(OFF[i+1][1]),u)
    def ball(t):
        if t<TR or t>=TC: return None
        if t<TH: u=(t-TR)/(TH-TR); return PR.lerp(PF,u*u)      # thrown down, speeding up
        u=(t-TH)/(TC-TH); y=PF.y+(PC.y-PF.y)*u; z=BR+(PC.z-BR)*(1-(1-u)**2); return Vector((0,y,z))      # bounce up, slowing to the catch
    def pose(p):
        t=p%1.0; q=_cr(SQ,t); hg=_cr(HG,t); tp=max(0.0,min(1.0,_cr(TOE,t)))
        reset(); pz=0.82-0.24*q+0.08*tp; py=Y0+0.03+0.14*hg
        rot('pelvis',R(4+50*hg),'X'); move('pelvis',(0,py,pz)); rot('chest',R(-6*hg),'X'); rot('neck',R(-18*hg),'X')
        for sgn,s in ((1,'L'),(-1,'R')):
            an_=Vector((sgn*0.17,Y0-0.04+0.05*tp,0.074+0.10*tp))
            leg(s,sgn,an_,knee_over_toes(s,sgn,tuple(an_),20),(sgn*0.20,-0.88+0.4*tp,-0.36-0.55*tp))
        sm=_shmid(); H=sm+offs(t)
        wr=max(0.0,min(1.0,(t-0.38)/(TR-0.38))) if t<TR else max(0.0,1.0-(t-TR)/0.09); wc=max(0.0,min(1.0,(t-0.62)/(TC-0.62))) if t<TC else max(0.0,1.0-(t-TC)/0.10)      # hands meet the release and catch points
        H=H.lerp(PR,smooth(wr)).lerp(PC,smooth(wc))
        b=ball(t); c=H if b is None else b
        R3=tf('chest').to_3x3(); _hold_ball(H,BR,R3,tw=R(OPT.get('os_tw',90)))      # palms keep the ball's shape even when it is away; fixed twist (the free one flipped 88 -> 172 -> 49 overhead)
        return dict(c=c)
    def update(st_,p): mb.location=st_['c']
    return dict(F=0.0,pose=pose,update=update,cam=tuple(OPT.get('os_cam',((2.65,Y0-2.45,1.65),(0.0,Y0-0.15,1.15),46))))

@ex
def supine_chest_throw():
    # Supine_Chest_Throw: lying on the back, knees bent, a medicine ball on the chest held from underneath with both hands; explode, extending
    # the elbows to throw the ball straight up as high as possible, catch it with both hands as it comes down and absorb it back to the chest
    OPT.setdefault('pronfix',1); YH=Y0; PZ=0.142; floor_mat(YH+0.20)
    activate(('triceps brachii','pectoralis major'),('clavicular part of&deltoid','anconeus','serratus anterior'))
    BR=0.12; mb=_mball(BR); TR,TP,TC=0.22,0.50,0.78; C_={}
    def pose(p):
        t=p%1.0; supine(PZ,YH); rot('neck',R(10),'X')
        for sgn,s in ((1,'L'),(-1,'R')): leg(s,sgn,(sgn*0.14,PB['thigh'+s].head.y-0.42,0.078),(sgn*0.2,-0.4,1.0),(sgn*0.05,-0.93,-0.36))
        Tc=tf('chest'); R3=Tc.to_3x3(); sm=_shmid(); up=Vector((0,0,1))
        C0=Tc@Vector((0,-OPT.get('sc_c0',0.335),1.30)); CE=Vector((0,C0.y-0.02,sm.z+OPT.get('sc_ext',0.66)))      # ball on the chest, and at arms' length above it
        if t<TR: k=smooth(t/TR); H=C0.lerp(CE,k*k*(3-2*k))
        elif t<TC: H=CE
        else: H=CE.lerp(C0,smooth((t-TC)/(1-TC)))
        if TR<=t<TC: u=(t-TR)/(TC-TR); ap=OPT.get('sc_up',0.95); c=CE+up*(4*ap*u*(1-u))      # free flight: up to the top and back to the hands
        else: c=H
        _hold_ball(H,BR,R3,pole=(0.9,0.2,-0.4))
        return dict(c=c)
    def update(st_,p): mb.location=st_['c']
    return dict(F=0.0,pose=pose,update=update,cam=tuple(OPT.get('sc_cam',((2.65,YH-1.55,1.75),(0.0,YH+0.10,0.95),48))))

@ex
def kneeling_arm_drill():
    # Kneeling_Arm_Drill: half kneeling, left foot in front and right knee down, pressing through the front heel; swing the arms in long
    # pendulum strokes, then close the elbow angle and drive them as in a run, building to a sprint (cycle2)
    OPT.setdefault('pronfix',1); floor_mat(Y0+0.05)
    activate(('clavicular part of&deltoid','scapular spinal part of deltoid'),('latissimus dorsi','rectus abdominis','external oblique','biceps brachii','triceps brachii'))
    def pose(p):
        t=p%1.0; reset(); move('pelvis',(0,Y0+0.10,OPT.get('ka_pz',0.56))); rot('pelvis',R(4),'X'); rot('chest',R(4),'X')
        leg('L',1,(0.12,Y0-0.36,0.078),(0.1,-1,0.2),(0.06,-0.93,-0.36))      # front foot flat
        leg('R',-1,(-0.12,Y0+0.52,0.115),(0,-0.2,-1),(0,-0.10,-0.99)); aim('toeR',(0,-1,0.05))      # rear knee down, toes tucked under
        A=R(OPT.get('ka_amp',48)); g={}
        for sgn,s in ((1,'L'),(-1,'R')):
            ph=A*math.sin(4*math.pi*t+(0 if s=='L' else math.pi))      # arms swing opposite each other, two strokes per loop
            sh=PB['upper'+s].head.copy(); lu,lf=_arm_len()
            du=Vector((sgn*0.06,-math.sin(ph),-math.cos(ph))).normalized(); fe=R(88)
            df=Vector((0,-math.sin(ph+fe),-math.cos(ph+fe))).normalized()      # elbow at about 90 deg
            w=sh+du*lu+df*lf
            arm(s,sgn,w,(sgn*0.3,0.9,-0.4),Vector((-sgn,0,0)),grab=True)
        return dict(g=g)
    return dict(F=0.0,pose=pose,update=lambda st_,p:None,cam=tuple(OPT.get('ka_cam',((2.45,Y0-1.65,1.25),(0.0,Y0+0.05,0.75),40))))

@ex
def handstand_push_ups():
    # Handstand_Push-Ups: back to a wall, hands on the floor at shoulder width a little out from it, kicked up into a handstand with the heels
    # resting on the wall, arms and legs straight; bend the elbows to lower until the head nearly touches the floor, press back up
    OPT.setdefault('pronfix',1); YW=Y0-0.45; box('hwall',(0,YW-0.05,1.25),(2.2,0.10,2.5),WOOD); floor_mat(YW+0.55)
    activate(('clavicular part of&deltoid','acromial part of deltoid','triceps brachii'),('descending part of&trapezius','serratus anterior','anconeus','pectoralis major','rectus abdominis'))
    HY=YW+OPT.get('hs_hy',0.24); hi=OPT.get('hs_hi',0.56); lo=OPT.get('hs_lo',0.34)
    def build(z,ys):
        reset(); rot('pelvis',R(180),'X'); rot('neck',R(-28),'X'); rot('head',R(-10),'X')      # upside down, facing away from the wall, head back to look at the floor
        for s in 'LR': aim('foot'+s,(0,-0.25,0.97)); aim('toe'+s,(0,-0.3,0.95))      # toes pointed
        upd(); sm=_shmid(); P=PB['pelvis'].head.copy(); move('pelvis',P+(Vector((0,ys,z))-sm)); upd()
        hm=(PB['footL'].head+PB['footR'].head)/2; d=hm-Vector((0,ys,z)); want=YW+0.10-ys      # tip the body so the heels rest on the wall
        a=math.atan2(want,d.z); M=Matrix.Translation(Vector((0,ys,z)))@Matrix.Rotation(-a,4,'X')@Matrix.Translation(-Vector((0,ys,z)))
        PB['pelvis'].matrix=M@PB['pelvis'].matrix; upd()
        return _shmid()
    def pose(p):
        e=smooth(p); z=hi+(lo-hi)*e; ys=HY+0.03+OPT.get('hs_dy',0.07)*e      # shoulders sink and the head moves a little ahead of the hands
        build(z,ys)
        for sgn,s in ((1,'L'),(-1,'R')):
            _flat_palm(s,sgn,Vector((sgn*0.24,HY,0.06)),Vector((sgn*0.10,1,0)).normalized(),Vector((0,0,-1)),lambda q: q.z-0.012-0.022,(sgn*0.8,0.6,0.4),tuple(OPT.get('hs_pd',(0,0.6,-0.8))),bar=(1,0,0))      # palms flat, fingers pointing away from the wall
        return {}
    return dict(F=0.0,pose=pose,update=lambda st_,p:None,cam=tuple(OPT.get('hs_cam',((4.40,Y0+0.95,1.10),(0.0,Y0-0.30,1.05),40))))

@ex
def platform_hamstring_slides():
    # Platform_Hamstring_Slides: lying on the back on a smooth floor with the legs extended, a towel under one heel; bend that knee, sliding the
    # heel toward the buttocks with the other leg staying straight, then slide it back out
    OPT.setdefault('pronfix',1); YH=Y0; PZ=0.142; floor_mat(YH+0.15,2.20)
    activate(('long head of biceps femoris&left','semitendinosus&left','semimembranosus&left'),('gluteus maximus&left','medial head of gastrocnemius&left'))
    tw=box('towel',(0,0,0.006),(0.22,0.30,0.012),PAD)
    def pose(p):
        e=smooth(p); supine(PZ,YH); rot('neck',R(10),'X'); hip=PB['thighL'].head.copy(); hr=PB['thighR'].head.copy()
        leg('R',-1,(-0.10,hr.y-0.82,0.075),(0,0,1),(-0.03,-0.30,0.95))      # right leg straight on the floor
        ay=hip.y-OPT.get('hs2_a0',0.82)+(OPT.get('hs2_a0',0.82)-OPT.get('hs2_a1',0.30))*e
        leg('L',1,(0.10,ay,0.075),(0.10,0.0,1.0),(0.03,-0.30+0.25*e,0.95))      # left heel slides in on the towel, knee rising
        for sgn,s in ((1,'L'),(-1,'R')):
            sh=PB['upper'+s].head.copy(); arm(s,sgn,(sgn*0.25,sh.y-0.45,0.05),(sgn*1.0,0.2,0.5),(0,0,-1),curl=FLAT,grab=False); flat_hand(s,(sgn*0.05,-1,0.0))
        return dict(h=PB['footL'].head.copy())
    def update(st_,p): tw.location=(0.10,st_['h'].y+0.02,0.006)
    return dict(F=0.0,pose=pose,update=update,cam=tuple(OPT.get('hs2_cam',((2.45,YH-1.30,1.20),(0.0,YH-0.10,0.30),42))))

@ex
def seated_head_harness_neck():
    # Seated_Head_Harness_Neck_Resistance: sitting on the end of a flat bench, feet wide with the toes out, torso leaning forward almost level
    # with the floor and the hands on the knees, a head harness on with the weight hanging between the legs; lower the chin toward the chest,
    # then raise the head back up by extending the neck
    OPT.setdefault('pronfix',1)
    activate(('splenius capitis','semispinalis capitis'),('descending part of&trapezius','splenius cervicis','levator scapulae'))
    BT=0.44; YB=Y0+0.10; flat_bench(YB+0.55,BT,L=1.10); PR=0.14
    ring=_torus('hring',(0,0,0),(0,0,1),OPT.get('hh_rr',0.146),0.012,BANDM); strap=[cyl('hstr'+k,(0,0,0),(0,0,1),0.012,BANDM) for k in ('L','R','L2','R2')]
    chain=cyl('hchain',(0,0,0),(0,0,1),0.008,STEEL); pl=cyl('hpl',(0,0,0),(0,0,0.03),PR,IRON)
    def pose(p):
        e=smooth(p); reset(); rot('pelvis',R(OPT.get('hh_lean',58)),'X'); move('pelvis',(0,YB+0.06,BT+0.12)); rot('chest',R(6),'X')
        for sgn,s in ((1,'L'),(-1,'R')): leg(s,sgn,(sgn*0.30,YB-0.42,0.075),(sgn*0.6,-1,0.2),(sgn*0.35,-0.88,-0.36))      # feet wide, toes out
        nk=R(OPT.get('hh_lo',34)+(OPT.get('hh_hi',-26)-OPT.get('hh_lo',34))*e); rot('neck',nk*0.55,'X'); rot('head',nk*0.45,'X')      # chin down -> head up
        for sgn,s in ((1,'L'),(-1,'R')):
            kn=PB['shin'+s].head.copy(); arm(s,sgn,kn+Vector((0,-0.02,0.07)),(sgn*1.0,0.5,0.0),(0,0,-1),curl=FLAT,grab=False); flat_hand(s,(sgn*0.05,-1,-0.2))      # hands on the knees
        Th=tf('head'); R3=Th.to_3x3(); H0=_rest('head'); H1=_rest('head','tail'); M=(H0+H1)/2
        c=Th@(M+Vector((0,0.0,0.03))); ax=(R3@Vector((0,0,1))).normalized()      # band round the head at the forehead line
        sl={sgn:Th@(M+Vector((sgn*0.146,-0.01,0.03))) for sgn in (1,-1)}; jw={sgn:Th@(M+Vector((sgn*0.115,-0.09,-0.11))) for sgn in (1,-1)}; hook=Th@(M+Vector((0,-0.20,-0.15)))      # straps down the outside of the cheeks to a ring under the chin
        bot=Vector((hook.x,hook.y,OPT.get('hh_pz',0.30)))      # the weight hangs straight down below the chin
        return dict(c=c,ax=ax,sl=sl,jw=jw,hook=hook,bot=bot)
    def update(st_,p):
        ring.location=st_['c']; ring.rotation_euler=st_['ax'].to_track_quat('Z','Y').to_euler()
        for sgn,k in ((1,0),(-1,1)): setcyl(strap[k],st_['sl'][sgn],st_['jw'][sgn]); setcyl(strap[k+2],st_['jw'][sgn],st_['hook'])
        setcyl(chain,st_['hook'],st_['bot']); setcyl(pl,st_['bot']-Vector((0,0.015,PR)),st_['bot']+Vector((0,0.015,-PR)))      # plate hangs edge-on from the chain
    return dict(F=0.0,pose=pose,update=update,cam=tuple(OPT.get('hh_cam',((2.45,Y0-1.75,1.20),(0.0,Y0-0.05,0.65),40))))

@ex
def speed_band_overhead_triceps():
    # Speed_Band_Overhead_Triceps: a band anchored low behind you, its end pulled up behind the head with an overhand grip and the elbows up;
    # extend the elbows quickly to straighten the arms overhead keeping the upper arms still, return under control
    OPT.setdefault('pronfix',1); _bpost(0,Y0+0.72,0.25)
    activate(('long head of triceps brachii','lateral head of triceps brachii','medial head of triceps brachii'),('anconeus','rectus abdominis'))
    st={k:cyl('sbt'+k,(0,0,0),(0,0,1),0.009,BANDM) for k in ('L','R','x')}; A=Vector((0,Y0+0.72,0.18))
    def pose(p):
        e=smooth(p); reset(); stand_legs(); g={}; lu,lf=_arm_len()
        th=R(OPT.get('so_f0',135)-(OPT.get('so_f0',135)-OPT.get('so_f1',24))*e)      # elbow bend: hands behind the head -> arms straight overhead
        for sgn,s in ((1,'L'),(-1,'R')):
            sh=PB['upper'+s].head.copy(); u=Vector((sgn*0.10,0.12,1.0)).normalized(); b=Vector((0,1,-0.12)).normalized(); b=(b-b.dot(u)*u).normalized()
            E_=sh+u*lu; f=(u*math.cos(th)+b*math.sin(th)).normalized()      # upper arm near vertical beside the head, forearm folds back behind it
            g[s]=_pin_arm(s,sgn,E_,f,lf,-f.cross(Vector((1,0,0))).normalized(),sq=0.0,bar=None,bend=-u,its=10)      # elbow pinned up by the head; the free IK swung it between frames near the top
        return dict(g=g)
    def update(st_,p):
        g=st_['g']; setcyl(st['L'],A+Vector((0.02,0,0)),g['L']); setcyl(st['R'],A-Vector((0.02,0,0)),g['R']); setcyl(st['x'],g['L'],g['R'])      # both band ends from the low anchor up to the hands
    return dict(F=0.0,pose=pose,update=update,cam=tuple(OPT.get('so_cam',((2.45,Y0-1.75,1.70),(0.0,Y0+0.15,1.30),40))))

@ex
def band_prone_pull_apart():
    # Band_Prone_Pull_Apart: lying face down on a mat, arms stretched overhead holding a band with a wide grip; pull the band down and back in an
    # arc until it reaches the neck and upper back, squeezing the shoulder blades, the chest lifting slightly; pause, return under control
    OPT.setdefault('pronfix',1); YH=Y0+0.10; floor_mat(YH+0.20,2.30)
    activate(('rhomboid','transverse part of&trapezius','scapular spinal part of deltoid'),('ascending part of&trapezius','infraspinatus','teres minor','longissimus'))
    bnd=cyl('bppa',(0,0,0),(0,0,1),0.009,BANDM)
    def pose(p):
        e=smooth(p); reset(); rot('pelvis',R(90-6*e),'X'); move('pelvis',(0,YH+0.55,0.13)); upd()
        rot('chest',R(-6*e),'X'); rot('neck',R(-14),'X')      # chest lifts a little
        for sgn,s in ((1,'L'),(-1,'R')): hip=PB['thigh'+s].head.copy(); leg(s,sgn,(sgn*0.10,hip.y+0.82,0.075),(0,0,-1),(0,0.30,-0.95))      # legs straight, toes on the mat
        for sgn,s in ((1,'L'),(-1,'R')): _clav(s,sgn,OPT.get('pp_ret',16)*e,0)      # shoulder blades squeeze
        Tc=tf('chest'); R3=Tc.to_3x3(); g={}
        a=R(OPT.get('pp_a0',172)-(OPT.get('pp_a0',172)-OPT.get('pp_a1',95))*e)      # arm angle from down along the body (0) to overhead (180), in the frontal plane of the torso
        for sgn,s in ((1,'L'),(-1,'R')):
            sh=PB['upper'+s].head.copy(); up=(R3@Vector((0,0,1))).normalized(); xs=(R3@Vector((1,0,0))).normalized(); bk=(R3@Vector((0,1,0))).normalized()
            d=(up*(-math.cos(a))+xs*sgn*math.sin(a)+bk*0.10*e).normalized(); w=sh+d*0.58
            g[s]=arm(s,sgn,w,R3@Vector((sgn*0.2,1.0,0.0)),(R3@Vector((0,-1,0))).normalized(),bar=tuple(d.cross(R3@Vector((0,-1,0))).normalized()),sq=0.03,tw=R(OPT.get('pp_tw',150)))      # straight arms sweep down and out, palms toward the floor; fixed twist (the free one flipped 172 -> -14)
        return dict(g=g)
    def update(st_,p): setcyl(bnd,st_['g']['L'],st_['g']['R'])
    return dict(F=0.0,pose=pose,update=update,cam=tuple(OPT.get('pp_cam',((1.95,Y0-1.85,1.65),(0.0,Y0+0.30,0.25),40))))
