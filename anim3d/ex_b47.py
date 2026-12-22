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
    # Isometric_Chest_Squeezes: standing, elbows bent 90 deg, open palms pressed flat together in front of the chest, fingers together and
    # pointing forward; press the hands into each other contracting the chest, building the tension slowly, hold, release
    OPT.setdefault('pronfix',1)
    activate(('pectoralis major',),('clavicular part of&deltoid','triceps brachii','serratus anterior'))
    def pose(p):
        e=smooth(p); reset(); stand_legs(); Tc=tf('chest'); R3=Tc.to_3x3(); hd=R3@Vector((0,-1,0.12))
        for sgn,s in ((1,'L'),(-1,'R')):
            W=Tc@Vector((sgn*0.03,-(OPT.get('ic_y',0.30)+0.02*e),OPT.get('ic_z',1.25)))
            for _ in range(6):
                arm(s,sgn,W,R3@Vector((sgn*1.0,0.2,-0.50+0.30*e)),R3@Vector((-sgn,0,0)),grab=False,curl=FLAT); _orient(s,hd,R3@Vector((-sgn,0,0)))
                q=palm_dist(s,lambda v:sgn*v.x-0.022)
                if abs(q)<0.001: break
                W=W-Vector((sgn*q,0,0))      # palm surfaces meet exactly in the middle
        return {}
    return dict(F=0.0,pose=pose,update=lambda st_,p:None,cam=tuple(OPT.get('ic_cam',((1.75,Y0-1.45,2.15),(0.0,Y0-0.12,1.22),46))))

@ex
def overhead_slam():
    # Overhead_Slam: medicine ball in both hands, feet shoulder width; reach the ball overhead extending the whole body, then slam it into the
    # floor in front as hard as possible, catch it on the bounce and come back up (cycle2, one rep)
    OPT.setdefault('pronfix',1)
    activate(('latissimus dorsi','rectus abdominis'),('teres major','long head of triceps brachii','gluteus maximus','external oblique','pectoralis major'),through=ERECT)
    BR=0.12; mb=_mball(BR)
    SQ=[(0.0,0.10),(0.30,0.0),(0.50,0.95),(0.62,0.80),(0.74,0.55),(1.0,0.10)]
    HG=[(0.0,0.08),(0.30,-0.06),(0.50,0.95),(0.62,0.85),(0.74,0.55),(1.0,0.08)]
    AN=[(0.0,62),(0.08,66),(0.30,168),(0.36,160),(0.50,38),(0.62,34),(0.74,40),(1.0,62)]      # arm angle: 0 = straight down, 90 = forward, 180 = overhead
    RD=[(0.0,0.40),(0.12,0.42),(0.30,0.64),(0.50,0.60),(0.62,0.60),(0.74,0.58),(1.0,0.40)]      # shoulders -> ball
    TR,TH,TC=0.46,0.52,0.73; C_={}
    def body(t):
        q=_cr(SQ,t); hg=_cr(HG,t); reset(); rot('pelvis',R(4+50*hg),'X'); move('pelvis',(0,Y0+0.03+0.14*hg,0.81-0.24*q)); rot('chest',R(-6*hg),'X'); rot('neck',R(-18*hg),'X')
        for sgn,s in ((1,'L'),(-1,'R')): an_=(sgn*0.17,Y0-0.04,0.074); leg(s,sgn,an_,knee_over_toes(s,sgn,an_,20),(sgn*0.20,-0.88,-0.36))
        a=R(_cr(AN,t)); d=Vector((0,-math.sin(a),-math.cos(a))); return d,_shmid()+d*_cr(RD,t)
    def pose(p):
        t=p%1.0
        if not C_: C_['R']=body(TR)[1]; C_['C']=body(TC)[1]; C_['F']=Vector((0,C_['R'].y-0.07,BR))
        d,H=body(t); c=H
        if TR<=t<TH: u=(t-TR)/(TH-TR); c=C_['R'].lerp(C_['F'],u*(0.6+0.4*u))      # leaves the hands already fast
        elif TH<=t<TC: u=(t-TH)/(TC-TH); F_,K_=C_['F'],C_['C']; c=Vector((0,F_.y+(K_.y-F_.y)*u,BR+(K_.z-BR)*(1-(1-u)**2)))      # bounce up, slowing into the hands
        xs=Vector((1,0,0)); dn=xs.cross(d); N={};F={};P_={}
        for sgn,s in ((1,'L'),(-1,'R')): N[s]=xs*sgn*0.90-d*0.42; F[s]=d; po=OPT.get('os_po',(0.3,1.0)); P_[s]=xs*sgn*po[0]+dn*po[1]      # palms on the near sides of the ball, fingers forward: rigid in the arm frame, so nothing spins
        _ball_hands(H,BR,N,F,P_,tw=R(OPT['os_tw']) if 'os_tw' in OPT else None)
        return dict(c=c)
    def update(st_,p): mb.location=st_['c']
    return dict(F=0.0,pose=pose,update=update,cam=tuple(OPT.get('os_cam',((2.65,Y0-2.45,1.55),(0.0,Y0-0.15,1.05),34))))

@ex
def supine_chest_throw():
    # Supine_Chest_Throw: lying on the back, knees bent, a medicine ball on the chest held from underneath with both hands; explode, extending
    # the elbows to throw the ball straight up as high as possible, catch it with both hands as it comes down and absorb it back to the chest
    OPT.setdefault('pronfix',1); YH=Y0; PZ=0.142; floor_mat(YH+0.20)
    activate(('triceps brachii','pectoralis major'),('clavicular part of&deltoid','anconeus','serratus anterior'))
    BR=0.12; mb=_mball(BR); TR,TC=0.24,0.76
    def pose(p):
        t=p%1.0; supine(PZ,YH); rot('neck',R(10),'X')
        for sgn,s in ((1,'L'),(-1,'R')): leg(s,sgn,(sgn*0.14,PB['thigh'+s].head.y-0.42,0.078),(sgn*0.2,-0.4,1.0),(sgn*0.05,-0.93,-0.36))
        Tc=tf('chest'); sm=_shmid(); C0=Tc@Vector((0,-OPT.get('sc_c0',0.372),1.26)); CE=Vector((0,C0.y+0.04,sm.z+OPT.get('sc_ext',0.67)))
        dz=CE.z-C0.z; ap=OPT.get('sc_up',0.80); v=4*ap/(TC-TR)      # speed of the ball at release (m per cycle)
        def push(u):      # height 0..1 of the ball on the way out, reaching u=1 at the free-flight speed: no stop in the hands before it leaves
            m=min(2.9,v*TR/dz); return u*u*((m-2)*u+(3-m))
        if t<TR: H=C0.lerp(CE,push(t/TR))
        elif t<TC: H=CE.copy(); H.z-=0.05*math.sin(math.pi*(t-TR)/(TC-TR))
        else: H=C0.lerp(CE,push((1-t)/(1-TC)))
        c=H
        if TR<=t<TC: u=(t-TR)/(TC-TR); c=CE+Vector((0,0,4*ap*u*(1-u)))
        N={};F={};P_={}
        for sgn,s in ((1,'L'),(-1,'R')): nn=OPT.get('sc_n',(0.9,-0.35,-0.3)); N[s]=Vector((sgn*nn[0],nn[1],nn[2])); F[s]=Vector((sgn*0.5,OPT.get('sc_fy',0.3),1.0)); po=OPT.get('sc_po',(0.4,-1.0,-0.6)); P_[s]=Vector((sgn*po[0],po[1],po[2]))      # palms under the ball, fingers up its sides
        _ball_hands(H,BR,N,F,P_,tw=R(OPT['sc_tw']) if 'sc_tw' in OPT else None)
        return dict(c=c)
    def update(st_,p): mb.location=st_['c']
    return dict(F=0.0,pose=pose,update=update,cam=tuple(OPT.get('sc_cam',((2.65,YH-1.75,1.55),(0.0,YH+0.05,0.88),36))))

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
    tw=box('towel',(0,0,0.018),(0.20,0.26,0.012),mat('towelb',(0.75,0.77,0.80),0.9))
    def pose(p):
        e=smooth(p); supine(PZ,YH); rot('neck',R(10),'X'); hip=PB['thighL'].head.copy(); hr=PB['thighR'].head.copy()
        leg('R',-1,(-0.10,hr.y-0.82,0.075),(0,0,1),(-0.03,-0.30,0.95))
        l1=PB['thighL'].bone.length; l2=PB['shinL'].bone.length; kf=R(OPT.get('hs2_k0',16)+(OPT.get('hs2_k1',108)-OPT.get('hs2_k0',16))*p)      # the knee angle grows evenly (p is already eased): an even heel path snaps the knee out of the straight leg
        D=math.sqrt(l1*l1+l2*l2+2*l1*l2*math.cos(kf)); an=Vector((0.12,hip.y-math.sqrt(max(0.0,D*D-(hip.z-0.085)**2-(hip.x-0.12)**2)),0.085))
        leg('L',1,an,(0.10,0.0,1.0),(0,-1,0)); upd(); sd=(PB['shinL'].tail-PB['shinL'].head).normalized()
        q=Vector((1,0,0)).cross(sd); q=q if q.y<0 or q.z>0.5 else -q; am=R(OPT.get('hs2_an',12)); aim('footL',sd*math.sin(am)+q.normalized()*math.cos(am))      # ankle stays near a right angle to the shin: the toes come down as the knee bends instead of folding into it
        for sgn,s in ((1,'L'),(-1,'R')):
            sh=PB['upper'+s].head.copy(); arm(s,sgn,(sgn*0.30,sh.y-0.45,0.05),(sgn*1.0,0.2,0.5),(0,0,-1),curl=FLAT,grab=False); flat_hand(s,(sgn*0.05,-1,0.0))
        return dict(h=PB['footL'].head.copy())
    def update(st_,p): tw.location=(0.12,st_['h'].y-0.02,0.018)
    return dict(F=0.0,pose=pose,update=update,cam=tuple(OPT.get('hs2_cam',((2.45,YH-1.30,1.20),(0.0,YH-0.10,0.30),42))))

@ex
def seated_head_harness_neck():
    # Seated_Head_Harness_Neck_Resistance: sitting on the end of a flat bench, feet wide with the toes out, torso leaning forward, hands on the
    # knees; a head harness (a band round the forehead and straps over the crown) carries a weight on two chains in front of the face; lower
    # the chin toward the chest, then raise the head back up by extending the neck
    OPT.setdefault('pronfix',1)
    activate(('splenius capitis','semispinalis capitis'),('descending part of&trapezius','splenius cervicis','levator scapulae'))
    BT=0.44; YB=Y0+0.10; flat_bench(YB+0.55,BT,L=1.10); PR=0.12; NY=mat('nylon',(0.03,0.03,0.035),0.75)
    H0=_rest('head'); H1=_rest('head','tail'); M=(H0+H1)/2; C0=M+Vector((0,0.0,OPT.get('hh_bz',0.055)))
    bn=_head_strap('hband',C0,(0,-0.18,1),NY,0.032); cr=_head_strap('hcrown',C0,(0,1,0.10),NY,0.026,arc=(0,360)); st2=_head_strap('hcrown2',C0,(1,0,0),NY,0.026,arc=(0,360))
    pp=list(bn['pts']); pp=[Vector(pp[i:i+3]) for i in range(0,len(pp),3)]
    AT={sgn:min(pp,key=lambda q:abs(math.degrees(math.atan2(sgn*(q.x-C0.x),-(q.y-C0.y)))-52)+(0 if sgn*(q.x-C0.x)>0 and q.y<C0.y else 999)) for sgn in (1,-1)}      # D-rings on the band above the temples
    for o,lim in ((cr,None),(st2,None)):      # keep only the part above the band
        me=o.data; import bmesh as _bm; b=_bm.new(); b.from_mesh(me); nb=Vector((0,-0.18,1)).normalized()
        _bm.ops.delete(b,geom=[v for v in b.verts if (v.co-C0).dot(nb)<-0.004],context='VERTS'); b.to_mesh(me); b.free()
    ch={k:cyl('hchain'+str(k),(0,0,0),(0,0,1),0.005,STEEL) for k in (1,-1,0)}; dr={k:_torus('hdr'+str(k),(0,0,0),(1,0,0),0.014,0.003,STEEL) for k in (1,-1)}; pl=cyl('hpl',(0,0,0),(0,0,0.03),PR,IRON)
    def pose(p):
        e=smooth(p); reset(); rot('pelvis',R(OPT.get('hh_lean',50)),'X'); move('pelvis',(0,YB+0.06,BT+0.12)); rot('chest',R(6),'X')
        for sgn,s in ((1,'L'),(-1,'R')): leg(s,sgn,(sgn*0.30,YB-0.42,0.080),(sgn*0.6,-1,0.2),(sgn*0.35,-0.88,-0.36))
        nk=R(OPT.get('hh_lo',30)+(OPT.get('hh_hi',-26)-OPT.get('hh_lo',30))*e); rot('neck',nk*0.55,'X'); rot('head',nk*0.45,'X')
        for sgn,s in ((1,'L'),(-1,'R')):
            kn=PB['shin'+s].head.copy(); arm(s,sgn,kn+Vector((0,0.05,0.136)),(sgn*1.0,0.5,0.0),(0,0,-1),curl=FLAT,grab=False); _orient(s,Vector((sgn*0.05,-1,-0.35)),Vector((0,0.2,-1)))      # palms on the knees
        Th=tf('head'); T={sgn:Th@(AT[sgn]+Vector((sgn*0.006,-0.010,0))) for sgn in (1,-1)}; m=(T[1]+T[-1])/2; hook=m+Vector((0,-OPT.get('hh_ky',0.05),-OPT.get('hh_v',0.22)))
        return dict(Th=Th.copy(),T=T,hook=hook,bot=hook+Vector((0,0,-OPT.get('hh_c',0.12))))      # chains keep their length: the weight rises and falls with the head
    def update(st_,p):
        for o in (bn,cr,st2): o.matrix_world=st_['Th']
        for k in (1,-1): dr[k].location=st_['T'][k]; setcyl(ch[k],st_['T'][k],st_['hook'])
        setcyl(ch[0],st_['hook'],st_['bot']); setcyl(pl,st_['bot']-Vector((0,0.015,PR)),st_['bot']+Vector((0,0.015,-PR)))
    return dict(F=0.0,pose=pose,update=update,cam=tuple(OPT.get('hh_cam',((2.25,Y0-1.75,1.30),(0.0,Y0-0.12,0.68),42))))

@ex
def speed_band_overhead_triceps():
    # Speed_Band_Overhead_Triceps: a band anchored low behind you, its end pulled up behind the head with an overhand grip and the elbows up;
    # extend the elbows quickly to straighten the arms overhead keeping the upper arms still, return under control
    OPT.setdefault('pronfix',1); OPT.setdefault('hinge',1); AY=Y0+OPT.get('so_ay',0.62); _bpost(0,AY,0.25)
    activate(('long head of triceps brachii','lateral head of triceps brachii','medial head of triceps brachii'),('anconeus','rectus abdominis'))
    st={k:cyl('sbt'+k,(0,0,0),(0,0,1),0.009,BANDM) for k in ('L','R','x')}; A=Vector((0,AY,0.18))
    def pose(p):
        e=1-smooth(p); reset(); stand_legs(); rot('neck',R(8),'X'); g={}
        Tc=tf('chest').to_3x3(); up=(Tc@Vector((0,0,1))).normalized(); fw=(Tc@Vector((0,-1,0))).normalized(); u=(up-fw*0.08).normalized(); bk=_behind(u,fw); th=R(20+OPT.get('so_rng',104)*e)
        for sgn,s in ((1,'L'),(-1,'R')): g[s]=_overhead_ext(s,sgn,u,bk,th,OPT.get('so_in',0.0),tw=R(OPT.get('so_tw',184)))      # same hold as the barbell version: the forearm keeps one rotation all the way
        return dict(g=g)
    def update(st_,p):
        g=st_['g']; m=(g['L']+g['R'])/2; x=(g['L']-g['R']).normalized(); w=(g['L']-g['R']).length/2+0.055      # the end of the loop lies across both palms, its two sides leave outside the little fingers
        setcyl(st['x'],m-x*w,m+x*w); setcyl(st['L'],m+x*w,A+Vector((0.03,0,0))); setcyl(st['R'],m-x*w,A-Vector((0.03,0,0)))
    return dict(F=0.0,pose=pose,update=update,cam=tuple(OPT.get('so_cam',((2.65,Y0-1.95,1.60),(0.0,Y0+0.15,1.08),34))))

@ex
def band_prone_pull_apart():
    # Band_Prone_Pull_Apart: lying face down on a mat, arms stretched overhead holding a band with a wide grip; pull it down and back over the
    # head to the level of the neck and upper back, the elbows bending and driving down and back so the band stays clear above the body;
    # squeeze the shoulder blades, return under control
    OPT.setdefault('pronfix',1); YH=Y0+0.10; floor_mat(YH+0.20,2.30)
    activate(('rhomboid','transverse part of&trapezius','scapular spinal part of deltoid'),('ascending part of&trapezius','infraspinatus','teres minor','longissimus'))
    bnd=cyl('bppa',(0,0,0),(0,0,1),0.009,BANDM)
    def pose(p):
        e=p; reset(); rot('pelvis',R(90-6*e),'X'); move('pelvis',(0,YH+0.55,0.143)); upd()
        rot('chest',R(-6*e),'X'); rot('neck',R(OPT.get('pp_nk',2)),'X')
        for sgn,s in ((1,'L'),(-1,'R')): hip=PB['thigh'+s].head.copy(); leg(s,sgn,(sgn*0.10,hip.y+0.80,0.075),(0,0,-1),(0,0.97,-0.20)); aim('toe'+s,(0,1,-0.05))
        for sgn,s in ((1,'L'),(-1,'R')): _clav(s,sgn,OPT.get('pp_ret',16)*e,0)
        R3=tf('chest').to_3x3(); g={}; up=(R3@Vector((0,0,1))).normalized(); xs=(R3@Vector((1,0,0))).normalized(); bk=(R3@Vector((0,1,0))).normalized()
        lf=OPT.get('pp_z0',0.05)+(OPT.get('pp_z1',0.25)-OPT.get('pp_z0',0.05))*smooth(min(1.0,e/0.45))      # hands rise first, then come back over the head
        for sgn,s in ((1,'L'),(-1,'R')):
            sh=PB['upper'+s].head.copy(); w=sh+xs*sgn*(0.16+(OPT.get('pp_x1',0.30)-0.16)*e)+up*(0.52+(OPT.get('pp_u1',0.05)-0.52)*e)+bk*lf
            po=(xs*sgn*1.0-up*(0.3+0.9*e)-bk*0.25).normalized(); g[s]=arm(s,sgn,w,po,(-bk-up*0.2).normalized(),bar=tuple(xs),sq=0.03,tw=R(OPT.get('pp_tw',165)))
        return dict(g=g)
    def update(st_,p):
        g=st_['g']; x=(g['L']-g['R']).normalized(); setcyl(bnd,g['L']+x*0.05,g['R']-x*0.05)
    return dict(F=0.0,pose=pose,update=update,cam=tuple(OPT.get('pp_cam',((1.95,Y0-1.85,1.65),(0.0,Y0+0.30,0.25),40))))

