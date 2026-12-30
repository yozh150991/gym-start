# ======================= batch 45 (2026-12-21)
def _rest(b,attr='head'):
    """rest (standing) position of a bone end, in the coordinates tf(...) maps from"""
    bb=PB[b].bone; return (bb.head_local if attr=='head' else bb.tail_local).copy()

@ex
def cocoons():
    # Cocoons: lying on the back, legs straight, arms stretched overhead; tuck the knees to the chest lifting the glutes off the floor while
    # curling the spine and swinging the arms over the head toward the knees, pause, return
    OPT.setdefault('pronfix',1); YH=Y0; PZ=0.142; floor_mat(YH+0.15,2.30)
    activate(('rectus abdominis',),('external oblique','internal oblique','iliacus','psoas','rectus femoris'))
    def pose(p):
        e=smooth(p); supine(PZ,YH); rot('neck',R(4+14*e),'X')
        upd(); piv=PB['spine2'].head.copy(); c=-R(OPT.get('co_roll',26))*e      # hips roll up about the mid-back
        PB['pelvis'].matrix=Matrix.Translation(piv)@Matrix.Rotation(c,4,'X')@Matrix.Translation(-piv)@PB['pelvis'].matrix; upd(); rot('spine2',-c,'X')
        for b,k in (('spine2',8),('spine3',12),('chest',10)): rot(b,R(k*e),'X')      # upper back curls up
        for sgn,s in ((1,'L'),(-1,'R')):
            td=Vector((sgn*0.03,-1,0.02)).lerp(Vector((sgn*0.07,OPT.get('co_ty',0.18),0.98)),e).normalized(); aim('thigh'+s,td)
            sd=Vector((sgn*0.01,-1,0.02)).lerp(Vector((0,-0.80,-0.60)),e).normalized(); aim('shin'+s,sd)
            an=Vector((0,sd.z,-sd.y)); aim('foot'+s,(an*0.8+sd*0.5).normalized())
        Tc=tf('chest'); Rc=Tc.to_3x3(); th=R(OPT.get('co_a0',4)+OPT.get('co_a1',100)*e)      # arm angle from overhead (0) through pointing up to toward the knees
        for sgn,s in ((1,'L'),(-1,'R')):
            sh=_rest('upper'+s); d=Vector((0,-math.sin(th),math.cos(th)))
            w=Tc@(sh+d*OPT.get('co_L',0.56)+Vector((sgn*OPT.get('co_wx',0.10),0,0)))
            arm(s,sgn,w,Rc@Vector((sgn*1.0,0.2,0.0)),Rc@Vector((0,-math.cos(th),-math.sin(th))),grab=False,curl=FLAT,via=Rc@Vector((0,-1,0)),roll=OPT.get('co_roll2',180))
            flat_hand(s,Rc@d)
        if e>0.02:
            mz=float(_skin_co()[:,2].min()); P=PB['pelvis'].head.copy()
            if mz>0.004: move('pelvis',P-Vector((0,0,mz-0.004)))      # the rounded back rolls on the mat: drop the body back onto it (it floated 4 cm)
        return {}
    return dict(F=0.0,pose=pose,update=lambda st_,p:None,cam=tuple(OPT.get('co_cam',((2.45,YH-1.30,1.25),(0.0,YH+0.15,0.35),42))))

@ex
def body_up():
    # Body-Up: forearm plank on the toes, forearms shoulder width apart; press the palms into the floor and straighten the elbows to lift the
    # body, torso rigid; lower back onto the forearms under control
    OPT.setdefault('pronfix',1); floor_mat(Y0+0.10)
    activate(('triceps brachii','anconeus'),('rectus abdominis','external oblique','serratus anterior','flexor carpi','clavicular part of&deltoid'))
    body=_pu_body(Y0+0.62); C_={}; lo=OPT.get('bu_lo',0.325); hi=OPT.get('bu_hi',0.47)
    def pose(p):
        e=smooth(p)
        if 'HY' not in C_: _bisect(body,R(45),R(89),lo); C_['HY']=_shmid().y-OPT.get('bu_fw',0.25)      # palms a forearm length ahead of the shoulders
        _bisect(body,R(45),R(89),lo+(hi-lo)*e)
        for sgn,s in ((1,'L'),(-1,'R')): _palm(s,sgn,sgn*OPT.get('bu_x',0.15),C_['HY'],-0.02,(0.2,1.0,-1.0),pd=(0,0.6,-0.8))      # palms stay put, the elbows lift off the floor; pd down-back keeps the palm-down side (with (0,1,0) the forearm spun 7 -> 172)
        return {}
    return dict(F=0.0,pose=pose,update=lambda st_,p:None,cam=tuple(OPT.get('bu_cam',((2.35,Y0-2.05,1.10),(0.0,Y0+0.10,0.28),46))))

@ex
def alternating_renegade_row():
    # Alternating_Renegade_Row: push-up position on the toes with the feet wide, hands on the handles of two kettlebells shoulder width apart;
    # press one bell into the floor and row the other to the side retracting the shoulder blade, lower it, row the other (cycle: left 0..0.5)
    OPT.setdefault('pronfix',1); floor_mat(Y0+0.10)
    activate(('latissimus dorsi','rhomboid','transverse part of&trapezius'),('scapular spinal part of&deltoid','biceps brachii','brachialis','rectus abdominis','external oblique','triceps brachii'))
    KR=0.075; HZ=KR+KR*1.6; kb={s:kettlebell(KR) for s in 'LR'}
    body=_pu_body(Y0+0.62,OPT.get('rr_spread',0.12)); C_={}; hi=OPT.get('rr_hi',0.72)
    def pose(p):
        t=p%1.0; side='L' if t<0.5 else 'R'; q=(t%0.5)/0.5; k=(1-math.cos(2*math.pi*q))/2
        if 'HY' not in C_: _bisect(body,R(45),R(89),hi); C_['HY']=_shmid().y-0.02
        _bisect(body,R(45),R(89),hi); g={}
        for sgn,s in ((1,'L'),(-1,'R')): _clav(s,sgn,OPT.get('rr_ret',14)*k if s==side else 0,0)      # the rowing side's blade pulls back
        for sgn,s in ((1,'L'),(-1,'R')):
            H=Vector((sgn*OPT.get('rr_x',0.20),C_['HY'],HZ))
            if s==side:
                top=Vector((sgn*OPT.get('rr_tx',0.21),C_['HY']+OPT.get('rr_ty',0.20),OPT.get('rr_tz',0.62))); H=H.lerp(top,k)
                pl=Vector((sgn*0.6,0.3,0.2)).lerp(Vector((sgn*0.25,0.7,1.0)),smooth(min(1.0,k/0.3)))      # elbow pole eases from the support setting: switching it at k=0 flipped the elbow between frames
                g[s]=arm(s,sgn,H,pl,(-sgn,0,0),bar=(0,1,0),sq=0.03)
            else: g[s]=arm(s,sgn,H,(sgn*0.6,0.3,0.2),(-sgn,0,0),bar=(0,1,0),sq=0.03)      # supporting arm straight on the other bell
        return dict(g=g)
    def update(st_,p):
        for s in 'LR':
            gp=st_['g'][s]; ka=KA[s].copy(); ka.z=0; ka.normalize(); _place_axes(kb[s],gp-Vector((0,0,KR*1.6)),ka,(0,0,1))      # each bell hangs under (or stands below) its handle
    return dict(F=0.0,pose=pose,update=update,cam=tuple(OPT.get('rr_cam',((2.25,Y0-1.95,1.35),(0.0,Y0+0.15,0.40),44))))

def _neck_iso(mode):
    """standing, hands pressing on the head while the neck resists: fb = forehead then back of the head; sd = left side then right side"""
    OPT.setdefault('pronfix',1)
    activate(('sternocleidomastoid','splenius capitis'),('descending part of&trapezius','levator scapulae','semispinalis capitis','splenius cervicis'))
    H0=_rest('head'); H1=_rest('head','tail'); M=(H0+H1)/2; CN={}
    def spot(where,sgn):
        if where=='F': return M+Vector((sgn*OPT.get('ni_fx',0.045),-OPT.get('ni_fy',0.165),-OPT.get('ni_fz',0.05))),Vector((0,1,0)),Vector((sgn*0.15,0.05,1))
        if where=='B': return M+Vector((sgn*OPT.get('ni_bx',0.045),OPT.get('ni_by',0.165),-OPT.get('ni_bz',0.04))),Vector((0,-1,0)),Vector((-sgn*0.25,0,1))
        return M+Vector((sgn*OPT.get('ni_sx',0.134),-OPT.get('ni_sy',0.05),-OPT.get('ni_sz',0.13))),Vector((-sgn,0,0)),Vector((0,0.25,1))      # wrist in front of the ear at jaw level, palm up the side of the head
    def pose(p):
        t=p%1.0; half=0 if t<0.5 else 1; q=(t%0.5)/0.5
        reset(); stand_legs(wx=0.15)
        m=smooth(min(1.0,q/0.40)) if mode=='fb' else 1.0      # 0.40 of the half for the hands to travel (and the forearms to turn) between the holds
        q0=0.40 if mode=='fb' else 0.34; qe=0.92 if mode=='fb' else 0.68; k=max(0.0,math.sin(math.pi*max(0.0,min(1.0,(q-q0)/(qe-q0)))))      # press builds up and eases off
        if mode=='fb':
            cur='F' if half==0 else 'B'; prv='B' if half==0 else 'F'
            rot('neck',R((1.5 if cur=='F' else -1.5)*k),'X')
            Th=tf('head'); Rh=Th.to_3x3()
            for sgn,s in ((1,'L'),(-1,'R')):
                a,pa,ha=spot(prv,sgn); b,pb,hb=spot(cur,sgn); bul=math.sin(math.pi*m)
                w=Th@(a.lerp(b,m)+Vector((sgn*0.13*bul,0,0.03*bul)))      # the hands travel round the sides of the head between the holds
                TW={'F':OPT.get('ni_twf',0),'B':172}
                arm(s,sgn,w,Rh@Vector((sgn*1.0,0.0,-0.3)),Rh@(pa.lerp(pb,m)).normalized(),grab=False,curl=FLAT,tw=R(TW[prv]+(TW[cur]-TW[prv])*m)); flat_hand(s,Rh@(ha.lerp(hb,m)).normalized())      # the forearm turns gradually between the holds (the free twist flipped -3 <-> 172)
        else:
            ws='L' if half==0 else 'R'; up=smooth(min(1.0,q/OPT.get('ni_ru',0.32)))*smooth(min(1.0,(1-q)/OPT.get('ni_rd',0.30)))      # the working hand rises to the head and comes back down
            rot('neck',R((1.5 if ws=='L' else -1.5)*k),(0,1,0))
            Th=tf('head'); Rh=Th.to_3x3()
            for sgn,s in ((1,'L'),(-1,'R')):
                sh=PB['upper'+s].head.copy(); lowp=sh+Vector((sgn*0.08,0.0,-0.56))
                if s==ws:
                    a,pa,ha=spot('S',sgn); TWs=R(98+(OPT.get('ni_tws',130)-98)*up)
                    if ('E'+s) not in CN:      # end poses of the arm (hanging, hand on the head): the move blends the upper arm and forearm directions between them
                        arm(s,sgn,lowp,(sgn*0.3,0.6,-0.2),(-sgn,0,0),grab=False,curl=FLAT,tw=R(98)); E0=PB['fore1'+s].head-sh; W0=PB['hand'+s].head-sh
                        arm(s,sgn,Th@a,(sgn*OPT.get('ni_px',0.6),-1.0,-0.4),Rh@pa,grab=False,curl=FLAT,tw=R(OPT.get('ni_tws',130))); E1=PB['fore1'+s].head-sh; W1=PB['hand'+s].head-sh
                        CN['E'+s]=(E0,W0,E1,W1)
                    E0,W0,E1,W1=CN['E'+s]; lu_=E0.length; lf_=(W0-E0).length
                    uu=E0.normalized().slerp(E1.normalized(),up); Ee=sh+uu*lu_; f0_=(W0-E0).normalized(); f1_=(W1-E1).normalized(); fm_=Vector((sgn*OPT.get('ni_fmx',0.15),-0.92,0.36)).normalized(); ff=f0_.slerp(fm_,up).slerp(fm_.slerp(f1_,up),up); w=Ee+ff*lf_      # forearm swings up through the front (a plain slerp took it through the chest)
                    if up>0.999: w=Th@a
                    pole_=(Ee-(sh+w)/2)
                    if pole_.length<1e-3: pole_=Vector((sgn*OPT.get('ni_px',0.6),-1.0,-0.4))
                    arm(s,sgn,w,pole_.normalized(),(Rh@pa).lerp(Vector((-sgn,0,0)),1-up).normalized(),grab=False,curl=FLAT,tw=(None if OPT.get('ni_free') else TWs)); dn_=Vector((0,0,-1)); fw_=Vector((-sgn*0.15,-1.0,0.0)).normalized(); flat_hand(s,dn_.slerp(fw_,up).slerp(fw_.slerp((Rh@ha).normalized(),up),up).normalized())      # the hand goes up through the front (a plain lerp from down to up passes zero and flips); twist eased from hanging (98) to the hand on the head (172)
                else: arm(s,sgn,lowp,(sgn*0.3,0.6,-0.2),(-sgn,0,0),grab=False,curl=FLAT,tw=R(98)); flat_hand(s,(0,-0.05,-1))      # the other arm hangs relaxed
        return {}
    return dict(F=0.0,pose=pose,update=lambda st_,p:None,cam=tuple(OPT.get('ni_cam',((1.10,Y0-1.55,1.62),(0.0,Y0+0.0,1.40),36))))

@ex
def isometric_neck_front_back():
    # Isometric_Neck_Exercise_-_Front_And_Back: standing with the head neutral, both hands on the forehead; push the head forward against the
    # hands without letting it move, hold, release; then the hands on the back of the head and push back (cycle: front 0..0.5, back 0.5..1)
    return _neck_iso('fb')

@ex
def isometric_neck_sides():
    # Isometric_Neck_Exercise_-_Sides: standing with the head neutral, the left hand on the left side of the head; push the head to the left
    # against the hand without letting it move, hold, release; repeat with the right hand on the right side (cycle: left 0..0.5)
    return _neck_iso('sd')

def _jump(mode):
    """jump in place from a half squat (cycle2): tuck = knees driven to the palms at chest height; star = arms and legs spread wide in the
    air; rocket = arms reaching straight overhead, legs together"""
    OPT.setdefault('pronfix',1)
    activate(('rectus femoris','vastus','gluteus maximus','medial head of gastrocnemius','lateral head of gastrocnemius'),('soleus','long head of biceps femoris','semitendinosus','iliacus' if mode=='tuck' else 'acromial part of&deltoid'),through=ERECT)
    SQ=[(0.0,0.0),(0.30,1.0),(0.40,0.0),(0.66,0.0),(0.76,0.55),(0.90,0.05),(1.0,0.0)]      # squat depth (half squat at 1)
    AH=OPT.get('jp_h',0.30 if mode=='tuck' else 0.24)
    AIR=[(0.0,0.0),(0.38,0.0),(0.41,0.03),(0.52,AH),(0.63,0.03),(0.66,0.0),(1.0,0.0)]      # lift of the whole body (m)
    TOE=[(0.0,0.0),(0.34,0.0),(0.40,1.0),(0.62,1.0),(0.68,0.0),(1.0,0.0)]      # on the toes at take-off and in the air
    SP=[(0.0,0.0),(0.42,0.0),(0.50,1.0),(0.55,1.0),(0.63,0.0),(1.0,0.0)]      # tuck / spread in the air
    ARM=[(0.0,0.0),(0.28,-0.25),(0.40,0.75),(0.50,1.0),(0.56,1.0),(0.66,0.15),(0.80,0.0),(1.0,0.0)]      # arms: back in the dip, up through the jump
    def pose(p):
        t=p%1.0; q=max(0.0,min(1.0,_cr(SQ,t))); h=max(0.0,_cr(AIR,t)); tp=max(0.0,min(1.0,_cr(TOE,t))); sp=max(0.0,min(1.0,_cr(SP,t))); am=_cr(ARM,t)
        reset(); pz=0.82-OPT.get('jp_dz',0.24)*q+h+0.09*tp-(0.06*sp if mode=='tuck' else 0.0); py=Y0+0.02+0.10*q
        rot('pelvis',R(3+24*q-(8*sp if mode=='tuck' else 0)),'X'); move('pelvis',(0,py,pz)); rot('chest',R(-6*q+(10*sp if mode=='tuck' else 0)),'X'); rot('neck',R(-10*q),'X')
        for sgn,s in ((1,'L'),(-1,'R')):
            an_=Vector((sgn*0.17,Y0-0.04+0.05*tp,OPT.get('jp_az',0.074)+h+0.10*tp)); fz=-0.36-0.55*tp
            if mode=='star': an_.x=sgn*(0.17+OPT.get('jp_sx',0.24)*sp)
            if mode=='tuck':
                hip=PB['thigh'+s].head.copy(); tk=Vector((sgn*0.16,hip.y+0.06,hip.z-OPT.get('jp_tk',0.30))); an_=an_.lerp(tk,sp)      # heels pulled up under the hips: thighs level, knees high
            kp=knee_over_toes(s,sgn,tuple(an_),18) if h<0.01 else ((sgn*0.25,-1,0.35) if mode=='tuck' else (sgn*(0.2+0.6*sp*(mode=='star')),-1,0.1))
            leg(s,sgn,an_,kp,(sgn*(0.20+0.3*sp*(mode=='star')),-0.88+0.4*tp,fz))
        Tc=tf('chest'); T3=Tc.to_3x3(); g={}
        for sgn,s in ((1,'L'),(-1,'R')):
            sh=PB['upper'+s].head.copy(); L=0.56
            if mode=='tuck':
                w=Tc@Vector((sgn*OPT.get('jp_hx',0.07),-OPT.get('jp_hy',0.42),OPT.get('jp_hz',1.22)))      # palms down, fingertips together at chest height
                arm(s,sgn,w,T3@Vector((sgn*1.0,0.2,-0.5)),T3@Vector((0,0,-1)),grab=False,curl=FLAT); flat_hand(s,T3@Vector((-sgn*0.7,-0.7,0)))
            elif mode=='star':
                a=R(12+133*max(0.0,am)); w=sh+Vector((sgn*math.sin(a)*L,-0.04+0.6*max(0.0,-am),-math.cos(a)*L))      # arms swing out to the sides and up into a wide V
                arm(s,sgn,w,(sgn*0.3,0.8,-0.3),Vector((0,1,0)).lerp(Vector((0,-0.2,1)),max(0.0,am)).normalized(),grab=False,curl=FLAT); flat_hand(s,(w-sh).normalized())
            else:
                a=R(8+170*am) if am>=0 else R(8+120*am); w=sh+Vector((sgn*(0.04+0.12*max(0.0,math.cos(a))),-math.sin(a)*L,-math.cos(a)*L))      # arms swing forward and up to straight overhead
                arm(s,sgn,w,(sgn*1.0,0.2,0.0),Vector((-sgn,0,0)),grab=False,curl=FLAT,via=(0,-1,0)); flat_hand(s,(w-sh).normalized())
        return dict(g=g)
    return dict(F=0.0,pose=pose,update=lambda st_,p:None,cam=tuple(OPT.get('jp_cam',((2.30,Y0-2.50,1.50),(0.0,Y0+0.05,1.12),42))))

@ex
def knee_tuck_jump():
    # Knee_Tuck_Jump: standing, knees soft, hands in front at chest height palms down with the fingertips together; dip into a quarter squat
    # and explode up driving the knees toward the palms, land re-extending the legs and absorbing through the knees
    return _jump('tuck')

@ex
def star_jump():
    # Star_Jump: relaxed stance, arms by the body; squat halfway and explode up as high as possible spreading the legs and arms away from the
    # body, bring them back in as you land softly
    return _jump('star')

@ex
def rocket_jump():
    # Rocket_Jump: relaxed stance, arms by the body; squat halfway and explode up as high as possible reaching straight overhead with the
    # whole body extended, land absorbing through the legs
    return _jump('rocket')

@ex
def barbell_ab_rollout():
    # Barbell_Ab_Rollout: push-up position on the toes with the hands on a lightly loaded barbell under the shoulders; keeping the arms
    # perpendicular to the floor and the abs tight, lift the hips and roll the bar toward the feet into a pike, roll back out
    OPT.setdefault('pronfix',1); floor_mat(Y0+0.20); WR=0.225; bb=barbell(WR,0.80,1)
    activate(('rectus abdominis','iliacus','psoas'),('external oblique','rectus femoris','serratus anterior','latissimus dorsi','longissimus'))
    TY=Y0+0.62; T=Vector((0,TY,0.046)); C_={}; lu,lf=_arm_len(); ch=_chord(lu,lf,OPT.get('ar_flex',4))
    def build(al,be):
        """al: legs below the horizontal toward the feet, be: torso pitch (90 = level, more = head down); toe tips pinned at T"""
        reset(); rot('pelvis',be,'X'); rot('neck',R(-14),'X'); rot('head',R(-6),'X'); upd()
        for sgn,s in ((1,'L'),(-1,'R')): aim('thigh'+s,(0,math.cos(al),-math.sin(al))); aim('foot'+s,(0,-0.30,-0.95)); aim('toe'+s,(0,-1,0.15))
        upd(); tt=(PB['toeL'].tail+PB['toeR'].tail)/2; P=PB['pelvis'].head.copy(); move('pelvis',P+(T-tt)); upd()
        return _shmid()
    def solve(be,Zs):
        return _bis(lambda al: build(al,be).z,R(2),R(85),Zs,n=18)
    def pose(p):
        e=smooth(p); Zs=WR+ch
        if 'b0' not in C_:      # start: body straight from the toes (legs in line with the torso)
            def straight(be): return math.degrees(be)+math.degrees(solve(be,Zs))-90
            C_['b0']=_bis(straight,R(40),R(89),0.0,n=16)
            C_['y0']=_shmid().y
        Yb=C_['y0']+OPT.get('ar_roll',0.42)*e
        be=_bis(lambda be: build(solve(be,Zs),be).y,C_['b0'],R(165),Yb,n=16); S=_shmid()
        g={}
        for sgn,s in ((1,'L'),(-1,'R')):
            g[s]=arm(s,sgn,(sgn*OPT.get('ar_gx',0.21),Yb,WR),(sgn*0.4,0.6,0.2),(0,0.25,-1),sq=0.04,bar=(1,0,0))      # overhand on the bar, arms vertical
        return dict(g=g)
    return dict(F=0.0,pose=pose,update=upd_bar(bb),cam=tuple(OPT.get('ar_cam',((2.45,Y0-1.75,1.35),(0.0,Y0+0.20,0.45),44))))

@ex
def hyperextensions_no_bench():
    # Hyperextensions_With_No_Hyperextension_Bench: lying face down on a flat bench with the hips just off the end and the legs held down
    # (here by a padded strap over the calves), upper body hanging toward the floor, arms crossed on the chest; raise the torso until the body
    # is straight, lower back down (short range because of the low bench)
    OPT.setdefault('pronfix',1)
    activate(('longissimus thoracis','iliocostalis lumborum','multifidus lumborum'),('gluteus maximus','long head of biceps femoris','semitendinosus','semimembranosus','spinalis thoracis'))
    BT=OPT.get('hx_bt',0.46); YE=Y0+0.05; L=1.10; flat_bench(YE+L/2,BT,L=L)
    HP=Vector((0,YE-0.02,BT+OPT.get('hx_hz',0.10)))
    roll=cyl('hxroll',(0,0,0),(0,0,0.1),0.04,PAD); bands=[beam('hxband',(0,0,0),(0,0,1),0.025,STEEL) for _ in (0,1)]; C_={}
    def pose(p):
        e=smooth(p); reset(); a=R(OPT.get('hx_lo',-30)+(OPT.get('hx_hi',4)-OPT.get('hx_lo',-30))*e)      # torso angle to the horizontal (negative = head down)
        rot('pelvis',R(90)-a,'X'); upd(); Hm=(PB['thighL'].head+PB['thighR'].head)/2; P=PB['pelvis'].head.copy(); move('pelvis',P+(HP-Hm)); upd()
        rot('neck',R(-12),'X')
        for sgn,s in ((1,'L'),(-1,'R')):
            hip=PB['thigh'+s].head.copy(); leg(s,sgn,(sgn*0.10,hip.y+OPT.get('hx_al',0.84),BT+0.06),(0,0,-1),(0,0.95,-0.30))      # legs straight along the bench
        Tc=tf('chest'); Rc=Tc.to_3x3()
        for sgn,s,dy in ((1,'L',0.0),(-1,'R',-0.04)):      # arms crossed on the chest, the right forearm outside the left
            w=Tc@Vector((-sgn*0.12,-0.245+dy,1.12))
            arm(s,sgn,w,Rc@Vector((sgn*0.6,-0.5,-1.0)),Rc@Vector((0,1,0)),curl=FLAT,grab=False); flat_hand(s,Rc@Vector((-sgn*0.45,0,1.0)))
        if 'C' not in C_:
            kn=(PB['shinL'].head+PB['shinR'].head)/2; an=(PB['shinL'].tail+PB['shinR'].tail)/2; c=kn.lerp(an,0.62); C_['C']=Vector((0,c.y,c.z+OPT.get('hx_rz',0.095)))      # pad on the backs of the calves
        return {}
    def update(st_,p):
        c=C_['C']; setcyl(roll,c+Vector((-0.20,0,0)),c+Vector((0.20,0,0)))
        for sx,bd in zip((1,-1),bands): setbeam(bd,c+Vector((sx*0.225,0,0)),Vector((sx*0.225,c.y,BT-0.10)))      # the strap runs down to the bench frame
    return dict(F=0.0,pose=pose,update=update,cam=tuple(OPT.get('hx_cam',((2.55,Y0-1.65,1.30),(0.0,Y0+0.25,0.55),42))))
