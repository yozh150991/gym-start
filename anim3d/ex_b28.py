# ex_b28.py — batch 28 (exec'd by ex_an.py after ex_b27.py; shares its globals)
# World: body faces -Y in rest; Y0/ZH = hip-root y/z. Rules: RULES.md. Comments only at the END of a line (RULES: comment swallow).

def _bench_rack(YH):
    for sx in (1,-1):
        box('upr',(sx*0.56,YH+0.72,0.62),(0.06,0.06,1.24),STEEL); box('hook',(sx*0.56,YH+0.665,1.02),(0.07,0.06,0.05),STEEL); box('hk2',(sx*0.56,YH+0.64,1.05),(0.07,0.02,0.06),STEEL)
        box('ubase',(sx*0.56,YH+0.72,0.025),(0.12,0.55,0.05),STEEL)

@ex
def neck_press():
    # Neck_Press (= Barbell_Guillotine_Bench_Press): flat bench, medium grip; the bar comes straight down over the neck instead of the
    # chest, elbows flared out to the sides, stopping just short of the neck; press back up to locked arms
    activate(('clavicular head of pectoralis major','sternocostal head of pectoralis major'),('clavicular part of&deltoid','triceps brachii','anconeus'))
    BT=0.44; PZ=BT+0.122; YH=Y0; flat_bench(YH+0.30,BT); bb=barbell(); _bench_rack(YH)
    def pose(p):
        supine(PZ,YH); rot('neck',R(4),'X'); feet_floor(YH); e=smooth(p)
        shL,shR=shoulders(); sy=(shL.y+shR.y)/2; sz=(shL.z+shR.z)/2; z0=OPT.get('np_z',0.13); z1=OPT.get('np_top',0.51)
        c=Vector((0,sy+OPT.get('np_y',0.075),sz+z0+(z1-z0)*e)); g={}      # p=0: bar just over the throat
        for sgn,s in ((1,'L'),(-1,'R')):
            g[s]=arm(s,sgn,c+Vector((sgn*OPT.get('np_w',0.40),0,0)),(sgn*1.0,0.05,-0.40+0.25*e),(0,-1,0.15),sq=0.05,bar=(1,0,0))      # elbows straight out to the sides
        return dict(g=g)
    return dict(F=0.0,pose=pose,update=upd_bar(bb),cam=((2.45,YH-1.20,1.70),(0.0,YH+0.28,0.62),46))

@ex
def one_leg_bb_squat():
    # One_Leg_Barbell_Squat: barbell on the upper back, standing in front of a flat bench with one instep on it behind; squat on the
    # front leg until its thigh is about parallel, drive back up (free-bar version of smith_split_squat)
    OPT.setdefault("devmax",50)
    BT=0.44; bench_x(0,Y0+OPT.get('ss_by',0.73),BT,0.90,0.30)
    activate(('rectus femoris','vastus','gluteus maximus'),('adductor magnus','gluteus medius','long head of biceps femoris','semitendinosus','soleus'),through=ERECT)
    bb=barbell()
    def pose(p):
        e=smooth(p); reset(); pz=OPT.get('ss_z0',0.70)-OPT.get('ss_dz',0.24)*e; move('pelvis',(0,Y0+0.08+0.03*e,pz)); spine(4+8*e); rot('neck',R(-4-5*e),'X')
        leg('L',1,(0.11,Y0-OPT.get('ss_fy',0.32),0.068),(0.1,-1,0.2),(0.06,-0.93,-0.36))
        leg('R',-1,(-0.11,Y0+OPT.get('ss_ry',0.565),BT+OPT.get('ss_rz',0.058)),(0,-0.5,-1),(0,0.96,-0.22)); aim('toeR',(0,0.97,-0.15))
        Tc=tf('chest'); c=Tc@Vector((0,0.045,1.395)); ax=(Tc.to_3x3()@Vector((1,0,0))).normalized()
        return dict(g=_bar_back_arms(Tc,c,ax),c=c,ax=ax)
    def update(st_,p): place(bb,st_['c'],st_['ax'])
    return dict(F=0.0,pose=pose,update=update,cam=((2.85,Y0-1.25,1.30),(0.0,Y0+0.12,0.80),34))

@ex
def smith_one_arm_upright_row():
    # Smith_Machine_One-Arm_Upright_Row: Smith bar at the thighs, one hand on it in a wide overhand grip, the free hand on the waist;
    # pull the bar straight up the rails, elbow leading out, until the upper arm is level with the floor, lower back
    OPT.setdefault('pronfix',1)
    activate(('acromial part of&deltoid','descending part of&trapezius'),('clavicular part of&deltoid','biceps brachii','brachialis','supraspinatus'))
    bb=barbell(); sl={sx:box('slide',(0,0,0),(0.07,0.09,0.12),STEEL) for sx in (1,-1)}; st0={}
    def pose(p):
        e=smooth(p); reset(); stand_legs(wx=0.15); spine(3); sh=PB['upperL'].head.copy()
        if 'cy' not in st0: st0['cy']=sh.y-OPT.get('ou_y',0.19); _smith_frame(st0['cy'])
        lo=Vector((OPT.get('ou_x',0.27),st0['cy'],sh.z-OPT.get('ou_lz',0.55))); hi=Vector((OPT.get('ou_hx',0.29),st0['cy'],sh.z-OPT.get('ou_hz',0.17)))
        g={'L':arm('L',1,lo.lerp(hi,e),(1.0,0.20,0.15),(0,1,0),bar=(1,0,0))}      # working arm on the camera side
        _waist_hand('R',-1)
        return dict(g=g)
    def update(st_,p):
        gl=st_['g']['L']; c=Vector((0,gl.y,gl.z)); place(bb,c,Vector((1,0,0)))
        for sx in (1,-1): sl[sx].location=(sx*0.66,c.y,c.z)
    return dict(F=0.0,pose=pose,update=update,cam=((2.25,Y0-2.65,1.45),(0.0,Y0,0.95),38))

@ex
def close_grip_pushup_db():
    # Close-Grip_Push-Up_off_of_a_Dumbbell: hands side by side on top of an upright dumbbell under the chest, body rigid on the toes,
    # elbows kept in; lower the chest toward the dumbbell, press back up
    OPT.setdefault('pronfix',1); floor_mat(Y0+0.10)
    activate(('triceps brachii',),('pectoralis major','anconeus','clavicular part of&deltoid','rectus abdominis'))
    HL=0.06; HW=0.065; TOP=2*(HL+HW); db=dumbbell(OPT.get('cd_r',0.085),HL,HW); HX=OPT.get('cd_x',0.062); HY=Y0-0.20; C_={}
    lu,lf=_arm_len(); pole=tuple(OPT.get('cd_pole',(0.25,1.0,0.30)))
    def body(beta,TY):
        reset(); rot('pelvis',beta,'X'); move('pelvis',(0,Y0,ZH)); rot('neck',R(-14),'X'); rot('head',R(-6),'X')
        for sgn,s in ((1,'L'),(-1,'R')): aim('thigh'+s,PB['thigh'+s].tail-PB['thigh'+s].head); aim('foot'+s,(0,-0.30,-0.95)); aim('toe'+s,(0,-1,0.15))
        upd(); toe=(PB['toeL'].tail+PB['toeR'].tail)/2; P=PB['pelvis'].head.copy(); move('pelvis',P+Vector((0,TY-toe.y,OPT.get('cd_tz',0.046)-toe.z)))      # toe-tip bone 4.6 cm up: at 1.2 cm (the push-up value) the toes sank 3.4 cm into the floor
        return PB['upperL'].head.copy()
    W0=lambda: Vector((HX,HY,C_.get('wz',TOP+0.03)))
    def solve(e_,TY):
        c=_chord(lu,lf,OPT.get('cd_f0',8)+(OPT.get('cd_f1',84)-OPT.get('cd_f0',8))*e_)
        _bisect(lambda b: (body(b,TY)-W0()).length,R(10),R(85),c)
    def hands():
        W=None
        for sgn,s in ((1,'L'),(-1,'R')):
            W=_flat_palm(s,sgn,Vector((sgn*HX,HY,TOP+0.03)),Vector((-sgn*0.05,-1,0)).normalized(),Vector((0,0,-1)),lambda q: q.z-TOP-OPT.get('cd_lift',0.004),(sgn*pole[0],pole[1],pole[2]),(0,1,0),bar=(1,0,0))
        return W.z
    def pose(p):
        e=smooth(p)
        if 'TY' not in C_:
            place(db,Vector((0,HY-OPT.get('cd_dy',0.06),TOP/2)),(0,0,1))      # dumbbell stands on one head, palms on the top head
            C_['TY']=Y0+0.95; solve(0.5,C_['TY']); C_['wz']=hands()
            def perp(TY):
                solve(0.0,TY); sh=PB['upperL'].head; toe=(PB['toeL'].tail+PB['toeR'].tail)/2; return (sh-W0()).normalized().dot((sh-toe).normalized())
            C_['TY']=_bis(perp,Y0+0.4,Y0+1.8,OPT.get('cd_perp',0.12),n=16)      # hands a little toward the feet from under the shoulders (under the lower chest)
        solve(e,C_['TY']); hands()
        return {}
    return dict(F=0.0,pose=pose,update=lambda st_,p:None,cam=((2.60,Y0-1.30,1.15),(0.0,Y0+0.40,0.38),42))

def _ez_bar():
    bb=barbell(0.12,0.62,1)
    for o in list(bb.children):      # EZ bar: the straight middle is replaced by angled grip sections
        if o.name.startswith('bar'): bpy.data.objects.remove(o,do_unlink=True)
    ez={k:cyl('ez'+k,(0,0,0),(0,0,0.1),RB,KNURL) for k in ('gL','gR','mid','oL','oR')}
    def update(st_,p):
        g=st_['g']; c=(g['L']+g['R'])/2; ax=(g['L']-g['R']).normalized(); place(bb,c,ax); ends={}
        for sgn,s in ((1,'L'),(-1,'R')):
            k=KA[s] if KA[s].dot(ax*sgn)>0 else -KA[s]; a=g[s]-k*0.095; b=g[s]+k*0.075
            setcyl(ez['g'+s],a,b); setcyl(ez['o'+s],b,c+ax*sgn*0.62*0.86); ends[s]=a
        setcyl(ez['mid'],ends['L'],ends['R'])
    return update

@ex
def lying_cg_tri_press_to_chin():
    # Lying_Close-Grip_Barbell_Triceps_Press_To_Chin: on a flat bench, EZ bar on the inner handles over the chest with the arms about
    # perpendicular to the torso; only the forearms move: lower the bar in an arc until it lightly touches the chin, press back up
    OPT.setdefault('pronfix',1)
    BT=0.44; PZ=BT+0.122; YH=Y0; flat_bench(YH+0.30,BT)
    activate(('long head of triceps brachii','lateral head of triceps brachii','medial head of triceps brachii'),('anconeus',))
    update=_ez_bar(); EZD=math.radians(OPT.get('ezd',-28))
    def pose(p):
        e=smooth(p); supine(PZ,YH); rot('neck',R(OPT.get('tc_neck',4)),'X'); feet_floor(YH); g={}
        th=R(OPT.get('tc_min',18)+(OPT.get('tc_rng',131)-OPT.get('tc_min',18))*(1-e)); A=R(OPT.get('tc_a',38)+(OPT.get('tc_at',26)-OPT.get('tc_a',38))*e)      # p=0: bar at the chin; upper arms lean A toward the feet (this model's long forearms: with vertical upper arms the bar lands on the nose); top keeps 18 deg at the elbow (near straight the elbow wandered: user saw a jerk at the end of the extension)
        for sgn,s in ((1,'L'),(-1,'R')):
            sh=PB['upper'+s].head.copy(); u=Vector((0,-math.sin(A),math.cos(A))); E_=sh+u*PB['upper'+s].bone.length+Vector((-sgn*0.03,0,0))
            ph=-A+th; f=Vector((0,math.sin(ph),math.cos(ph)))
            lf_=(PB['fore3'+s].bone.tail_local-PB['fore1'+s].bone.head_local).length
            mid_=(sh+E_+f*lf_)/2; bx=Matrix.Rotation(sgn*EZD,3,f)@Vector((1,0,0))
            g[s]=arm(s,sgn,E_+f*(lf_+0.075)+Vector((-sgn*0.03,0,0)),E_-mid_,-f.cross(bx),sq=0.0,bar=bx,curl=CURL_RING)
        if OPT.get('tcdbg'): print('TC p %.2f'%p,'bar',tuple(round(v,3) for v in (g['L']+g['R'])/2),'E',tuple(round(v,3) for v in E_),'sh',tuple(round(v,3) for v in sh),'neck',tuple(round(v,3) for v in PB['neck'].head),tuple(round(v,3) for v in PB['neck'].tail),'headtail',tuple(round(v,3) for v in PB['head'].tail),'elbowL',tuple(round(v,3) for v in PB['fore1L'].head))
        return dict(g=g)
    return dict(F=0.0,pose=pose,update=update,cam=((2.45,YH-1.05,1.60),(0.0,YH+0.40,0.75),44))

@ex
def incline_bench_pull():
    # Incline_Bench_Pull: chest on a ~30 deg incline bench, dumbbells hanging straight down in an overhand grip, elbows flared; raise the
    # upper arms out to the sides with the forearms hanging (a reverse bench press) until arms and torso form a T, lower back
    OPT.setdefault('pronfix',1)
    activate(('rhomboid','transverse part of&trapezius','scapular spinal part of deltoid'),('latissimus dorsi','teres major','infraspinatus','teres minor','ascending part of&trapezius','acromial part of&deltoid'))
    dbs={s:dumbbell(0.05,0.06,0.07) for s in 'LR'}; built={}
    def pose(p):
        e=smooth(p); _prone_incline(built,TH=R(OPT.get('ib_th',56))); g={}; lu,lf=_arm_len(); ZU=Vector((0,0,1))
        ph=R(OPT.get('ib_a0',6)+OPT.get('ib_rng',82)*e)
        for sgn,s in ((1,'L'),(-1,'R')):
            _clav(s,sgn,OPT.get('ib_ret',14)*e,0)      # blades come together at the top
            sh=PB['upper'+s].head.copy(); E_=sh+Vector((sgn*math.sin(ph),0,-math.cos(ph)))*lu
            g[s]=_pin_arm(s,sgn,E_,-ZU,lf,Vector((0,1,0)),sq=0.04,bend=Vector((-sgn,0,0)),bar=(1,0,0))      # forearm keeps hanging straight down
        return dict(g=g)
    return dict(F=0.0,pose=pose,update=upd_db(dbs),cam=tuple(OPT.get('ib_cam',((2.25,Y0-1.95,1.45),(0.0,Y0+0.05,0.70),40))))

@ex
def lying_cambered_bb_row():
    # Lying_Cambered_Barbell_Row: face down on a high flat bench, a cambered bar (middle bent down) underneath in a wide overhand grip;
    # row it up to the chest with the elbows close to the body, the bend lets the bar rise past the bench; lower back
    OPT.setdefault('pronfix',1)
    activate(('latissimus dorsi','rhomboid','transverse part of&trapezius','teres major'),('biceps brachii','brachialis','scapular spinal part of deltoid','ascending part of&trapezius','brachioradialis'))
    BT=OPT.get('cr_bt',0.82); PZ=BT+0.115; YH=Y0; built={}; D=OPT.get('cr_d',0.22); W=OPT.get('cr_w',0.30)
    seg={k:cyl('cb'+k,(0,0,0),(0,0,0.1),RB,KNURL) for k in ('gL','gR','dL','dR','mid')}
    sv={s:cyl('cbs'+s,(0,0,0),(0,0,0.1),0.025,STEEL) for s in 'LR'}; pl={s:cyl('cbp'+s,(0,0,0),(0,0,0.1),0.16,IRON) for s in 'LR'}
    def pose(p):
        e=smooth(p); reset(); rot('pelvis',R(90),'X'); move('pelvis',(0,YH,PZ)); rot('neck',R(OPT.get('cr_neck',-24)),'X'); g={}
        for sgn,s in ((1,'L'),(-1,'R')):
            hip=PB['thigh'+s].head.copy(); leg(s,sgn,(sgn*0.10,hip.y+0.75,BT+0.06),(0,0,-1),(0,0.95,-0.30))      # legs straight along the bench
        sm=_shmid()
        if 'b' not in built:
            y0=sm.y-OPT.get('cr_head',0.18); y1=sm.y+1.20; L=y1-y0; yc=(y0+y1)/2; built['b']=sm.copy()
            box('pad',(0,yc,BT-0.04),(0.29,L,0.08),PAD); box('frame',(0,yc,BT-0.10),(0.07,L-0.1,0.05),STEEL)
            for y in (y0+0.05,y1-0.05): box('leg',(0,y,(BT-0.12)/2),(0.06,0.06,BT-0.12),STEEL); box('foot',(0,y,0.025),(0.50,0.06,0.05),STEEL)      # legs at the very ends: the bar works under the chest
        for sgn,s in ((1,'L'),(-1,'R')):
            sh=PB['upper'+s].head.copy(); lo=Vector((sgn*W,sh.y,sh.z-OPT.get('cr_lz',0.56))); hi=Vector((sgn*W,sh.y+OPT.get('cr_hy',0.11),BT+OPT.get('cr_hz',-0.01)))
            g[s]=arm(s,sgn,lo.lerp(hi,e),(sgn*0.35,0.45,1.0),(0,1,0),sq=0.04,bar=(1,0,0))
        return dict(g=g)
    def update(st_,p):
        g=st_['g']; c=(g['L']+g['R'])/2; ax=(g['L']-g['R']).normalized(); hw=(g['L']-g['R']).length/2
        dn=Vector((0,0,-1)); dn=(dn-dn.dot(ax)*ax).normalized(); bot={}
        for sgn,s in ((1,'L'),(-1,'R')):
            a=c+ax*sgn*(hw-0.065); b=c+ax*sgn*(hw+0.10); q=c+ax*sgn*(hw-0.165)+dn*D; bot[s]=q
            setcyl(seg['g'+s],a,b); setcyl(seg['d'+s],a,q); setcyl(sv[s],b,c+ax*sgn*(hw+0.36)); setcyl(pl[s],c+ax*sgn*(hw+0.17),c+ax*sgn*(hw+0.21))
        setcyl(seg['mid'],bot['L'],bot['R'])
    return dict(F=0.0,pose=pose,update=update,cam=tuple(OPT.get('cr_cam',((2.55,YH-1.45,1.30),(0.0,YH-0.15,0.60),42))))

@ex
def seated_cg_conc_bb_curl():
    # Seated_Close-Grip_Concentration_Barbell_Curl: sitting on a flat bench, legs spread, the backs of both upper arms braced on the
    # inner thighs near the knees, barbell in a close underhand grip hanging between the legs; curl it up toward shoulder level with the
    # upper arms still, lower back
    OPT.setdefault('pronfix',1)
    BT=OPT.get('sc_bt',0.40); YH=Y0; bench_x(0,YH+0.12,BT,1.00,0.30)
    activate(('biceps brachii','brachialis'),('brachioradialis','flexor carpi'))
    bb=barbell(0.11,OPT.get('sc_bh',0.60),1)
    def legs():
        for sgn,s in ((1,'L'),(-1,'R')): leg(s,sgn,(sgn*OPT.get('sc_fx',0.36),YH-OPT.get('sc_fy',0.24),0.068),(sgn*0.45,-0.4,1),(sgn*0.30,-0.90,-0.36))
    def elbow(s,sgn):
        q=PB['thigh'+s].head.lerp(PB['shin'+s].head,OPT.get('sc_t',0.72)); return q+Vector((-sgn*OPT.get('sc_in',0.115),0.0,OPT.get('sc_up',0.06)))
    def at(lean):
        reset(); move('pelvis',(0,YH+0.06,BT+0.12)); spine(lean); rot('neck',R(OPT.get('sc_neck',-18)),'X'); legs()
        return (PB['upperL'].head-elbow('L',1)).length
    def pose(p):
        e=smooth(p); Lu=PB['upperL'].bone.length; lo,hi=10.0,OPT.get('sc_lmax',80.0)
        for _ in range(22):      # lean until the shoulders sit one upper-arm length above the braced elbows
            m=(lo+hi)/2
            if at(m)>Lu: lo=m
            else: hi=m
        at((lo+hi)/2); g={}; lu,lf=_arm_len(); th=R(OPT.get('sc_t0',20)+OPT.get('sc_rng',70)*e); XH=OPT.get('sc_x',0.10); be=R(OPT.get('sc_b',14))
        d=Vector((0,-math.sin(be),-math.cos(be))); w=Vector((0,-math.cos(be),math.sin(be)))
        for sgn,s in ((1,'L'),(-1,'R')):
            E_=elbow(s,sgn); a=max(-0.9,min(0.9,(sgn*XH-E_.x)/(lf+0.062)))      # constant inward slope: the hands keep their spacing on the bar
            f=Vector((a,0,0))+(d*math.cos(th)+w*math.sin(th))*math.sqrt(1-a*a); pd=w*math.cos(th)-d*math.sin(th)
            g[s]=_pin_arm(s,sgn,E_,f,lf,pd,sq=0.04,bar=(1,0,0))
        return dict(g=g)
    return dict(F=0.0,pose=pose,update=upd_bar(bb),cam=tuple(OPT.get('sc_cam',((2.25,YH-2.25,1.25),(0.0,YH-0.20,0.62),40))))

@ex
def smith_reverse_calf_raise():
    # Smith_Machine_Reverse_Calf_Raises: Smith bar on the upper back (for balance), heels on a raised platform with the balls of the feet
    # off its front edge, knees slightly bent and still; pull the toes up as high as possible (front of the shins works), lower them below
    # the platform level
    OPT.setdefault("devmax",50)
    SZ=0.10; H=Vector((0,Y0-0.04,SZ)); HD=OPT.get('rc_hd',0.013); HU=OPT.get('rc_hu',0.078)
    box('step',(0,H.y+0.11,SZ/2),(0.60,0.28,SZ),GREY,None,0.01)      # front edge just ahead of the heel contact
    activate(('tibialis anterior',),('extensor digitorum longus','extensor hallucis longus'))
    bb=barbell(0.20,1.05,1); sl={sx:box('slide',(0,0,0),(0.07,0.09,0.12),STEEL) for sx in (1,-1)}; st0={}
    def fr(a): return Vector((0,-math.cos(a),-math.sin(a))),Vector((0,-math.sin(a),math.cos(a)))
    def pose(p):
        e=smooth(p); reset(); a=R(OPT.get('rc_a0',40)-OPT.get('rc_rng',44)*e); d,u=fr(a); d0,u0=fr(R(21))      # 21 deg = foot flat
        ank=H+d*HD+u*HU; ank0=H+d0*HD+u0*HU      # the heel stays put, the ankle swings round it
        move('pelvis',(0,ank0.y+0.03,ank0.z+OPT.get('rc_pz',0.735)))
        for sgn,s in ((1,'L'),(-1,'R')):
            leg(s,sgn,(sgn*0.13,ank.y,ank.z),(sgn*0.2,-1,0.1),(sgn*0.08,d.y,d.z)); b=a-R(21); aim('toe'+s,(sgn*0.05,-math.cos(b),-math.sin(b)))
        Tc=tf('chest'); c=Tc@Vector((0,0.045,1.395)); g={}; ax=(Tc.to_3x3()@Vector((1,0,0))).normalized()
        if 'cy' not in st0: st0['cy']=c.y; _smith_frame(c.y)
        for sgn,s in ((1,'L'),(-1,'R')):
            rot('clav'+s,R(sgn*-10),'Z'); g[s]=arm(s,sgn,c+ax*sgn*0.42,Tc.to_3x3()@Vector((sgn*0.6,0.5,-1.0)),Tc.to_3x3()@Vector((0,-1,0.6)),sq=0.0,bar=ax,curl=CURL_RING,roll=OPT.get('sqroll',-35))
        return dict(g=g,c=c,ax=ax)
    def update(st_,p):
        place(bb,st_['c'],st_['ax'])
        for sx in (1,-1): sl[sx].location=(sx*0.66,st_['c'].y,st_['c'].z)
    return dict(F=0.0,pose=pose,update=update,cam=tuple(OPT.get('rc_cam',((2.55,Y0-2.05,1.20),(0.0,Y0-0.04,0.78),38))))

BF_TWK=((0.0,145),(0.375,142),(0.5,120),(0.625,100),(0.75,82),(0.875,65),(1.0,60))      # forearm twist along the Bradford path (q: 0 front, 1 behind), each key the angle that keeps the knuckles along the bar (kadbg scan)
def _bf_tw(q):
    if OPT.get('bf_tw') is not None: return R(OPT['bf_tw'])
    for (q0,a0),(q1,a1) in zip(BF_TWK,BF_TWK[1:]):
        if q<=q1: return R(a0+(a1-a0)*(q-q0)/max(1e-6,q1-q0))
    return R(BF_TWK[-1][1])

@ex
def standing_bradford_press():
    # Standing_Bradford_Press: barbell racked on the front of the shoulders, shoulder-width overhand grip; press it just over the head
    # (elbows not locked) and lower it behind the head to about a right angle at the elbows, press it back over and lower it to the
    # front; alternate (cycle: p=0 front, p=0.5 behind)
    OPT.setdefault('pronfix',1); OPT.setdefault('supmax',60); OPT.setdefault('hinge',1)      # forearm twist scheduled along the path (_bf_tw; a fixed 110 left the bar 41 deg across the palms) with the humerus rolling (free: 138 front -> -27 behind, a visible spin); behind the head the twist sits near -30: the IK flipped +360 and left the fists 11 cm off the bar (same as the behind-neck press)
    activate(('clavicular part of&deltoid','acromial part of&deltoid'),('triceps brachii','descending part of&trapezius','serratus anterior','supraspinatus'))
    bb=barbell(0.20,1.0,1)
    def pose(p):
        reset(); stand_legs(wx=0.15); sm=_shmid(); q=2*p if p<=0.5 else 2-2*p; t=smooth(q); g={}
        P0=Vector((0,sm.y-0.17,sm.z+0.10)); P1=Vector((0,sm.y-0.19,sm.z+OPT.get('bf_p1',0.42))); P2=Vector((0,sm.y+0.12,sm.z+OPT.get('bf_p2',0.60))); P3=Vector((0,sm.y+OPT.get('bf_y',0.10),sm.z+OPT.get('bf_z',0.18)))
        c=P0*(1-t)**3+P1*3*t*(1-t)**2+P2*3*t*t*(1-t)+P3*t**3      # up in front of the face, over the head, down behind it
        k=smooth(min(1.0,max(0.0,(t-0.30)/0.40))); rot('neck',R(-8+22*k),'X')      # head back while the bar passes the face, forward while it is behind
        for sgn,s in ((1,'L'),(-1,'R')):
            g[s]=arm(s,sgn,c+Vector((sgn*OPT.get('bf_w',0.29),0,0)),Vector((sgn*0.45,-1.0,-0.7)).lerp(Vector((sgn*1.0,0.3,-0.7)),t),(0,-1,0.25),bar=(1,0,0),tw=_bf_tw(q))
        return dict(g=g)
    return dict(F=0.0,pose=pose,update=upd_bar(bb),cam=tuple(OPT.get('bf_cam',((2.45,Y0-2.05,1.50),(0.0,Y0,1.02),42))))
