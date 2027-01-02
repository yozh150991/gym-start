# batch 81: floor work for the abdominals (library of 965, exercises added 2026-12-24)
_FBW=mat('fbw',(0.78,0.78,0.76),0.45)
def _fball(r=0.11):
    """light football"""
    b=_mball(r); b.name='fball'; b.data.materials.clear(); b.data.materials.append(_FBW); return b
def _arms_mat(YH,out=0.10,dy=0.47):
    """arms along the body, palms on the mat (lying on the back)"""
    for sgn,s in _XS: sh=PB['upper'+s].head.copy(); arm(s,sgn,(sh.x+sgn*out,sh.y-dy,0.052),(sgn*0.6,0.5,0.3),(0,0,-1),curl=FLAT,grab=False); _orient(s,Vector((sgn*0.12,-1,0)),Vector((0,0,-1)))
def _leg_line(s,sgn,a,x=0.03,flex=0.0,pt=0.55):
    """straight (or bent by flex) leg of a man lying on his back or sitting: a = angle of the thigh above level, toes pointed a little"""
    t=Vector((sgn*x,-math.cos(a),math.sin(a))).normalized(); b=a-flex; d=Vector((sgn*x*0.6,-math.cos(b),math.sin(b))).normalized(); aim('thigh'+s,t); aim('shin'+s,d); u=Vector((0,math.sin(b),math.cos(b))); aim('foot'+s,u*pt+d*(1-pt*0.45)); return d
def _roll_hips(c,piv='spine2'):
    """the lower body rolls up by c about the mid-back, the upper back stays on the mat"""
    upd(); pv=PB[piv].head.copy(); PB['pelvis'].matrix=Matrix.Translation(pv)@Matrix.Rotation(-c,4,'X')@Matrix.Translation(-pv)@PB['pelvis'].matrix; upd(); rot(piv,c,'X'); upd()
def _hands_behind(YH,dy=0.13,x=0.235,hd=(0.10,-1,0)):
    """palms on the mat behind the hips, fingers pointing to the hips"""
    for sgn,s in _XS: _palms_mat(s,sgn,(sgn*x,_shmid().y+dy,0.08),hd=(sgn*hd[0],hd[1],hd[2]),pole=(0.45,1.0,0.25))
@ex
def straight_leg_reverse_crunch():
    # Straight_Leg_Reverse_Crunch: straight legs up to the vertical, then the hips leave the mat and the feet go straight up; slowly down, heels just above the floor
    OPT.setdefault('pronfix',1); YH=Y0; floor_mat(YH+0.10); activate(('rectus abdominis','iliacus','psoas'),('external oblique','internal oblique','rectus femoris','tensor fasciae'))
    def pose(p):
        supine(0.142,YH); rot('neck',R(8),'X'); a=R(5+85*smooth(min(1.0,p/0.70))); c=R(34)*smooth(max(0.0,(p-0.50)/0.50)); _roll_hips(c)
        for sgn,s in _XS: _leg_line(s,sgn,a,0.02,R(3))
        _arms_mat(YH); return {}
    return dict(F=0.0,pose=pose,update=lambda st_,p:None,cam=tuple(OPT.get('slr_cam',((2.55,YH-1.65,1.25),(0.0,YH-0.02,0.50),42))))
@ex
def pike_sit_up():
    # Pike_Sit_Up: the straight legs stay vertical, arms overhead; curl up and reach the hands to the toes
    OPT.setdefault('pronfix',1); YH=Y0; floor_mat(YH+0.25,2.1); activate(('rectus abdominis',),('external oblique','internal oblique','iliacus','psoas','rectus femoris'))
    def pose(p):
        e=smooth(p); supine(0.142,YH); upd(); H0=(PB['thighL'].head+PB['thighR'].head)/2; supine(0.142,YH,R(OPT.get('pk_hip',20))*e); upd(); H1=(PB['thighL'].head+PB['thighR'].head)/2; move('pelvis',PB['pelvis'].head.copy()+(H0-H1)); upd()
        for b,k in (('spine1',6),('spine2',11),('spine3',13),('chest',9)): rot(b,R(k*e),'X')
        rot('neck',R(6+10*e),'X')
        for sgn,s in _XS: _leg_line(s,sgn,R(90),0.015,R(3))
        Tc=tf('chest'); via=Tc.to_3x3()@Vector((0,-1,0)); ft=(PB['toeL'].head+PB['toeR'].head)/2; sm=_shmid(); f1=math.atan2(ft.z-sm.z,ft.y-sm.y-0.02)
        for sgn,s in _XS:
            sh=PB['upper'+s].head.copy(); fi=f1*e; w=sh+Vector((sgn*(0.10*(1-e)-0.06*e),math.cos(fi)*0.57,math.sin(fi)*0.57)); w.z=max(w.z,0.06)
            arm(s,sgn,w,(sgn*0.8,0.0,-0.5),Vector((-sgn,0,0)),curl=FLAT,grab=False,via=via,tw=R(90))
        return {}
    return dict(F=0.0,pose=pose,update=lambda st_,p:None,cam=tuple(OPT.get('pks_cam',((2.55,YH-1.55,1.25),(0.0,YH+0.18,0.48),45))))
@ex
def double_crunch():
    # Double_Crunch: legs extended just above the floor, hands by the head; the knees come to the chest and the shoulders curl up together
    YH=Y0; floor_mat(YH+0.05,2.1); activate(('rectus abdominis','iliacus','psoas'),('external oblique','internal oblique','rectus femoris'))
    def pose(p):
        e=smooth(p); supine(0.142,YH); _roll_hips(R(12)*e,'spine1')
        for b,k in (('spine2',10),('spine3',13),('chest',10)): rot(b,R(2+k*e),'X')
        rot('neck',R(24+6*e),'X')
        for sgn,s in _XS: _leg_line(s,sgn,R(9+103*e),0.05,R(3+112*smooth(min(1.0,1.15*p))),0.55)
        for sgn,s in _XS: _hand_head(s,sgn)
        return {}
    return dict(F=0.0,pose=pose,update=lambda st_,p:None,cam=tuple(OPT.get('dbc_cam',((2.45,YH-1.55,1.30),(0.0,YH+0.0,0.32),44))))
@ex
def seated_leg_raise():
    # Seated_Leg_Raise: leaning back on the hands behind the hips, both straight legs up to hip height and a little higher, heels back to just above the floor
    OPT.setdefault('pronfix',1); YH=Y0+0.10; floor_mat(YH-0.12,1.9); activate(('rectus abdominis','iliacus','psoas'),('rectus femoris','external oblique','tensor fasciae','sartorius'))
    def pose(p):
        e=smooth(p); _sit(YH,-35,2,z=0.143); rot('neck',R(14),'X')
        for sgn,s in _XS: _leg_line(s,sgn,R(-2+36*e),0.03,R(3))
        _hands_behind(YH); return {}
    return dict(F=0.0,pose=pose,update=lambda st_,p:None,cam=tuple(OPT.get('slg_cam',((2.45,YH-1.65,1.20),(0.0,YH-0.14,0.36),41))))
@ex
def seated_leg_ups():
    # Seated_Leg_Ups: leaning back on the hands; one leg goes up straight while the other bends toward the chest, then they change (cycle)
    OPT.setdefault('pronfix',1); YH=Y0+0.10; floor_mat(YH-0.12,1.9); activate(('rectus abdominis','iliacus','psoas'),('rectus femoris','external oblique','tensor fasciae'))
    def pose(p):
        c=math.cos(2*math.pi*(p%1.0)); _sit(YH,-32,2,z=0.143); rot('neck',R(14),'X')
        for sgn,s in _XS: q=(1+sgn*c)/2; _leg_line(s,sgn,R(36*q+66*(1-q)),0.03,R(3+98*smooth(1-q)))
        _hands_behind(YH); return {}
    return dict(F=0.0,pose=pose,update=lambda st_,p:None,cam=tuple(OPT.get('slu_cam',((2.45,YH-1.65,1.20),(0.0,YH-0.14,0.38),41))))
@ex
def ball_in_and_outs():
    # Ball_In_And_Outs: leaning back on the hands, a ball clamped between the feet; knees to the chest and out again at a low angle
    OPT.setdefault('pronfix',1); YH=Y0+0.10; BR=0.11; floor_mat(YH-0.12,1.9); bl=_fball(BR); activate(('rectus abdominis','iliacus','psoas'),('rectus femoris','external oblique','adductor longus','adductor magnus','gracilis'))
    def pose(p):
        e=smooth(p); _sit(YH,-36+10*e,2+3*e,z=0.143); rot('neck',R(14),'X'); a=R(10+52*e); fx=R(4+98*e); b=a-fx
        for sgn,s in _XS:
            h=PB['thigh'+s].head.copy(); t=Vector((0,-math.cos(a),math.sin(a))); d=Vector((0,-math.cos(b),math.sin(b))); A=h+t*PB['thigh'+s].bone.length+d*PB['shin'+s].bone.length*0.99; A.x=sgn*OPT.get('bio_x',0.148); u=Vector((0,math.sin(b),math.cos(b))); leg(s,sgn,tuple(A),(sgn*0.25,-0.3,1.0),tuple(u*0.80+d*0.55+Vector((-sgn*0.10,0,0))))
        _hands_behind(YH); return dict(c=(PB['footL'].head+PB['footR'].head+PB['toeL'].head+PB['toeR'].head)/4)
    def update(st_,p): bl.location=st_['c']
    return dict(F=0.0,pose=pose,update=update,cam=tuple(OPT.get('bio_cam',((2.45,YH-1.65,1.20),(0.0,YH-0.16,0.36),42))))
@ex
def side_crunch():
    # Side_Crunch: on the right side, the lower arm stretched out in front; the upper knee and the upper elbow come toward each other
    OPT.setdefault('pronfix',1); activate(('external oblique&left','internal oblique&left'),('rectus abdominis','quadratus lumborum left','gluteus medius left','tensor fasciae latae left')); YH=Y0+0.05; box('mat',(-0.10,YH+0.02,0.006),(0.80,2.0,0.012),MATM,None,0.003); C_={}
    def pose(p):
        e=smooth(p); _on_side(YH,0.195+0.016*(1-e)); u=R(10+26*e)
        for b,k in (('spine1',0.22),('spine2',0.26),('spine3',0.26),('chest',0.26)): rot(b,u*k,'X')
        rot('neck',R(14-4*e),'X'); aim('thighR',(-0.05,-1.0,-0.05)); aim('shinR',(-0.05,-1.0,-0.05)); aim('footR',(-0.55,-0.83,-0.03)); aim('toeR',(-0.75,-0.65,0))
        t=Vector((-0.05,-math.cos(R(-9+2)),math.sin(R(-9)))).normalized().lerp(Vector((-0.34,-0.52,0.78)),e).normalized(); d=Vector((-0.05,-0.99,-0.16)).lerp(Vector((0.16,-0.86,-0.30)),e).normalized(); aim('thighL',t); aim('shinL',d); aim('footL',Vector((-0.55,-0.83,-0.12)).lerp(Vector((-0.45,-0.80,-0.35)),e)); aim('toeL',(-0.7,-0.68,-0.1))
        _hand_head('L',1); sh=PB['upperR'].head.copy()
        if 'H' not in C_: C_['H']=Vector((sh.x-0.44,sh.y+0.02,0.045))
        _flat_palm('R',-1,C_['H'],Vector((-1,0.15,0)).normalized(),Vector((0,0,-1)),lambda q:q.z-0.012-0.022,(0.0,-0.6,0.8),(0,0,-1),bar=(0,1,0)); return {}
    return dict(F=0.0,pose=pose,update=lambda st_,p:None,cam=tuple(OPT.get('scr_cam',((-2.6,YH-0.85,1.15),(-0.05,YH-0.02,0.34),39))))
@ex
def six_inch_hold_ball():
    # 6_Inch_Hold_With_Ball: on the back, a ball squeezed between the ankles; lift the straight legs about 15 cm and hold
    OPT.setdefault('pronfix',1); YH=Y0; BR=0.085; floor_mat(YH+0.0,2.1); bl=_fball(BR); activate(('rectus abdominis','iliacus','psoas'),('rectus femoris','external oblique','adductor longus','adductor magnus','gracilis'))
    def pose(p):
        e=smooth(min(1.0,p/0.55)); supine(0.142,YH); rot('neck',R(6),'X')
        for sgn,s in _XS: h=PB['thigh'+s].head.copy(); z=0.088+0.110*e; leg(s,sgn,(sgn*OPT.get('sih_x',0.118),h.y-math.sqrt(0.755**2-(z-h.z)**2-(abs(h.x)-0.118)**2),z),(sgn*0.05,0,1),(-sgn*0.02,-0.42,0.90))
        _arms_mat(YH); A=(PB['footL'].head+PB['footR'].head)/2; B=(PB['toeL'].head+PB['toeR'].head)/2; return dict(c=A.lerp(B,0.50)+Vector((0,0,0.0)))
    def update(st_,p): bl.location=st_['c']
    return dict(F=0.0,pose=pose,update=update,cam=tuple(OPT.get('sih_cam',((2.45,YH-1.85,1.15),(0.0,YH-0.05,0.18),42))))
@ex
def ball_on_knees_crunch():
    # Ball_On_Knees_Crunch: on the back, straight legs, a ball on the thighs just above the knees; curl the shoulder blades up with the hands reaching over the ball
    OPT.setdefault('pronfix',1); YH=Y0; BR=0.105; floor_mat(YH+0.05,2.1); bl=_fball(BR); activate(('rectus abdominis',),('external oblique','internal oblique'))
    def pose(p):
        e=smooth(p); supine(0.142,YH)
        for b,k in (('spine2',10),('spine3',13),('chest',10)): rot(b,R(k*e),'X')
        rot('neck',R(8+10*e),'X')
        for sgn,s in _XS: h=PB['thigh'+s].head.copy(); leg(s,sgn,(sgn*0.085,h.y-0.748,0.088),(sgn*0.05,0,1),(sgn*0.05,-0.42,0.90))
        h=(PB['thighL'].head+PB['thighR'].head)/2; k=(PB['shinL'].head+PB['shinR'].head)/2; c=h.lerp(k,OPT.get('bok_t',0.45)); c=Vector((0,c.y,c.z+OPT.get('bok_z',0.173)))
        for sgn,s in _XS:
            sh=PB['upper'+s].head.copy(); n=Vector((sgn*0.48,0.66-0.40*e,0.58+0.20*e)).normalized(); f=Vector((-sgn*0.10,-1.0,0.10-0.16*e)); f=(f-n*f.dot(n)*(0.25+0.75*e)).normalized(); T=c+n*(BR+0.014); W=T-f*(0.165-0.030*e); v=W-sh      # fingertips on the near side of the ball -> palms over its top
            for _ in range(6):      # fingertips rest on the surface, never inside the ball
                arm(s,sgn,sh+v.normalized()*min(0.500,v.length),(sgn*0.9,0.2,-0.1),(0,0.2,-1),curl=(0.12,0.18,0.10),grab=False); _orient(s,f,(Vector((-sgn*0.25,-0.1,-1))).lerp(-n,0.6*e+0.2)); upd()
                g=min(((PB[b+s].tail+PB[b+s].head*k)/(1+k)-c).length-BR-0.012 for b in ('index2','middle2','ring2') for k in (0,1)); g=min(g,min((PB[b+s].head-c).length-BR-0.014 for b in ('index2','middle2','ring2')))
                if g>-0.001: break
                v=v.normalized()*min(0.500,v.length)+Vector((0,0.3,0.95))*(-g*1.1)
        return dict(c=c)
    def update(st_,p): bl.location=st_['c']
    return dict(F=0.0,pose=pose,update=update,cam=tuple(OPT.get('bok_cam',((2.45,YH-1.55,1.25),(0.0,YH+0.02,0.24),43))))
@ex
def leg_open_and_raise():
    # Leg_Open_And_Raise: straight legs just above the floor open into a V and close, the knees come to the chest, the hips lift; back down and out (cycle)
    OPT.setdefault('pronfix',1); YH=Y0; floor_mat(YH+0.05,2.1); activate(('rectus abdominis','iliacus','psoas'),('rectus femoris','adductor longus','adductor magnus','gracilis','external oblique','gluteus medius'))
    def pose(p):
        t=p%1.0; sq=lambda a,b:smooth(max(0.0,min(1.0,(t-a)/(b-a)))); v=sq(0.0,0.17)*(1-sq(0.19,0.36)); k=sq(0.36,0.56)*(1-sq(0.80,1.0)); h=sq(0.53,0.67)*(1-sq(0.70,0.84)); supine(0.142,YH); rot('neck',R(8),'X'); _roll_hips(R(36)*h); b=R(34)*v
        for sgn,s in _XS:
            a=R(7+2*v+104*k+14*h); f=R(3+(112-8*h)*k); d=Vector((sgn*(math.sin(b)+0.03),-math.cos(b)*math.cos(a),math.sin(a))).normalized(); g=a-f; e_=Vector((sgn*(math.sin(b)+0.02),-math.cos(b)*math.cos(g),math.sin(g))).normalized(); aim('thigh'+s,d); aim('shin'+s,e_); aim('foot'+s,Vector((sgn*0.25*math.sin(b),math.sin(g),math.cos(g)))*0.55+e_*0.75)
        _arms_mat(YH); return {}
    return dict(F=0.0,pose=pose,update=lambda st_,p:None,cam=tuple(OPT.get('lor_cam',((2.35,YH-1.90,1.50),(0.0,YH-0.05,0.28),44))))
