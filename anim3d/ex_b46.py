# ======================= batch 47 (2026-12-21)
@ex
def physioball_hip_bridge():
    # Physioball_Hip_Bridge: upper back on an exercise ball, hips unsupported, feet flat on the floor about hip width; drive the hips up with the
    # glutes and hamstrings into a bridge (torso level), pause, lower back down
    activate(('gluteus maximus',),('long head of biceps femoris','semitendinosus','semimembranosus','gluteus medius','longissimus'),through=ERECT)
    RB_=0.275; bl=_fitball(RB_); YH=Y0+0.25; S=Vector((0,YH+0.30,2*RB_+OPT.get('pb_sz',0.13))); C_={}
    def pose(p):
        e=smooth(p); t_=OPT.get('pb_t0',34)+(OPT.get('pb_t1',2)-OPT.get('pb_t0',34))*e      # torso up from the hips to the shoulders (deg): hips low -> level bridge
        supine(0.5,YH,t_); upd(); P=PB['pelvis'].head.copy(); move('pelvis',P+(S-_shmid())); upd(); rot('neck',R(10-6*e),'X')
        for sgn,s in ((1,'L'),(-1,'R')): leg(s,sgn,(sgn*0.17,S.y-OPT.get('pb_fy',0.93),0.081),(sgn*0.25,-0.3,1.0),(sgn*0.08,-0.93,-0.36))      # feet flat, shins vertical at the top
        _cross_arms()
        if 'B' not in C_: C_['B']=Vector((0,S.y-OPT.get('pb_by',-0.03),RB_))      # ball under the shoulder blades
        return {}
    def update(st_,p): bl.location=C_['B']
    return dict(F=0.0,pose=pose,update=update,cam=tuple(OPT.get('pb_cam',((2.45,Y0-1.20,1.30),(0.0,Y0+0.20,0.50),42))))

@ex
def weighted_ball_hyperextension():
    # Weighted_Ball_Hyperextension: lying face down over an exercise ball, torso on the ball and level with the floor, balls of the feet on the
    # floor, a plate held under the chin; lower the torso over the ball, then raise it by extending at the waist and lower back, hold, lower
    OPT.setdefault('pronfix',1)
    activate(('longissimus thoracis','iliocostalis lumborum','multifidus lumborum'),('gluteus maximus','long head of biceps femoris','semitendinosus','spinalis thoracis'))
    RB_=0.275; bl=_fitball(RB_); YH=Y0+0.05; HP=Vector((0,YH,2*RB_+OPT.get('wh_hz',0.15))); PR=0.14
    pl=cyl('whpl',(0,0,0),(0,0,0.03),PR,IRON); hb=cyl('whhb',(0,0,0),(0,0,0.034),0.04,BOLT); C_={}
    def pose(p):
        e=smooth(p); a=R(OPT.get('wh_lo',-16)+(OPT.get('wh_hi',12)-OPT.get('wh_lo',-16))*e)      # torso angle to the horizontal (negative: head down over the ball)
        reset(); rot('pelvis',R(90)-a,'X'); upd(); Hm=(PB['thighL'].head+PB['thighR'].head)/2; P=PB['pelvis'].head.copy(); move('pelvis',P+(HP-Hm)); upd()
        rot('neck',R(-10-10*e),'X')
        for sgn,s in ((1,'L'),(-1,'R')):
            hip=PB['thigh'+s].head.copy(); leg(s,sgn,(sgn*0.13,hip.y+OPT.get('wh_ay',0.55),0.178),(sgn*0.05,0.1,-1.0),(sgn*0.03,0.35,-0.94)); aim('toe'+s,(0,1,0.12))      # legs straight back, on the balls of the feet
        Tc=tf('chest'); R3=Tc.to_3x3(); fw=(R3@Vector((0,-1,0))).normalized(); up=(R3@Vector((0,0,1))).normalized(); xs=(R3@Vector((1,0,0))).normalized()
        c=Tc@Vector((0,-OPT.get('wh_pf',0.26),OPT.get('wh_pz',1.30))); g={}      # plate held flat against the upper chest under the chin
        for sgn,s in ((1,'L'),(-1,'R')): g[s]=arm(s,sgn,c+xs*sgn*(PR+0.004),R3@Vector((sgn*0.8,0.3,-0.6)),-xs*sgn,bar=tuple(up),sq=0.03)      # fists on the rim at the sides
        if 'B' not in C_: C_['B']=Vector((0,HP.y-OPT.get('wh_by',0.11),RB_))      # ball under the hips and stomach
        return dict(c=c,fw=fw,g=g)
    def update(st_,p):
        bl.location=C_['B']; c,fw=st_['c'],st_['fw']; setcyl(pl,c-fw*0.015,c+fw*0.015); setcyl(hb,c-fw*0.017,c+fw*0.017)
    return dict(F=0.0,pose=pose,update=update,cam=tuple(OPT.get('wh_cam',((2.45,Y0-1.45,1.25),(0.0,Y0+0.10,0.55),42))))

@ex
def floor_glute_ham_raise():
    # Floor_Glute-Ham_Raise: kneeling upright on a pad with the ankles held down (a roller here instead of a partner), thighs and torso in a
    # line; lower forward by straightening the knees without bending at the hips, catch yourself with the hands as you reach the floor, push
    # back up and pull with the hamstrings to the start
    OPT.setdefault('pronfix',1)
    activate(('long head of biceps femoris','semitendinosus','semimembranosus'),('gluteus maximus','medial head of gastrocnemius','lateral head of gastrocnemius'))
    YK=Y0+0.15; box('gpad',(0,YK+0.25,0.025),(0.50,0.80,0.05),PAD); C_={}
    rol=cyl('ghroll',(0,0,0),(0,0,0.1),0.045,PAD); posts=[beam('ghpost',(0,0,0),(0,0,1),0.04,STEEL) for _ in (0,1)]
    def pose(p):
        e=smooth(p); th=R(OPT.get('gh_th',62)*e)      # the knees-to-shoulders line tips forward from upright
        reset(); rot('pelvis',th,'X'); rot('neck',R(-6-10*e),'X')
        d=Vector((0,math.sin(th),-math.cos(th)))      # hip -> knee
        for sgn,s in ((1,'L'),(-1,'R')): aim('thigh'+s,d+Vector((0,0,0))); aim('shin'+s,(0,1,-0.03)); aim('foot'+s,(0,0.97,-0.22)); aim('toe'+s,(0,1,-0.03))      # shins flat on the pad, feet pointed back with the tops of the feet down
        upd(); km=(PB['shinL'].head+PB['shinR'].head)/2; P=PB['pelvis'].head.copy(); move('pelvis',P+(Vector((0,YK,0.105))-km)); upd()
        Tc=tf('chest'); R3=Tc.to_3x3(); k=smooth(max(0.0,min(1.0,(e-0.55)/0.45)))      # hands come down to the floor late in the descent
        for sgn,s in ((1,'L'),(-1,'R')):
            sh=PB['upper'+s].head.copy(); rdy=Tc@Vector((sgn*0.20,-0.30,1.18)); fl=Vector((sgn*0.26,sh.y-0.10,0.06))
            w=rdy.lerp(fl,k)
            arm(s,sgn,w,(sgn*1.0,0.4,-0.3),Vector((0,1,0.2)).lerp(Vector((0,0.3,-1)),k).normalized(),grab=False,curl=FLAT); flat_hand(s,Vector((0,-0.3,1)).lerp(Vector((sgn*0.05,-1,-0.05)),k).normalized())      # hands up in front, ready to catch, then palms onto the floor
        if 'R' not in C_: an=(PB['shinL'].tail+PB['shinR'].tail)/2; C_['R']=Vector((0,an.y-0.02,an.z+0.075))      # roller over the backs of the ankles
        return {}
    def update(st_,p):
        c=C_['R']; setcyl(rol,c+Vector((-0.24,0,0)),c+Vector((0.24,0,0)))
        for sx,b in zip((1,-1),posts): setbeam(b,c+Vector((sx*0.285,0,0)),Vector((sx*0.285,c.y,0.0)))      # posts outside the pad and the roller ends
    return dict(F=0.0,pose=pose,update=update,cam=tuple(OPT.get('gh_cam',((2.55,Y0-1.35,1.25),(0.0,Y0-0.05,0.55),42))))

def _plate_neck(face_up):
    """lying on a flat bench with the head and neck off its end, a plate held on the forehead (face up) or the back of the head (face down);
    the neck lowers the head and raises it back (face up: extension -> flexion; face down: flexion -> extension)"""
    OPT.setdefault('pronfix',1)
    if face_up: activate(('sternocleidomastoid',),('longus colli','scalene','rectus abdominis'))
    else: activate(('splenius capitis','semispinalis capitis'),('descending part of&trapezius','splenius cervicis','levator scapulae'))
    BT=0.44; YH=Y0+0.10; flat_bench(YH-0.58 if face_up else YH+0.58,BT,L=1.10); PR=0.115
    pl=cyl('npl',(0,0,0),(0,0,0.025),PR,IRON); hb=cyl('nphb',(0,0,0),(0,0,0.03),0.035,BOLT)
    def pose(p):
        e=smooth(p)
        if face_up:
            supine(BT+0.122,None); P=PB['pelvis'].head.copy(); sm=_shmid(); move('pelvis',P+Vector((0,YH-0.02-sm.y,0)))
            for sgn,s in ((1,'L'),(-1,'R')): hip=PB['thigh'+s].head.copy(); leg(s,sgn,(sgn*0.12,hip.y-0.82,BT+0.075),(0,0,1),(sgn*0.03,-0.30,0.95))      # legs straight along the bench
            nk=R(OPT.get('nu_lo',-38)+(OPT.get('nu_hi',30)-OPT.get('nu_lo',-38))*e)
        else:
            reset(); rot('pelvis',R(90),'X'); P=PB['pelvis'].head.copy(); move('pelvis',(0,YH+0.55,BT+0.115)); upd(); sm=_shmid(); P=PB['pelvis'].head.copy(); move('pelvis',P+Vector((0,YH+0.02-sm.y,0)))
            for sgn,s in ((1,'L'),(-1,'R')): hip=PB['thigh'+s].head.copy(); leg(s,sgn,(sgn*0.10,hip.y+0.80,BT+0.06),(0,0,-1),(0,0.95,-0.30))
            nk=R(OPT.get('nd_lo',40)+(OPT.get('nd_hi',-28)-OPT.get('nd_lo',40))*e)
        rot('neck',nk*0.55,'X'); rot('head',nk*0.45,'X')
        Th=tf('head'); R3=Th.to_3x3(); H0=_rest('head'); H1=_rest('head','tail'); M=(H0+H1)/2
        nrm=(R3@Vector((0,-1,0.15) if face_up else Vector((0,1,-0.1)))).normalized()
        c=Th@(M+(Vector((0,-OPT.get('np_f',0.135),0.035)) if face_up else Vector((0,OPT.get('np_b',0.135),-0.01))))      # plate flat on the forehead / on the back of the head
        xs=(R3@Vector((1,0,0))).normalized(); g={}
        for sgn,s in ((1,'L'),(-1,'R')): g[s]=arm(s,sgn,c+xs*sgn*(PR+0.004),R3@Vector((sgn*0.8,0.0,-0.6)),-xs*sgn,bar=tuple(nrm.cross(xs).normalized()),sq=0.03)      # fists on the rim at both sides hold the plate in place
        return dict(c=c,n=nrm,g=g)
    def update(st_,p):
        c,n=st_['c'],st_['n']; setcyl(pl,c-n*0.0125,c+n*0.0125); setcyl(hb,c-n*0.015,c+n*0.015)
    return dict(F=0.0,pose=pose,update=update,cam=tuple(OPT.get('np_cam',((1.85,Y0-1.10,1.25),(0.0,Y0+0.10,0.55),40))))

@ex
def lying_face_up_plate_neck():
    # Lying_Face_Up_Plate_Neck_Resistance: face up on a flat bench with the shoulders just past its end so the head and neck are free, a plate
    # held on the forehead; lower the head back in a half circle, then raise it until the chin nears the chest
    return _plate_neck(True)

@ex
def lying_face_down_plate_neck():
    # Lying_Face_Down_Plate_Neck_Resistance: face down on a flat bench with the shoulders just past its end, a plate held on the back of the
    # head; lower the head (as if nodding yes), then raise it back up as high as is comfortable
    return _plate_neck(False)

@ex
def side_to_side_chins():
    # Side_To_Side_Chins: wide overhand grip on a pull-up bar, torso leaning back about 30 deg with the chest out; pull up toward the left hand
    # until the bar nearly touches the upper chest, lower, then pull up toward the right hand (cycle: left 0..0.5, right 0.5..1)
    OPT.setdefault('pronfix',1)
    BZ=2.30; _pullbar(BZ); GX=OPT.get('sc_gx',0.40)
    activate(('latissimus dorsi','teres major','rhomboid'),('biceps brachii','brachialis','ascending part of&trapezius','scapular spinal part of deltoid','brachioradialis'))
    def legs():
        for sgn,s in ((1,'L'),(-1,'R')): aim('thigh'+s,(sgn*0.03,-0.30,-1)); aim('shin'+s,(0,0.30,-1)); aim('foot'+s,(0,-0.45,-0.9))
    def pose(p):
        t=p%1.0; side=1 if t<0.5 else -1; q=(t%0.5)/0.5; k=(1-math.cos(2*math.pi*q))/2
        def at(pz):
            reset(); move('pelvis',(side*OPT.get('sc_dx',0.13)*k,Y0+0.06+0.05*k,pz)); rot('pelvis',R(-OPT.get('sc_lean',22)),'X')      # torso leaning back, chest out
            rot('pelvis',R(side*OPT.get('sc_roll',9)*k),(0,1,0)); rot('spine3',R(-6),'X'); rot('neck',R(14),'X'); legs(); return _shmid().z
        _bisect(at,0.6,2.0,BZ-0.56+(0.56-OPT.get('sc_top',0.15))*k); g={}
        for sgn,s in ((1,'L'),(-1,'R')):
            rot('clav'+s,R(-sgn*(16-12*k)),'Y')
            g[s]=arm(s,sgn,(sgn*GX,Y0-0.02,BZ),(sgn*1.0,0.3,-0.5),(0,-1,0),bar=(1,0,0))
        return dict(g=g)
    return dict(F=0.0,pose=pose,update=lambda st_,p:None,cam=tuple(OPT.get('sc_cam',((2.75,Y0-2.55,1.60),(0.0,Y0,1.45),36))))

@ex
def band_good_morning():
    # Band_Good_Morning: standing on one end of a long band with the feet a little apart, hinge forward and loop the other end behind the
    # neck; keeping the legs nearly straight and the back flat, extend the hips to stand almost upright, then hinge back down
    OPT.setdefault('pronfix',1)
    activate(('long head of biceps femoris','semitendinosus','semimembranosus','gluteus maximus'),('adductor magnus','longissimus','iliocostalis','multifidus'),through=ERECT)
    st={k:cyl('bgm'+k,(0,0,0),(0,0,1),0.009,BANDM) for k in ('L','R','L2','R2','L3','R3','n','f')}
    def pose(p):
        e=1.0-smooth(p); reset(); pz=0.83-0.05*e; py=Y0+0.02+0.17*e      # starts hinged forward with the band looped, stands up, hinges back
        rot('pelvis',R(4+66*e),'X'); move('pelvis',(0,py,pz)); rot('neck',R(-8-6*e),'X')
        for sgn,s in ((1,'L'),(-1,'R')): leg(s,sgn,(sgn*0.13,Y0-0.03,0.074),(sgn*0.2,-1,0.05),(sgn*0.12,-0.93,-0.36))
        Tc=tf('chest'); R3=Tc.to_3x3(); g={}; fw=(R3@Vector((0,-1,0))).normalized()
        nk={sgn:Tc@Vector((sgn*OPT.get('bg_nx',0.075),0.065,1.47)) for sgn in (1,-1)}      # band across the back of the neck / upper traps
        sp={sgn:Tc@Vector((sgn*OPT.get('bg_sx',0.13),-0.03,1.515)) for sgn in (1,-1)}      # over the top of each shoulder
        ft={sgn:Vector((sgn*0.07,Y0-0.13,0.012)) for sgn in (1,-1)}      # the band end under the balls of the feet
        fi={}
        for sgn,s in ((1,'L'),(-1,'R')):
            w=Tc@Vector((sgn*OPT.get('bg_hx',0.13),-OPT.get('bg_hy',0.27),OPT.get('bg_hz',1.30))); fi[sgn]=w      # fists hold the band in front of the chest: it runs up in front of the body, then over the shoulders
            g[s]=arm(s,sgn,w,R3@Vector((sgn*1.0,0.2,-0.6)),fw,bar=tuple((sp[sgn]-ft[sgn]).normalized()),sq=0.03)
        return dict(g=g,nk=nk,ft=ft,sp=sp,fi=fi)
    def update(st_,p):
        nk,ft,sp,fi=st_['nk'],st_['ft'],st_['sp'],st_['fi']
        for sgn,s in ((1,'L'),(-1,'R')): setcyl(st[s],ft[sgn],fi[sgn]); setcyl(st[s+'2'],fi[sgn],sp[sgn]); setcyl(st[s+'3'],sp[sgn],nk[sgn])
        setcyl(st['n'],nk[1],nk[-1]); setcyl(st['f'],ft[1],ft[-1])
    return dict(F=0.0,pose=pose,update=update,cam=tuple(OPT.get('bg_cam',((2.75,Y0-1.65,1.40),(0.0,Y0+0.10,0.90),38))))

@ex
def suspended_reverse_crunch():
    # Suspended_Reverse_Crunch: suspension straps with the handles about a foot off the floor; push-up plank facing away from the anchor with the
    # feet in the handles, body straight; draw the knees in to the torso, tilting the pelvis and rounding the spine, return to the plank
    OPT.setdefault('pronfix',1); floor_mat(Y0+0.10)
    activate(('rectus abdominis','iliacus','psoas'),('external oblique','rectus femoris','serratus anterior','triceps brachii'))
    S=Vector((0,Y0-OPT.get('sr_sy',0.30),OPT.get('sr_sz',0.535))); AZ=OPT.get('sr_az',0.36); C_={}; H={s:_trx_handle('srh'+s) for s in 'LR'}
    def pose(p):
        e=smooth(p); ph=R(OPT.get('sr_p0',-2)+(OPT.get('sr_p1',-36)-OPT.get('sr_p0',-2))*e)
        u=Vector((0,-math.cos(ph),math.sin(ph)))      # hips -> shoulders (ph < 0: hips higher)
        reset(); rot('pelvis',math.atan2(-u.y,u.z),'X'); rot('spine2',R(8*e),'X'); rot('spine3',R(6*e),'X'); rot('neck',R(-14),'X'); rot('head',R(-6),'X'); upd(); P=PB['pelvis'].head.copy(); move('pelvis',P+(S-_shmid())); upd()
        hip=(PB['thighL'].head+PB['thighR'].head)/2
        if 'a0' not in C_: Ll=(PB['thighL'].bone.length+PB['shinL'].bone.length)*0.985; C_['a0']=hip.y+math.sqrt(max(0.0,Ll**2-(hip.z-AZ)**2))
        ay=C_['a0']+(S.y+OPT.get('sr_a1',0.50)-C_['a0'])*e
        for sgn,s in ((1,'L'),(-1,'R')): leg(s,sgn,(sgn*0.09,ay,AZ),(sgn*0.05,0.1,-1.0),(sgn*0.02,0.55,-0.83))      # feet hooked in the handles, toes down
        for sgn,s in ((1,'L'),(-1,'R')): _palm(s,sgn,sgn*0.22,S.y-0.01,0.05,(0.5,1.0,0.35),pd=(0,0.6,-0.8))
        hd={}
        for s in 'LR':
            a=PB['foot'+s].head; b=PB['toe'+s].head; hd[s]=a.lerp(b,0.55)+Vector((0,0,-0.035))      # handle cradles the front of the foot
        if 'A' not in C_: C_['A']=Vector((0,ay+OPT.get('sr_ay',0.25),2.45))      # anchor high above, a little behind the feet
        return dict(hd=hd)
    def update(st_,p):
        for sgn,s in ((1,'L'),(-1,'R')): _trx_set(H[s],st_['hd'][s],(1,0,0),C_['A']+Vector((sgn*0.08,0,0)),0.18)
    return dict(F=0.0,pose=pose,update=update,cam=tuple(OPT.get('sr_cam',((2.45,Y0-1.65,1.35),(0.0,Y0+0.30,0.55),44))))

@ex
def suspended_fallout():
    # Suspended_Fallout: suspension handles below waist height, leaning into the straps in an incline push-up position on straight arms; keeping
    # the arms straight and the body rigid, lean further forward lowering the body while the arms rise up and overhead, then pull back
    OPT.setdefault('pronfix',1); floor_mat(Y0+0.30)
    activate(('rectus abdominis','external oblique'),('latissimus dorsi','clavicular part of&deltoid','serratus anterior','long head of triceps brachii','pectoralis major'))
    body=_pu_body(Y0+0.78); C_={}; H={s:_trx_handle('sfh'+s) for s in 'LR'}
    def pose(p):
        e=smooth(p); be=R(OPT.get('sf_b0',38)+(OPT.get('sf_b1',58)-OPT.get('sf_b0',38))*e); body(be); upd()
        Tc=tf('chest'); R3=Tc.to_3x3(); up=(R3@Vector((0,0,1))).normalized(); nf=(R3@Vector((0,-1,0))).normalized()
        a=R(OPT.get('sf_a0',95)-(OPT.get('sf_a0',95)-OPT.get('sf_a1',172))*e); g={}      # arm angle from the torso axis toward the head: about square at the start, nearly overhead at the end
        for sgn,s in ((1,'L'),(-1,'R')):
            sh=PB['upper'+s].head.copy(); d=(up*math.cos(math.pi-a)+nf*math.sin(math.pi-a)).normalized(); w=sh+d*OPT.get('sf_L',0.58)+Vector((sgn*0.02,0,0))
            g[s]=arm(s,sgn,w,(sgn*1.0,0.3,0.0),-d.cross(Vector((1,0,0))).normalized(),bar=(1,0,0),sq=0.03,via=tuple(nf))
        if 'A' not in C_: C_['A']=Vector((0,Y0-OPT.get('sf_af',1.45),2.50))      # anchor high in front
        return dict(g=g)
    def update(st_,p):
        for sgn,s in ((1,'L'),(-1,'R')): _trx_set(H[s],st_['g'][s],KA[s],C_['A']+Vector((sgn*0.10,0,0)),0.14)
    return dict(F=0.0,pose=pose,update=update,cam=tuple(OPT.get('sf_cam',((2.55,Y0-1.75,1.35),(0.0,Y0+0.05,0.75),42))))

@ex
def suspended_split_squat():
    # Suspended_Split_Squat: suspension handles about 50-75 cm off the floor, facing away from the anchor with the rear foot in a handle behind,
    # chest up, front knee slightly bent; lower by bending the front knee and hip, weight on the front heel, drive back up
    activate(('rectus femoris','vastus','gluteus maximus'),('adductor magnus','gluteus medius','long head of biceps femoris','semitendinosus','soleus'),through=ERECT)
    H={'R':_trx_handle('sshR')}; C_={}
    def pose(p):
        e=smooth(p); reset(); pz=OPT.get('ss2_z0',0.74)-OPT.get('ss2_dz',0.26)*e; move('pelvis',(0,Y0+0.08+0.04*e,pz)); spine(4+8*e); rot('neck',R(-5-5*e),'X')
        leg('L',1,(0.11,Y0-OPT.get('ss2_fy',0.36),0.075),(0.1,-1,0.2),(0.06,-0.93,-0.36))      # front foot flat, weight on the heel
        ry=Y0+OPT.get('ss2_ry',0.62); rz=OPT.get('ss2_rz',0.50)-OPT.get('ss2_rd',0.10)*e      # rear foot in the handle swings down and back a little
        leg('R',-1,(-0.11,ry+0.04*e,rz),(0,-0.5,-1),(0,0.80,-0.60)); aim('toeR',(0,0.95,-0.30))      # instep in the cradle, toes pointing down and back
        for sgn,s in ((1,'L'),(-1,'R')): _waist_hand(s,sgn)      # hands on the hips
        a=PB['footR'].head; b=PB['toeR'].head; n=(b-a).cross(Vector((1,0,0))).normalized()
        if n.z<0: n=-n
        hd=a.lerp(b,0.45)+n*0.035      # handle over the top of the foot (the instep hooks under it from below)
        if 'A' not in C_: C_['A']=Vector((-0.11,ry+OPT.get('ss2_ay',0.45),2.40))
        return dict(hd=hd)
    def update(st_,p): _trx_set(H['R'],st_['hd'],(1,0,0),C_['A'],0.16)
    return dict(F=0.0,pose=pose,update=update,cam=tuple(OPT.get('ss2_cam',((2.85,Y0-1.25,1.30),(0.0,Y0+0.15,0.80),36))))
