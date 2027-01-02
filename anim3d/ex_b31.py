# ex_b31.py — batch 31 (app партія 32; exec'd by ex_an.py after ex_b30.py; shares its globals)
# World: body faces -Y in rest; Y0/ZH = hip-root y/z. Rules: RULES.md. Comments only at the END of a line (RULES: comment swallow).

@ex
def reverse_machine_flyes():
    # Reverse_Machine_Flyes: sitting facing a pec-deck machine, chest on the pad, handles in front at shoulder height with the palms in
    # and a soft elbow; sweep the arms out and back in a half circle until they line up with the shoulders, return
    OPT.setdefault('pronfix',1)
    activate(('scapular spinal part of deltoid',),('rhomboid','transverse part of&trapezius','infraspinatus','teres minor','acromial part of deltoid'))
    F=ZH-0.445; st=Stack(Y0-1.00,F,1.85)      # F = floor level: the floor is lowered so the hips sit on the seat (as pec_deck)
    box('seat',(0,Y0+0.03,F+0.31),(0.36,0.40,0.07),PAD); box('seatpost',(0,Y0+0.03,F+0.16),(0.07,0.07,0.26),STEEL)
    box('rail',(0,Y0-0.48,F+0.04),(0.08,1.10,0.06),STEEL)
    for y in (0.20,-1.00): box('foot',(0,Y0+y,F+0.025),(0.70,0.07,0.05),STEEL)
    PY=Y0-OPT.get('rf_py',0.235); box('cpad',(0,PY,ZH+OPT.get('rf_pz',0.36)),(0.30,0.07,0.42),PAD); box('cpost',(0,PY-0.06,(F+ZH+0.20)/2),(0.06,0.06,ZH+0.20-F),STEEL)      # chest pad on a post from the rail
    YZ=ZH+OPT.get('rf_yz',0.98); box('yoke',(0,Y0+0.0,YZ),(0.46,0.06,0.06),STEEL); box('yarm',(0,(Y0-1.00+Y0)/2,YZ),(0.06,1.00,0.06),STEEL)      # pivots above the shoulders, carried from the stack
    hd={s:cyl('h'+s,(0,0,0),(0,0,0.16),RB,PAD) for s in 'LR'}; lv={s:beam('lv'+s,(0,0,0),(0,0,1),0.04,STEEL) for s in 'LR'}; piv={}
    def pose(p):
        e=smooth(p); reset(); spine(OPT.get('rf_lean',6)); rot('neck',R(-6),'X'); g={}
        for sgn,s in ((1,'L'),(-1,'R')):
            rot('clav'+s,R(-sgn*(4-14*e)),'Z')      # blades pull together as the arms open
            sh=PB['upper'+s].head.copy(); piv[s]=Vector((sh.x,sh.y,YZ)); th=R(OPT.get('rf_t0',-8)+OPT.get('rf_rng',96)*e); Rr=OPT.get('rf_r',0.56)
            w=sh+Vector((sgn*math.sin(th)*Rr,-math.cos(th)*Rr,-0.04))
            g[s]=arm(s,sgn,w,(sgn*math.cos(th),math.sin(th),-0.6),(-sgn*math.cos(th),-math.sin(th),0),sq=0.05)      # palms in at the front, forward at the sides
        sit(F); return dict(g=g)
    def update(st_,p):
        for sgn,s in ((1,'L'),(-1,'R')):
            gp=st_['g'][s]; ka=KA[s]; ka=ka if ka.z>0 else -ka; setcyl(hd[s],gp-ka*0.08,gp+ka*0.08)
            setbeam(lv[s],piv[s],gp+ka*0.08)
        st.set(0.30*smooth(p))
    return dict(F=F,pose=pose,update=update,cam=tuple(OPT.get('rf_cam',((2.35,Y0+2.55,F+1.85),(0.0,Y0-0.10,F+1.05),50))))

@ex
def machine_preacher_curl():
    # Machine_Preacher_Curls: sitting at a preacher-curl machine, backs of the upper arms on the pad, underhand grip on the handle of a
    # lever that turns about the elbows; curl the handle up with the upper arms on the pad, lower back
    OPT.setdefault('pronfix',1)
    PZ=0.60; YH=Y0
    activate(('biceps brachii','brachialis'),('brachioradialis','flexor carpi','pronator teres'))
    box('seat',(0,YH+0.06,PZ-0.16),(0.36,0.32,0.08),PAD); box('spost',(0,YH+0.06,(PZ-0.20)/2),(0.07,0.07,PZ-0.20),STEEL); box('base',(0,YH+0.06,0.03),(0.50,0.40,0.06),STEEL)
    hb=cyl('mhb',(0,0,0),(0.1,0,0),RB,KNURL); lv={s:beam('mlv'+s,(0,0,0),(0,0,1),0.035,STEEL) for s in 'LR'}; built={}
    U=Vector((0,-0.72,-0.69)).normalized(); V=Vector((0,-0.69,0.72)).normalized()      # as preacher_curl: upper arm down the pad
    XL=OPT.get('mp_xl',0.34)      # levers outside the hands
    def pose(p):
        e=smooth(p); reset(); rot('pelvis',R(-2),'X'); move('pelvis',(0,YH,PZ)); spine(OPT.get('pc_lean',14)); rot('neck',R(-10),'X')
        for sgn,s in ((1,'L'),(-1,'R')): leg(s,sgn,(sgn*0.17,YH-0.36,0.068),(0,0,1))
        th=R(OPT.get('pc_t0',16)+OPT.get('pc_rng',110)*e); g={}; els={}
        for sgn,s in ((1,'L'),(-1,'R')):
            sh=PB['upper'+s].head.copy(); u=(U+Vector((sgn*0.10,0,0))).normalized(); E_=sh+u*PB['upper'+s].bone.length
            f=U*math.cos(th)+V*math.sin(th); lf_=(PB['fore3'+s].bone.tail_local-PB['fore1'+s].bone.head_local).length
            pd=V*math.cos(th)-U*math.sin(th); mid_=(sh+E_+f*lf_)/2
            g[s]=arm(s,sgn,E_+f*(lf_+0.075),E_-mid_,pd,sq=0.0,bar=(1,0,0),curl=CURL_RING); els[s]=E_
        if 'pad' not in built:      # pad under the upper arms, lever pivot on the elbow line in front of the pad
            m=(els['L']+els['R'])/2; nd=Vector((0,0.69,-0.72)).normalized(); c=m-U*0.08+nd*OPT.get('pc_pad',0.085)
            box('ppad',tuple(c),(0.52,0.07,0.36),PAD,(R(-46),0,0))
            for sx in (1,-1):
                box('ppost',(sx*0.30,c.y,(c.z-0.04)/2),(0.05,0.05,c.z-0.04),STEEL); box('pfoot',(sx*0.30,c.y,0.025),(0.08,0.40,0.05),STEEL); box('pstub',(sx*0.285,c.y,c.z-0.03),(0.05,0.05,0.05),STEEL)
                pv=Vector((sx*XL,m.y,m.z)); cyl('cam',(sx*(XL+0.02),m.y,m.z),(sx*(XL+0.07),m.y,m.z),0.09,STEEL)      # weight cam on the pivot
                box('mpost',(sx*(XL+0.05),m.y-0.02,(m.z-0.09)/2),(0.05,0.05,m.z-0.09),STEEL)
            built['pad']=c; built['m']=m
        return dict(g=g)
    def update(st_,p):
        g=st_['g']; c=(g['L']+g['R'])/2; m=built['m']
        hL=Vector((XL,c.y,c.z)); hR=Vector((-XL,c.y,c.z)); setcyl(hb,hR,hL)
        for sgn,s,h in ((1,'L',hL),(-1,'R',hR)): setbeam(lv[s],Vector((sgn*XL,m.y,m.z)),h)
    return dict(F=0.0,pose=pose,update=update,cam=tuple(OPT.get('mp_cam',((2.45,YH-1.65,1.45),(0.0,YH-0.30,0.85),40))))

@ex
def incline_cable_chest_press():
    # Incline_Cable_Chest_Press: lying back on an incline bench between two towers with low pulleys, handles beside the chest, upper
    # arms ~45 deg from the torso, elbows bent ~90; press the handles together up over the upper chest until the arms are straight
    OPT.setdefault('pronfix',1)
    activate(('clavicular head of pectoralis major','sternocostal head of pectoralis major'),('triceps brachii','clavicular part of&deltoid','serratus anterior'))
    A=OPT.get('ic_a',35); ST=0.45; PZ=ST+0.13; YH=Y0; PH=Vector((0,YH,PZ)); incline_bench(PH,ST,A)
    ZP=OPT.get('ic_zp',0.42); st={}; pp={}
    for sx in (1,-1): st[sx],pp[sx]=_side_tower(sx,YH+OPT.get('ic_ty',0.30),ZP)
    a=R(A); t=Vector((0,math.cos(a),math.sin(a))); f=Vector((0,-math.sin(a),math.cos(a)))      # t: torso up the bench, f: out of the chest
    def pose(p):
        e=smooth(p); _incline_seat(YH,PZ,A); rot('neck',R(-6),'X'); g={}
        for sgn,s in ((1,'L'),(-1,'R')):
            sh=PB['upper'+s].head.copy(); sx_=Vector((sh.x,0,0))
            lo=sh-sx_+Vector((sgn*OPT.get('ic_lx',0.31),0,0))+f*OPT.get('ic_f0',0.17)-t*0.10
            hi=sh-sx_+Vector((sgn*0.12,0,0))+f*OPT.get('ic_reach',0.53)-t*0.04
            g[s]=arm(s,sgn,lo.lerp(hi,e),Vector((sgn*1.0,0,0))+t*0.4-f*0.6,-f,sq=0.04)      # elbows out and down toward the floor
        return dict(g=g)
    return dict(F=-0.005,pose=pose,update=_two_handles(st,pp,0.6),cam=tuple(OPT.get('ic_cam',((2.35,YH-2.45,1.55),(0.0,YH+0.10,0.90),40))))

def _row_station(YH,BT,PZ_,fy=0.68):
    """low-row station: long seat, foot plate, stack in front with the pulley at height PZ_"""
    flat_bench(YH+0.45,BT,L=1.10); ty=YH-1.10; st=Stack(ty,0.0,1.6); PP=Vector((0,ty+0.13,PZ_)); pulley(tuple(PP))
    box('fplate',(0,YH-fy,0.20),(0.50,0.06,0.40),STEEL,(R(-15),0,0)); return st,PP

def _row_sit(YH,BT,lean=2):
    reset(); rot('pelvis',R(-4),'X'); move('pelvis',(0,YH,BT+0.12)); spine(lean); rot('neck',R(-4),'X')
    for sgn,s in ((1,'L'),(-1,'R')): leg(s,sgn,(sgn*0.16,YH-0.52,0.30),(sgn*0.3,-0.4,1.0),(sgn*0.05,-0.40,0.92))      # feet on the plate, knees soft

@ex
def seated_one_arm_cable_row():
    # Seated_One-arm_Cable_Pulley_Rows: sitting at a low-row station, feet on the plate, torso upright; one handle in the left hand,
    # arm straight forward, palm down; row it to the side of the waist, elbow tight to the body, turning the palm in; the right hand
    # rests on the waist
    OPT.setdefault('pronfix',1); OPT.setdefault('wh_z',0.24); OPT.setdefault('wh_x',0.15)      # seated: the free hand on the waist above the thigh root
    activate(('latissimus dorsi','teres major','rhomboid'),('transverse part of&trapezius','scapular spinal part of deltoid','biceps brachii','brachialis','brachioradialis'))
    BT=0.40; YH=Y0+0.05; st,PP=_row_station(YH,BT,OPT.get('so_pz',0.75)); hdl=cyl('dh',(0,0,0),(0,0,0.12),RB,PAD); c1=cable((0,0,0),(0,0,1))
    def pose(p):
        e=smooth(p); _row_sit(YH,BT,OPT.get('so_lean',0)); g={}
        rot('chest',R(OPT.get('so_rot',-10)*(1-e)),'Z')      # the working shoulder reaches forward at the start
        sh=PB['upperL'].head.copy()
        lo=Vector((0.12,sh.y-OPT.get('so_reach',0.53),sh.z-0.20)); hi=Vector((OPT.get('so_hx',0.23),sh.y+0.0,sh.z-OPT.get('so_hz',0.33)))
        pd=Vector((0,0,-1)).lerp(Vector((-1,0,0)),e).normalized()      # palm down -> palm in
        g['L']=arm('L',1,lo.lerp(hi,e),(0.25,1.0,-0.4),pd,sq=0.04)
        _waist_hand('R',-1)
        return dict(g=g)
    return dict(F=0.0,pose=pose,update=_dhandle_upd(st,PP,hdl,c1,'L',0.8),cam=tuple(OPT.get('so_cam',((2.55,YH-1.35,1.30),(0.0,YH-0.45,0.75),40))))

@ex
def low_pulley_row_to_neck():
    # Low_Pulley_Row_To_Neck: sitting at a low-row station with a rope, back almost vertical, arms straight forward, overhand grip; raise
    # the elbows and pull the rope to the neck until the hands are almost by the ears, elbows out to the sides, return
    OPT.setdefault('pronfix',1)
    activate(('scapular spinal part of deltoid','descending part of trapezius','transverse part of&trapezius','rhomboid'),('acromial part of deltoid','infraspinatus','teres minor','biceps brachii','brachialis'))
    BT=0.40; YH=Y0+0.05; st,PP=_row_station(YH,BT,OPT.get('rn_pz',0.70)); rp=_rope(); c1=cable((0,0,0),(0,0,1)); L0=[None]
    def pose(p):
        e=smooth(p); _row_sit(YH,BT,OPT.get('rn_lean',-2)); g={}
        for sgn,s in ((1,'L'),(-1,'R')):
            sh=PB['upper'+s].head.copy(); lo=Vector((sgn*0.07,sh.y-OPT.get('rn_reach',0.55),sh.z-0.06)); hi=Vector((sgn*0.15,sh.y-OPT.get('rn_hy',0.12),sh.z+OPT.get('rn_hz',0.13)))
            g[s]=arm(s,sgn,lo.lerp(hi,e),(sgn*1.0,0.3,0.25),(0,1,-0.2),sq=0.04,tw=R(OPT.get('rn_tw',150)))      # overhand, elbows out and up
        return dict(g=g)
    def update(st_,p):
        g=st_['g']; m=(g['L']+g['R'])/2; kn=m+(PP-m).normalized()*OPT.get('rn_knot',0.22)
        for sgn,s in ((1,'L'),(-1,'R')): setcyl(rp[s],g[s]+(g[s]-kn).normalized()*0.04,kn)
        setcyl(c1,kn,PP); L=(PP-kn).length
        if L0[0] is None: L0[0]=L
        st.set(max(0.0,(L-L0[0])*0.8))
    return dict(F=0.0,pose=pose,update=update,cam=tuple(OPT.get('rn_cam',((2.55,YH-1.35,1.35),(0.0,YH-0.45,0.85),40))))

def _overhead_ext(s,sgn,u,bk,th,inx,tw=None):
    """upper arm still along u; forearm folds from u toward bk by th; palms face forward at the top (overhand bar)"""
    lu,lf=_arm_len(); sh=PB['upper'+s].head.copy(); E_=sh+(u+Vector((-sgn*inx,0,0))).normalized()*lu
    f=(u*math.cos(th)+bk*math.sin(th)+Vector((-sgn*0.05,0,0))).normalized(); pd=u*math.sin(th)-bk*math.cos(th)
    return _pin_arm(s,sgn,E_,f,lf,pd,sq=0.0,bend=bk,bar=(1,0,0),curl=CURL_RING,tw=tw)

def _behind(u,fw):
    bk=u.cross(Vector((1,0,0))).normalized()
    if bk.dot(fw)>0: bk=-bk
    return (bk-bk.dot(u)*u).normalized()

@ex
def standing_overhead_bb_tri_ext():
    # Standing_Overhead_Barbell_Triceps_Extension: standing, barbell overhead on straight arms, overhand grip narrower than the shoulders,
    # upper arms by the head; lower the bar in a half circle behind the head until the forearms touch the biceps, extend back up
    OPT.setdefault('pronfix',1)
    OPT.setdefault('hinge',1); OPT.setdefault('sx_tw',184)      # the free twist sat on the 172 clamp and the bar crossed the palms 25-74 deg (kadbg); fixed forearm with the humerus rolling keeps it ~10 deg
    activate(('long head of triceps brachii','lateral head of triceps brachii','medial head of triceps brachii'),('anconeus',))
    bb=barbell(0.12,0.62,1)
    def pose(p):
        e=smooth(p); reset(); stand_legs(); rot('neck',R(OPT.get('sx_neck',8)),'X'); g={}
        Tc=tf('chest').to_3x3(); up=(Tc@Vector((0,0,1))).normalized(); fw=(Tc@Vector((0,-1,0))).normalized()
        u=(up-fw*OPT.get('sx_ub',0.08)).normalized(); bk=_behind(u,fw); th=R(OPT.get('sx_t0',20)+OPT.get('sx_rng',106)*e)
        for sgn,s in ((1,'L'),(-1,'R')): g[s]=_overhead_ext(s,sgn,u,bk,th,OPT.get('sx_in',0.10),tw=R(OPT['sx_tw']) if OPT.get('sx_tw') is not None else None)
        return dict(g=g)
    return dict(F=0.0,pose=pose,update=upd_bar(bb),cam=tuple(OPT.get('sx_cam',((2.65,Y0-2.25,1.55),(0.0,Y0+0.05,1.32),44))))

def _short_incline(PH,ST,A,L):
    """incline bench whose back pad ends at the upper back (length L): the bar can pass behind the head above it"""
    a=R(A); t=Vector((0,math.cos(a),math.sin(a))); n=Vector((0,math.sin(a),-math.cos(a)))
    box('seat',(0,PH.y+0.01,ST-0.045),(0.30,0.32,0.08),PAD,(R(3),0,0))
    c=PH+n*0.162+t*(L/2); box('back',c,(0.29,L,0.08),PAD,(a,0,0)); box('spine',c+n*0.07,(0.07,L-0.06,0.05),STEEL,(a,0,0))
    hi=c+n*0.07+t*(L/2-0.08); box('hpost',(0,hi.y,hi.z/2),(0.06,0.06,hi.z),STEEL); box('spost',(0,PH.y-0.02,(ST-0.08)/2),(0.06,0.06,ST-0.08),STEEL)
    for y in (PH.y-0.10,hi.y): box('foot',(0,y,0.025),(0.50,0.06,0.05),STEEL)
    box('rail',(0,(PH.y-0.10+hi.y)/2,0.03),(0.07,hi.y-PH.y+0.10,0.05),STEEL)

@ex
def incline_bb_tri_ext():
    # Incline_Barbell_Triceps_Extension: lying back on a 45-75 deg incline bench, barbell overhead on straight arms in line with the
    # torso, overhand grip a little narrower than the shoulders; lower it in a half circle behind the head, extend back up
    OPT.setdefault('pronfix',1)
    activate(('long head of triceps brachii','lateral head of triceps brachii','medial head of triceps brachii'),('anconeus',))
    A=OPT.get('it_a',55); ST=0.45; PZ=ST+0.13; YH=Y0; _short_incline(Vector((0,YH,PZ)),ST,A,OPT.get('it_l',0.60)); bb=barbell(0.12,0.62,1)
    def pose(p):
        e=smooth(p); _incline_seat(YH,PZ,A); rot('neck',R(OPT.get('it_neck',6)),'X'); g={}
        Tc=tf('chest').to_3x3(); up=(Tc@Vector((0,0,1))).normalized(); fw=(Tc@Vector((0,-1,0))).normalized()
        u=(up+fw*OPT.get('it_uf',0.40)).normalized(); bk=_behind(u,fw); th=R(OPT.get('it_t0',22)+OPT.get('it_rng',104)*e)
        for sgn,s in ((1,'L'),(-1,'R')): g[s]=_overhead_ext(s,sgn,u,bk,th,OPT.get('it_in',0.08))
        return dict(g=g)
    return dict(F=0.0,pose=pose,update=upd_bar(bb),cam=tuple(OPT.get('it_cam',((2.85,YH-1.35,1.55),(0.0,YH+0.25,1.05),40))))

@ex
def cable_incline_tri_ext():
    # Cable_Incline_Triceps_Extension: lying back on an incline bench with the head toward a high pulley, straight bar in a narrow overhand
    # grip, elbows tucked by the sides and the hands up by the shoulders; extend the elbows to push the bar down toward the thighs
    OPT.setdefault('pronfix',1)
    activate(('long head of triceps brachii','lateral head of triceps brachii','medial head of triceps brachii'),('anconeus',))
    A=OPT.get('ci_a',30); ST=0.45; PZ=ST+0.13; YH=Y0; incline_bench(Vector((0,YH,PZ)),ST,A)
    ty=YH+OPT.get('ci_ty',1.20); H=2.25; st=Stack(ty,0.0,H); PP=Vector((0,ty-0.20,OPT.get('ci_pz',2.20))); pulley(tuple(PP)); beam('hiarm',(0,ty,PP.z+0.075),(0,ty-0.20,PP.z+0.075),0.05,STEEL)
    bar=cyl('cbar',(-0.22,0,0),(0.22,0,0),RB,KNURL); c1=cable((0,0,0),(0,0,1))
    def pose(p):
        e=smooth(p); _incline_seat(YH,PZ,A); rot('neck',R(-4),'X'); g={}
        Tc=tf('chest').to_3x3(); up=(Tc@Vector((0,0,1))).normalized(); fw=(Tc@Vector((0,-1,0))).normalized()
        al=R(OPT.get('ci_al',35)); th=R(OPT.get('ci_t0',14)+OPT.get('ci_rng',112)*(1-e))      # p=0: elbows bent, hands by the shoulders
        for sgn,s in ((1,'L'),(-1,'R')):
            u=(-up*math.cos(al)+fw*math.sin(al)+Vector((sgn*0.06,0,0))).normalized(); w=(fw-fw.dot(u)*u).normalized()      # upper arm down the side, a little forward
            lu,lf=_arm_len(); sh=PB['upper'+s].head.copy(); E_=sh+u*lu
            f=(u*math.cos(th)+w*math.sin(th)+Vector((-sgn*0.07,0,0))).normalized(); pd=u*math.sin(th)-w*math.cos(th)
            g[s]=_pin_arm(s,sgn,E_,f,lf,pd,sq=0.04,bend=w,bar=(1,0,0))
        return dict(g=g)
    cu=_cable_upd(st,PP,c1,lambda st_:(st_['g']['L']+st_['g']['R'])/2)
    def update(st_,p):
        g=st_['g']; c=(g['L']+g['R'])/2; ax=(g['L']-g['R']).normalized(); setcyl(bar,c-ax*0.22,c+ax*0.22); cu(st_,p)
    return dict(F=0.0,pose=pose,update=update,cam=tuple(OPT.get('ci_cam',((2.65,YH-1.05,1.45),(0.0,YH+0.35,0.95),40))))

@ex
def pulldown_behind_neck():
    # Wide-Grip_Pulldown_Behind_The_Neck: sitting at a lat-pulldown machine, thighs under the pads, wide overhand grip, torso upright and
    # head a little forward; pull the bar down behind the head to the base of the neck, let it back up
    F=ZH-0.445; ty=Y0-1.05; H=2.25
    activate(('latissimus dorsi','teres major','rhomboid','ascending part of&trapezius','transverse part of&trapezius'),
             ('biceps brachii','brachialis','brachioradialis','scapular spinal part of deltoid','infraspinatus','teres minor'))
    box('seat',(0,Y0+0.03,F+0.31),(0.36,0.40,0.07),PAD); box('seatpost',(0,Y0+0.03,F+0.16),(0.07,0.07,0.26),STEEL)
    box('rail',(0,Y0-0.50,F+0.04),(0.08,1.30,0.06),STEEL)
    for y in (0.20,-1.05): box('foot',(0,Y0+y,F+0.025),(0.62,0.07,0.05),STEEL)
    for sx in (1,-1): cyl('roll',(sx*0.05,Y0-0.27,ZH+0.115),(sx*0.26,Y0-0.27,ZH+0.115),0.055,PAD)
    cyl('rollbar',(-0.26,Y0-0.27,ZH+0.115),(0.26,Y0-0.27,ZH+0.115),0.014,STEEL); box('rollpost',(0,Y0-0.27,(F+0.07+ZH+0.115)/2),(0.05,0.05,ZH+0.115-F-0.07),STEEL)
    st=Stack(ty,F,H); py=Y0+OPT.get('bn_py',0.10); pz=F+H-0.11      # pulley a little behind the head: the cable stays clear of it
    beam('arm',(0,ty,F+H),(0,py+0.10,F+H),0.07,STEEL); pulley((0,py,pz)); cable((0,py-0.055,pz+0.055),(0,ty,pz+0.055))
    bar=cyl('bar',(-0.62,0,0),(0.62,0,0),RB,STEEL); gL=cyl('gl',(0,0,0),(0.14,0,0),RB,PAD); gR=cyl('gr',(0,0,0),(0.14,0,0),RB,PAD); c1=cable((0,0,0),(0,0,1))
    Z0=ZH+1.02; Z1=ZH+OPT.get('pn_z1',0.62); HX=OPT.get('pn_hx',0.42)
    def pose(p):
        reset(); spine(2*p); rot('neck',R(4+OPT.get('pn_neck',18)*p),'X'); rot('head',R(4*p),'X')
        bz=Z0+(Z1-Z0)*p; by=Y0+0.02+OPT.get('pn_by',0.12)*p; g={}
        for sgn,s in ((1,'L'),(-1,'R')):
            rot('clav'+s,R(-sgn*(14-20*p)),'Y')
            leg(s,sgn,(sgn*0.12,Y0-0.40,F+0.065),(0,0,1))
            g[s]=arm(s,sgn,(sgn*HX,by,bz),(sgn*1.0,0.25+0.2*p,-0.25-0.5*p),(0,-1,0),sq=0.05*p,bar=(1,0,0))
        return dict(g=g,b=(g['L']+g['R'])/2)
    z_top=[None]
    def update(st_,p):
        b=st_['b']; gl,gr=st_['g']['L'],st_['g']['R']; ax=(gl-gr).normalized()
        setcyl(bar,b-ax*0.62,b+ax*0.62); setcyl(gL,gl-ax*0.07,gl+ax*0.07); setcyl(gR,gr-ax*0.07,gr+ax*0.07); setcyl(c1,b,(0,py,pz))
        if z_top[0] is None: z_top[0]=b.z
        st.set(max(0.0,z_top[0]-b.z))
    return dict(F=F,pose=pose,update=update,cam=tuple(OPT.get('pn_cam',((2.45,Y0+2.55,F+1.75),(0.0,Y0-0.10,F+1.02),49))))

@ex
def cable_palms_up_wrist_curl():
    # Seated_Two-Arm_Palms-Up_Low-Pulley_Wrist_Curl: bench in front of a low pulley with a straight bar; sitting, forearms on the thighs,
    # wrists over the knees, palms up; lower the bar as far as possible, curl it up with the wrists only
    return _wrist_curl(True,cab=True)
