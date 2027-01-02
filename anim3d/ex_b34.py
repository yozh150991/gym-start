# ex_b34.py — batch 34 (app партія 35; exec'd by ex_an.py after ex_b33.py; shares its globals)
# World: body faces -Y in rest; Y0/ZH = hip-root y/z. Rules: RULES.md. Comments only at the END of a line (RULES: comment swallow).

def _side_dead(e,hz,HX,HY,lean0=36):
    """deadlift with the hands at the sides (trap bar, cables): hips sink until the hanging arms reach the handles at height hz;
    the hips go back as the torso leans so the shoulders stay over the hands"""
    a=R(lean0*(1-e)+2*e)
    def at(pz):
        reset(); rot('pelvis',a,'X'); move('pelvis',(0,HY+OPT.get('sd_py',0.02)+0.50*math.sin(a),pz)); rot('neck',R(-OPT.get('sd_neck',22)*(1-e)),'X')
        for sgn,s in ((1,'L'),(-1,'R')): leg(s,sgn,(sgn*0.15,Y0-0.03,0.068),(sgn*0.25,-1,0.05),(sgn*0.10,-0.93,-0.36))
        return _shmid().z
    _bisect(at,0.40,0.95,hz+OPT.get('sd_arm',0.575))
    g={}
    for sgn,s in ((1,'L'),(-1,'R')): g[s]=arm(s,sgn,(sgn*HX,HY,hz),(sgn*0.3,1.0,0.1),(-sgn,0,0),sq=0.05,bar=(0,1,0))      # palms facing in on the side handles
    return g

@ex
def trap_bar_deadlift():
    # Trap_Bar_Deadlift: standing inside a hex bar, hands on the side handles; hips down, chest up, eyes forward; drive through the heels
    # straightening hips and knees to stand tall, back flat, lower it under control to the floor
    OPT.setdefault('pronfix',1)
    activate(('gluteus maximus','rectus femoris','vastus','long head of biceps femoris','semitendinosus','semimembranosus'),('adductor magnus','longissimus','iliocostalis','multifidus','descending part of&trapezius','flexor carpi'),through=ERECT)
    HX=0.27; HY=Y0-0.03; RP=0.225; RISE=0.06
    V=[(0.28,-0.33),(0.46,0.0),(0.28,0.33),(-0.28,0.33),(-0.46,0.0),(-0.28,-0.33)]
    edges=[beam('hx%d'%i,(0,0,0),(0,0,1),0.03,KNURL) for i in range(6)]; hnd={sx:cyl('hxh',(0,0,0),(0,0,1),RB,KNURL) for sx in (1,-1)}
    con={(sx,sy):beam('hxc',(0,0,0),(0,0,1),0.025,KNURL) for sx in (1,-1) for sy in (1,-1)}
    slv={sx:cyl('hxs',(0,0,0),(0,0,1),0.025,STEEL) for sx in (1,-1)}; pl={sx:cyl('hxp',(0,0,0),(0,0,1),RP,IRON) for sx in (1,-1)}; hub={sx:cyl('hxhub',(0,0,0),(0,0,1),0.05,BOLT) for sx in (1,-1)}
    def pose(p):
        e=smooth(p); hz=(RP+RISE)*(1-e)+OPT.get('tb_top',0.745)*e; g=_side_dead(e,hz,HX,HY)
        return dict(g=g,hz=hz)
    def update(st_,p):
        zf=st_['hz']-RISE; P=[Vector((x,HY+y,zf)) for x,y in V]
        for i in range(6): setbeam(edges[i],P[i],P[(i+1)%6])
        for sx in (1,-1):
            setcyl(hnd[sx],Vector((sx*HX,HY-0.075,zf+RISE)),Vector((sx*HX,HY+0.075,zf+RISE)))
            for sy in (1,-1): setbeam(con[(sx,sy)],Vector((sx*HX,HY+sy*0.075,zf+RISE)),Vector((sx*0.28,HY+sy*0.33,zf)))
            setcyl(slv[sx],Vector((sx*0.46,HY,zf)),Vector((sx*0.74,HY,zf))); setcyl(pl[sx],Vector((sx*0.55,HY,zf)),Vector((sx*0.60,HY,zf))); setcyl(hub[sx],Vector((sx*0.545,HY,zf)),Vector((sx*0.605,HY,zf)))
    return dict(F=0.0,pose=pose,update=update,cam=tuple(OPT.get('tb_cam',((2.55,Y0-2.05,1.25),(0.0,Y0+0.0,0.70),38))))

@ex
def cable_deadlifts():
    # Cable_Deadlifts: standing exactly between two towers with the pulleys at the bottom; squat down to take the handles, then drive through the
    # heels straightening hips and knees with the arms hanging by the sides, head and chest up; lower back down
    OPT.setdefault('pronfix',1)
    activate(('gluteus maximus','rectus femoris','vastus','long head of biceps femoris','semitendinosus','semimembranosus'),('adductor magnus','longissimus','iliocostalis','multifidus','descending part of&trapezius'),through=ERECT)
    HY=Y0-0.03; st={}; pp={}
    for sx in (1,-1): st[sx],pp[sx]=_side_tower(sx,HY,OPT.get('cd_zp',0.22))
    def pose(p):
        e=smooth(p); hz=OPT.get('cd_lo',0.30)*(1-e)+OPT.get('cd_top',0.745)*e; return dict(g=_side_dead(e,hz,OPT.get('cd_hx',0.285),HY))
    return dict(F=-0.005,pose=pose,update=_two_handles(st,pp,0.6),cam=tuple(OPT.get('cd_cam',((2.55,Y0-2.25,1.30),(0.0,Y0+0.0,0.75),42))))

def _plate(r=0.17,th=0.03):
    return cyl('plate',(0,0,0),(0,0,th),r,IRON), cyl('plhub',(0,0,0),(0,0,th+0.004),0.045,BOLT)

def _set_plate(pl,c,n,th=0.03):
    setcyl(pl[0],c-n*th/2,c+n*th/2); setcyl(pl[1],c-n*(th/2+0.002),c+n*(th/2+0.002))

@ex
def front_plate_raise():
    # Front_Plate_Raise: standing tall, a plate held at 3 and 9 o'clock with the palms facing, arms straight with a soft elbow, plate low in
    # front of the waist; raise it in an arc to a little above shoulder height, lower back
    OPT.setdefault('pronfix',1)
    activate(('clavicular part of deltoid',),('acromial part of deltoid','clavicular head of pectoralis major','serratus anterior','descending part of&trapezius'))
    RP=0.17; pl=_plate(RP)
    def pose(p):
        e=smooth(p); reset(); stand_legs(); spine(2); sm=_shmid(); a=R(OPT.get('fp_a0',16)+OPT.get('fp_rng',86)*e); L=OPT.get('fp_l',0.55)
        c=Vector((0,sm.y,sm.z))+Vector((0,-math.sin(a)*L,-math.cos(a)*L)); g={}
        for sgn,s in ((1,'L'),(-1,'R')):      # palms flat on the rim at 3 and 9, fingers along it (a fist round a vertical rim would need the forearm along the grip axis at the bottom)
            ad=(c+Vector((sgn*RP,0,0))-PB['upper'+s].head).normalized(); rim=c+Vector((sgn*(RP+OPT.get('fp_pg',0.014)),0,0))
            arm(s,sgn,rim-ad*OPT.get('fp_wb',0.075),(sgn*0.7,0.3,-0.5),(-sgn,0,0),curl=FLAT,grab=False); flat_hand(s,ad)
        return dict(c=c)
    def update(st_,p): _set_plate(pl,st_['c'],Vector((0,1,0)))      # the plate stays upright, facing forward
    return dict(F=0.0,pose=pose,update=update,cam=tuple(OPT.get('fp_cam',((2.55,Y0-2.25,1.45),(0.0,Y0-0.15,1.10),38))))

@ex
def reverse_plate_curls():
    # Reverse_Plate_Curls: standing, a plate held at 11 and 1 o'clock in an overhand grip (fingers on the front, thumbs behind), arms straight,
    # plate by the groin; curl it up with the elbows tucked by the sides, lower back
    OPT.setdefault('pronfix',1); OPT.setdefault('hinge',1)      # hinge: knuckles 10-23 deg off the rim tangent instead of 16-26
    activate(('brachioradialis','brachialis'),('biceps brachii','extensor carpi','extensor digitorum right','extensor digitorum left'))
    RP=0.17; pl=_plate(RP); K=math.cos(R(30))*RP
    def pose(p):
        e=smooth(p); reset(); spine(3); stand_legs(); th=R(OPT.get('rp_t0',30)+OPT.get('rp_rng',100)*e); g={}; fd=Vector((0,-math.sin(th),-math.cos(th)))
        up_p=-fd; xs=Vector((1,0,0)); hs={}
        for sgn,s in ((1,'L'),(-1,'R')):
            sh=PB['upper'+s].head.copy(); E_=sh+Vector((sgn*0.03,-0.025,-PB['upper'+s].bone.length))
            f=(Vector((-sgn*OPT.get('rp_in',0.43),0,0))+fd).normalized(); hs[s]=E_+f*0.30
        for sgn,s in ((1,'L'),(-1,'R')):
            tan=xs*math.cos(R(30))+up_p*math.sin(R(30))*sgn*OPT.get('rp_tsg',-1)      # rim tangent at 1 (left) and 11 (right) o'clock
            g[s]=arm(s,sgn,hs[s],(sgn*0.1,1,-0.6),Vector((0,math.cos(th),-math.sin(th))),sq=0.04,bar=tuple(tan))
        hm=(g['L']+g['R'])/2; c=hm-up_p*K; n=xs.cross(up_p).normalized()
        return dict(g=g,c=c,n=n)
    def update(st_,p): _set_plate(pl,st_['c'],st_['n'])
    return dict(F=0.0,pose=pose,update=update,cam=tuple(OPT.get('rp_cam',((-2.45,Y0-2.55,1.40),(0.0,Y0-0.10,1.00),42))))

@ex
def svend_press():
    # Svend_Press: standing, two light plates squeezed together between the palms against the chest, fingers pointing forward; keep squeezing
    # and press them straight out in front until the arms are straight, pause, bring them back to the chest
    activate(('sternocostal head of pectoralis major','clavicular head of pectoralis major'),('clavicular part of deltoid','triceps brachii','serratus anterior'))
    RP=0.13; TH=0.02; pls=[_plate(RP,TH) for _ in range(2)]
    def pose(p):
        e=smooth(p); reset(); stand_legs(); spine(2); sm=_shmid(); c=Vector((0,sm.y-OPT.get('sv_y0',0.30)-OPT.get('sv_rng',0.25)*e,sm.z-OPT.get('sv_dz',0.13)))
        for sgn,s in ((1,'L'),(-1,'R')):
            w=c+Vector((sgn*OPT.get('sv_px',0.058),OPT.get('sv_wy',0.065),-0.01))      # wrist behind the palm centre: flat palm on the plate face, fingers forward
            arm(s,sgn,w,(sgn*1.0,0.25,-0.35),(-sgn,0,0),curl=FLAT,grab=False); flat_hand(s,(0,-1,0.05))
        pc=[PB['hand'+s].head-Vector((0,OPT.get('sv_wy',0.065),-0.01)) for s in 'LR']      # plates sit between the palms as they actually are (user: the plate kept going after the arms were straight)
        return dict(c=Vector((0,(pc[0].y+pc[1].y)/2,(pc[0].z+pc[1].z)/2)))
    def update(st_,p):
        c=st_['c']
        for k,sx in ((0,1),(1,-1)): _set_plate(pls[k],c+Vector((sx*TH/2,0,0)),Vector((1,0,0)),TH)
    return dict(F=0.0,pose=pose,update=update,cam=tuple(OPT.get('sv_cam',((2.45,Y0-2.25,1.45),(0.0,Y0-0.20,1.15),38))))

@ex
def car_drivers():
    # Car_Drivers: standing, a plate held at 3 and 9 o'clock on straight arms out in front, palms facing; turn it as far as possible one way like
    # a steering wheel, then all the way the other way (cycle: p 0 -> left -> right -> centre)
    OPT.setdefault('pronfix',1)
    activate(('clavicular part of deltoid',),('acromial part of deltoid','external oblique','serratus anterior','brachioradialis'))
    RP=0.17; pl=_plate(RP)
    def pose(p):
        reset(); stand_legs(); spine(2); sm=_shmid(); c=Vector((0,sm.y-OPT.get('cv_y',0.50),sm.z-OPT.get('cv_dz',0.06))); ph=R(OPT.get('cv_ang',62))*math.sin(2*math.pi*p)
        Rm=Matrix.Rotation(ph,3,'Y'); g={}
        for sgn,s in ((1,'L'),(-1,'R')): g[s]=arm(s,sgn,c+Rm@Vector((sgn*(RP-0.008),0,0)),(sgn*0.7,0.3,-0.6),Rm@Vector((-sgn,0,0)),sq=0.03,bar=tuple(Rm@Vector((0,0,1))))
        return dict(g=g,c=c)
    def update(st_,p): _set_plate(pl,st_['c'],Vector((0,1,0)))
    return dict(F=0.0,pose=pose,update=update,cam=tuple(OPT.get('cv_cam',((2.35,Y0-2.45,1.55),(0.0,Y0-0.20,1.25),38))))

def _lev_press(lo,hi,PVZ,PVY,PVX=0.43,LK=0.115):
    """seated lever chest press: handles from lo to hi (per side, x>0 for the left), levers to pivots behind the seat at PVZ"""
    F=ZH-0.445; seat_back(F); st=Stack(Y0+0.92,F,1.85)
    piv={}; arc={}      # rigid levers: each link end o moves on a circle about a fixed pivot (user: the levers grew as the handles moved in a straight line)
    for sgn,s in ((1,'L'),(-1,'R')):
        oa=Vector((sgn*(lo[0]+LK),Y0+lo[1],ZH+lo[2])); ob=Vector((sgn*(hi[0]+LK),Y0+hi[1],ZH+hi[2])); Pd=Vector((sgn*PVX,Y0+PVY,ZH+PVZ))
        m=(oa+ob)/2; u=(ob-oa).normalized(); w=(Vector((0,1,0))-u*u.y).normalized(); P=m+w*((Y0+PVY-m.y)/w.y); piv[s]=P; arc[s]=(oa-P,ob-P)      # pivot behind the seat on the bisector plane of the handle chord (both ends at one radius): high for the incline press, low for the decline
    PL=piv['L']; box('lyoke',(0,PL.y,PL.z),(2*abs(PL.x)+0.08,0.06,0.06),STEEL); box('lypost',(0,PL.y,(F+PL.z)/2),(0.06,0.06,PL.z-F),STEEL)
    hd={s:cyl('lh'+s,(0,0,0),(0.15,0,0),RB,PAD) for s in 'LR'}; lv={s:beam('llv'+s,(0,0,0),(0,0,1),0.045,STEEL) for s in 'LR'}; lk={s:cyl('lk'+s,(0,0,0),(0.1,0,0),0.014,STEEL) for s in 'LR'}
    def pose(p):
        e=smooth(p); reset(); spine(-4); rot('chest',R(-3),'X'); g={}
        for sgn,s in ((1,'L'),(-1,'R')):
            rot('clav'+s,R(sgn*(8-16*e)),'Z'); va,vb=arc[s]; ax_=va.cross(vb); o=piv[s]+Matrix.Rotation(va.angle(vb)*e,3,ax_.normalized())@va      # turn the lever about its pivot
            g[s]=arm(s,sgn,o-Vector((sgn*LK,0,0)),(sgn*1.0,0.45,-0.25),(0,0,-1),sq=0.05*e)
        sit(F); return dict(g=g)
    y0=[None]
    def update(st_,p):
        for sgn,s in ((1,'L'),(-1,'R')):
            g=st_['g'][s]; ax=Vector((1,0,0)); setcyl(hd[s],g-ax*0.075,g+ax*0.075); o=g+Vector((sgn*LK,0,0)); setcyl(lk[s],g+ax*sgn*0.07,o); setbeam(lv[s],piv[s],o,arc[s][0].cross(arc[s][1]))      # roll fixed by the lever's rotation axis
        st.set(0.30*smooth(p))
    return dict(F=F,pose=pose,update=update,cam=tuple(OPT.get('lp_cam',((-2.35,Y0-2.75,F+1.55),(0.0,Y0-0.05,F+0.92),58))))

@ex
def leverage_incline_chest_press():
    # Leverage_Incline_Chest_Press: seated in a lever incline press, handles by the top of the chest, chest up and shoulder blades together;
    # press the handles forward and up until the elbows are straight, return just short of the stops
    OPT.setdefault('pronfix',1)
    activate(('clavicular head of pectoralis major',),('sternocostal head of pectoralis major','clavicular part of&deltoid','triceps brachii','serratus anterior'))
    return _lev_press((OPT.get('li_x0',0.29),-0.12,OPT.get('li_z0',0.53)),(0.17,-0.45,OPT.get('li_z1',0.80)),0.02,0.30,0.56,0.21)      # wide pivots and long links: the levers stay outside the arms

@ex
def leverage_decline_chest_press():
    # Leverage_Decline_Chest_Press: seated in a lever decline press, handles by the bottom of the chest, chest up and shoulder blades together;
    # press the handles forward and down until the elbows are straight, return just short of the stops
    OPT.setdefault('pronfix',1)
    activate(('sternocostal head of pectoralis major',),('clavicular head of pectoralis major','clavicular part of&deltoid','triceps brachii'))
    return _lev_press((OPT.get('ld_x0',0.28),-0.12,OPT.get('ld_z0',0.30)),(0.18,-0.43,OPT.get('ld_z1',0.16)),1.05,0.24,OPT.get('ld_pvx',0.62),OPT.get('ld_lk',0.25))      # low rear pivots: wide, so the levers pass outside the thighs

@ex
def lying_t_bar_row():
    # Lying_T-Bar_Row: chest-supported T-bar row: lying face down on an inclined pad with the top of the chest at its upper edge, neutral grips
    # on handles hanging under it, arms straight; row the handles up to the chest keeping the elbows close, squeeze the back, lower
    OPT.setdefault('pronfix',1)
    activate(('latissimus dorsi','rhomboid','transverse part of&trapezius','teres major','scapular spinal part of deltoid'),('biceps brachii','brachialis','brachioradialis','infraspinatus','teres minor'))
    built={}; PV=[None]; RH=[None]
    lev=cyl('ltlev',(0,0,0),(0,0,1),0.022,STEEL); xb=cyl('ltxb',(0,0,0),(0,0,1),0.016,STEEL); grips={s:cyl('ltg'+s,(0,0,0),(0,0,1),RB,PAD) for s in 'LR'}; ups={s:cyl('ltu'+s,(0,0,0),(0,0,1),0.012,STEEL) for s in 'LR'}
    pls={sx:cyl('ltpl',(0,0,0),(0,0,0.03),0.17,IRON) for sx in (1,-1)}; hns={sx:cyl('lthn',(0,0,0),(0,0,1),0.025,STEEL) for sx in (1,-1)}; hbs={sx:cyl('lthb',(0,0,0),(0,0,1),0.045,BOLT) for sx in (1,-1)}
    def pose(p):
        e=smooth(p); Tc=_prone_incline(built,R(OPT.get('lt_th',58)),Y0+0.12,OPT.get('lt_pz',0.86),-24); R3=Tc.to_3x3(); up=(R3@Vector((0,0,1))).normalized(); fw=(R3@Vector((0,-1,0))).normalized()
        sm=_shmid(); low=Vector((0,sm.y-0.02,sm.z-OPT.get('lt_drop',0.56))); high=sm-up*OPT.get('lt_hu',0.26)+fw*OPT.get('lt_hf',0.06)
        if PV[0] is None:      # pivot on the bisector of the low-high chord, down on the base in front: the handle arc passes both ends
            m=(low+high)/2; u=(high-low).normalized(); pr=Vector((0,-u.z,u.y))
            if pr.z>0: pr=-pr
            P_=m+pr*((OPT.get('lt_pvz',0.10)-m.z)/pr.z); PV[0]=P_; RH[0]=(low-P_).length
            box('ltbase',(0,P_.y+0.05,0.025),(0.30,0.30,0.05),STEEL); cyl('ltpin',(-0.12,P_.y,P_.z),(0.12,P_.y,P_.z),0.03,STEEL); box('ltpost',(0,P_.y,P_.z/2),(0.08,0.08,P_.z),STEEL)
        P=PV[0]; c=low.lerp(high,e); H=P+(c-P).normalized()*RH[0]; d=(H-P).normalized(); g={}
        for sgn,s in ((1,'L'),(-1,'R')): g[s]=arm(s,sgn,H+Vector((sgn*OPT.get('lt_gx',0.20),0,0)),(sgn*0.4,1.0,0.3),Vector((-sgn,0,0)),sq=0.05,bar=tuple(d))      # neutral grips, elbows close
        return dict(g=g,H=H,d=d)
    def update(st_,p):
        P=PV[0]; H=st_['H']; d=st_['d']; n=Vector((1,0,0)).cross(d).normalized()
        if n.z<0: n=-n
        B=H-n*OPT.get('lt_drop2',0.34)
        if OPT.get('ltdbg'): print('LTB',round(B.z,3),round(H.z,3))
        setcyl(lev,P,B+d*0.05); setcyl(xb,B+Vector((-0.22,0,0)),B+Vector((0.22,0,0)))      # lever and cross bar run under the pad
        for sgn,s in ((1,'L'),(-1,'R')):
            gp=st_['g'][s]; setcyl(grips[s],gp-d*0.06,gp+d*0.06); setcyl(ups[s],B+Vector((sgn*0.20,0,0)),gp)
        for sx in (1,-1):      # loading horns out to the sides at the front end, under the pad: the plates hang where the load acts (user: the plates by the pivot looked wrong)
            setcyl(hns[sx],B+Vector((sx*0.22,0,0)),B+Vector((sx*OPT.get('lt_hx',0.50),0,0))); c=B+Vector((sx*OPT.get('lt_px',0.38),0,0))
            setcyl(pls[sx],c-Vector((0.016,0,0)),c+Vector((0.016,0,0))); setcyl(hbs[sx],c-Vector((0.02,0,0)),c+Vector((0.02,0,0)))
    return dict(F=0.0,pose=pose,update=update,cam=tuple(OPT.get('lt_cam',((2.55,Y0-1.65,1.35),(0.0,Y0-0.35,0.75),40))))

@ex
def one_arm_high_pulley_side_bend():
    # One-Arm_High-Pulley_Cable_Side_Bends: standing side-on to a high pulley, the left hand holds the handle by the shoulder in an underhand grip
    # with the elbow at the side, the right hand on the hip; crunch sideways down toward the left with the obliques - the shoulder drops and the
    # cable pulls out of the pulley, lifting the stack - then return
    OPT.setdefault('pronfix',1)
    activate(('external oblique',),('internal oblique','rectus abdominis','quadratus lumborum'))
    TX=OPT.get('sb_tx',0.80); ZP=OPT.get('sb_zp',2.30); st=Stack(Y0+0.02,0.0,2.40,x0=TX)
    PP=Vector((0,0,0)); hdl=cyl('sbh',(0,0,0),(0,0,0.12),RB,PAD); c1=cable((0,0,0),(0,0,1)); built={}
    def pose(p):
        e=smooth(p); reset(); stand_legs(wx=0.12); b=R(OPT.get('sb_ang',34)*e)
        for bn in ('spine1','spine2','spine3','chest'): rot(bn,b/4,'Y')      # side bend toward the left, the pulley side (-b bent to the right: the cable got shorter)
        rot('neck',b/6,'Y'); g={}
        sh=PB['upperL'].head.copy(); T3=tf('chest').to_3x3()      # hand, elbow and palm set in the chest frame so the arm bends with the torso
        g['L']=arm('L',1,sh+T3@Vector((OPT.get('sb_hx',0.10),-OPT.get('sb_hy',0.15),-0.04)),T3@Vector((0.35,0.4,-1.0)),T3@Vector((-0.3,0.9,0.3)),sq=0.04)      # underhand: palm toward the shoulder, elbow down at the side
        _waist_hand('R',-1)
        if OPT.get('sbdbg') and 'pp' in built: print('SBL',round((PP-g['L']).length,3))
        if 'pp' not in built:      # pulley straight above the hand at the start: the shoulder drop then pays out cable and the stack visibly rises (user: the weight did not seem to move; with the pulley off to the side the drop and the sideways move cancelled)
            PP[:]=(g['L'].x,g['L'].y,ZP); pulley(tuple(PP)); built['pp']=1
            box('sbarm',((PP.x+TX)/2,PP.y,ZP+0.08),(TX-PP.x+0.10,0.06,0.06),STEEL); cable((PP.x,PP.y,ZP+0.055),(TX,PP.y,ZP+0.055))
        return dict(g=g)
    return dict(F=0.0,pose=pose,update=_dhandle_upd(st,PP,hdl,c1,'L',1.0),cam=tuple(OPT.get('sb_cam',((0.15,Y0-3.45,1.35),(0.32,Y0,1.20),34))))
