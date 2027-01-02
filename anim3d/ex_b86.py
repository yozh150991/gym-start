# batch 86: cable and machine work with one arm, rope extension on an incline bench, Smith press on a steep bench (library of 965, exercises added 2026-12-24)
@ex
def incline_cable_rope_triceps():
    # Incline_Bench_Seated_Cable_Rope_Triceps_Extension: back on a steep bench turned away from a high pulley, the rope behind the head; push it forward and down until the arms are straight
    OPT.setdefault('pronfix',1); A=58; ST=0.45; PZ=ST+0.13; YH=Y0; _short_incline(Vector((0,YH,PZ)),ST,A,0.62); ty=YH+1.45; H=2.25; st=Stack(ty,0.0,H); PP=Vector((0,ty-0.20,2.12)); pulley(tuple(PP)); beam('hiarm',(0,ty,PP.z+0.075),(0,ty-0.20,PP.z+0.075),0.05,STEEL); rp=_rope(); c1=cable((0,0,0),(0,0,1)); L0=[None]
    activate(('long head of triceps brachii','lateral head of triceps brachii','medial head of triceps brachii'),('anconeus',))
    def pose(p):
        e=smooth(p); _incline_seat(YH,PZ,A); rot('neck',R(10),'X'); g={}; b=R(62-76*e); u=Vector((0,-math.cos(b),math.sin(b))); bk=Vector((0,math.sin(b),math.cos(b))); th=R(118-108*e); lu,lf=_arm_len()
        for sgn,s in _XS: sh=PB['upper'+s].head.copy(); f=(u*math.cos(th)+bk*math.sin(th)+Vector((-sgn*0.03*(1-e),0,0))).normalized(); g[s]=_pin_arm(s,sgn,sh+(u+Vector((-sgn*0.07,0,0))).normalized()*lu,f,lf,(-sgn,0,0),sq=0.0,bend=bk)
        return dict(g=g)
    def update(st_,p):
        g=st_['g']; m=(g['L']+g['R'])/2; d=(PP-m).normalized(); kn=m+d*0.20
        for s in 'LR': setcyl(rp[s],g[s]+(g[s]-kn).normalized()*0.04,kn)
        setcyl(c1,kn,PP); L=(PP-kn).length
        if L0[0] is None: L0[0]=L
        st.set(max(0.0,(L-L0[0])*0.8))
    return dict(F=0.0,pose=pose,update=update,cam=tuple(OPT.get('icr_cam',((3.05,YH-1.25,1.65),(0.0,YH+0.42,1.05),35))))
@ex
def single_arm_lateral_cable_curl():
    # Single_Arm_Lateral_Cable_Curl: a low pulley on the right, the right hand on the upright, the handle in the left hand with the elbow a little out to the side; curl to the shoulder
    OPT.setdefault('pronfix',1); activate(('short head of biceps brachii&left','long head of biceps brachii&left','brachialis&left'),('brachioradialis&left','flexor carpi&left')); st,pp=_side_tower(-1,Y0-0.34,0.13,X=0.92); hdl=cyl('dh',(0,0,0),(0.12,0,0),RB,PAD); c1=cable((0,0,0),(0,0,1))
    def pose(p):
        e=smooth(p); reset(); spine(2); stand_legs(); g={}; lu,lf=_arm_len(); sh=PB['upperL'].head.copy(); u=Vector((0.30,-0.10,-0.95)).normalized(); w=Vector((0.10,-0.95,0.14)); w=(w-u*w.dot(u)).normalized(); th=R(16+114*e); f=(u*math.cos(th)+w*math.sin(th)).normalized(); pd=(w*math.cos(th)-u*math.sin(th)).normalized()
        g['L']=_pin_arm('L',1,sh+u*lu,f,lf,pd,sq=0.04,bend=w,bar=(1,0,0)); sR=PB['upperR'].head.copy(); arm('R',-1,Vector((pp.x,pp.y+0.10,sR.z-0.24)),(-0.4,0.8,-0.6),(0,-1,0),bar=(0,0,1)); return dict(g=g)
    return dict(F=-0.005,pose=pose,update=_dhandle_upd(st,pp,hdl,c1),cam=tuple(OPT.get('slc_cam',((1.35,Y0-3.15,1.40),(-0.16,Y0-0.10,0.98),37))))
@ex
def single_arm_cable_curl_across():
    # Single_Arm_Cable_Curl_Across_Body: a high pulley on the working side, a cuff on the left wrist, the arm down by the side; curl the forearm across the body toward the right shoulder
    OPT.setdefault('pronfix',1); activate(('short head of biceps brachii&left','long head of biceps brachii&left','brachialis&left'),('brachioradialis&left','flexor carpi&left','pronator teres left')); st,pp=_side_tower(1,Y0-0.06,1.92,X=1.02); cuff=cyl('cuff',(0,0,0),(0,0,0.05),0.042,PAD); c1=cable((0,0,0),(0,0,1)); L0=[None]
    def pose(p):
        e=smooth(p); reset(); spine(2); stand_legs(); lu,lf=_arm_len(); sh=PB['upperL'].head.copy(); u=Vector((0.15,-0.10,-1.0)).normalized(); w=Vector((-0.66,-0.75,0.0)); w=(w-u*w.dot(u)).normalized(); th=R(14+112*e); f=(u*math.cos(th)+w*math.sin(th)).normalized(); pd=(w*math.cos(th)-u*math.sin(th)).normalized()
        _pin_arm('L',1,sh+u*lu,f,lf,pd,sq=0.0,bend=w,curl=CURL_RING); _waist_hand('R',-1); return dict(w=PB['hand'+'L'].head.copy(),f=f)
    def update(st_,p):
        w,f=st_['w'],st_['f']; c=w-f*0.035; setcyl(cuff,c-f*0.025,c+f*0.025); d=(pp-c); d=(d-f*d.dot(f)).normalized(); m=c+d*0.044; setcyl(c1,m,pp); L=(pp-m).length
        if L0[0] is None: L0[0]=L
        st.set(max(0.0,(L-L0[0])*0.8))
    return dict(F=-0.005,pose=pose,update=update,cam=tuple(OPT.get('sac_cam',((-1.25,Y0-3.25,1.50),(0.20,Y0-0.05,1.05),36))))
@ex
def single_arm_kneeling_cable_row():
    # Single_Arm_Kneeling_Cable_Row: left knee on the floor, right foot in front, the right hip against the end of a bench; neutral grip, pull the handle to the side of the trunk
    OPT.setdefault('pronfix',1); activate(('latissimus dorsi&left','teres major&left'),('rhomboid major left','rhomboid minor left','transverse part of trapezius left','scapular spinal part of deltoid&left','biceps brachii&left','brachialis&left')); X0=0.17; ty=Y0-1.55; H=2.05; st=Stack(ty,0.0,H,x0=X0); PP=Vector((X0,ty+0.13,0.86)); box('car',(X0,ty+0.05,PP.z),(0.10,0.10,0.12),STEEL); pulley(tuple(PP)); box('mat',(0.10,Y0+0.20,0.006),(0.55,0.95,0.012),MATM,None,0.003); bench_x(-0.80,Y0+0.10,0.46,L=1.10,W=0.30); hdl=cyl('dh',(0,0,0),(0.12,0,0),RB,PAD); c1=cable((0,0,0),(0,0,1))
    def pose(p):
        e=smooth(p); _half_kneel('L',lean=5,cv=1.0,front=0.38,wx=0.12,fx=0.15,dy=-0.015,ky=0.0,nk=-2); _clav('L',1,-8+22*e,0); g={}; sh=PB['upperL'].head.copy(); d=(PP-sh).normalized(); lo=sh+d*0.560; hi=sh+Vector((0.055,-0.045,-0.345)); w=lo.lerp(hi,e)+Vector((0.02,0,-0.03))*math.sin(math.pi*e); g['L']=arm('L',1,w,Vector((0.30,1.0,-0.35)),(-1,0,0),sq=0.04)
        k=PB['shinR'].head.copy(); h=PB['thighR'].head.copy(); q=h.lerp(k,0.72)+Vector((0.0,0,0.128)); arm('R',-1,q+Vector((0.0,0.085,0.015)),(-0.8,0.6,0.1),(0,0,-1),curl=(0.15,0.22,0.16),grab=False); _orient('R',Vector((0.10,-1,(k-h).normalized().z*0.5)),Vector((0,0,-1))); return dict(g=g)
    return dict(F=0.0,pose=pose,update=_dhandle_upd(st,PP,hdl,c1,s='L'),cam=tuple(OPT.get('skr_cam',((2.55,Y0+1.85,1.45),(0.0,Y0-0.45,0.72),37))))
@ex
def single_arm_reverse_pec_deck():
    # Single_Arm_Reverse_Pec_Deck_Rear_Delt_Fly: sitting sideways on a pec deck, the right side to the pad, the right hand on the frame; the left handle goes from the front out and back in an arc
    OPT.setdefault('pronfix',1); F=ZH-0.445; activate(('scapular spinal part of deltoid&left',),('infraspinatus&left','teres minor&left','rhomboid major left','rhomboid minor left','transverse part of trapezius left','acromial part of deltoid&left')); XS_=-0.98; st=Stack(Y0+0.05,F,1.95,x0=XS_)
    box('seat',(0,Y0+0.03,F+0.31),(0.40,0.38,0.07),PAD); box('seatpost',(0,Y0+0.03,F+0.16),(0.07,0.07,0.26),STEEL); box('rail',(-0.45,Y0+0.03,F+0.04),(1.10,0.08,0.06),STEEL); [box('foot',(x,Y0+0.03,F+0.025),(0.07,0.70,0.05),STEEL) for x in (0.20,-0.98)]
    PX=-0.325; box('spad',(PX,Y0+0.06,ZH+0.36),(0.07,0.30,0.50),PAD); box('spost',(PX-0.065,Y0+0.06,(F+ZH+0.975)/2),(0.056,0.056,ZH+0.975-F),STEEL); YZ=ZH+0.98; box('yarm',((PX-0.065+0.20)/2,Y0+0.06,YZ),(0.20-PX+0.125,0.066,0.062),STEEL); box('ytie',((XS_+PX)/2,Y0+0.05,YZ-0.06),(PX-XS_,0.06,0.06),STEEL)
    cyl('rhh',(PX-0.03,Y0-0.16,ZH+0.24),(PX-0.03,Y0-0.16,ZH+0.42),RB,RUB); box('rhb',(PX-0.03,Y0-0.07,ZH+0.25),(0.03,0.20,0.03),STEEL); hd=cyl('hL',(0,0,0),(0,0,0.16),RB,PAD); lv=beam('lvL',(0,0,0),(0,0,1),0.04,STEEL); piv=[None]
    def pose(p):
        e=smooth(p); reset(); spine(3); rot('neck',R(-3),'X'); rot('clavL',R(-4+15*e),'Z'); g={}; sh=PB['upperL'].head.copy(); piv[0]=piv[0] or Vector((sh.x,Y0+0.03,YZ)); th=R(-24+114*e); w=Vector((piv[0].x,piv[0].y-0.02,sh.z-0.04))+Vector((math.sin(th)*0.555,-math.cos(th)*0.555,0)); g['L']=arm('L',1,w,(math.cos(th),math.sin(th),-0.6),(-math.cos(th),-math.sin(th),0),sq=0.05)
        arm('R',-1,(PX-0.03,Y0-0.16,ZH+0.33),(-0.5,0.6,-0.9),(-1,0,0) if False else (0,-1,0),bar=(0,0,1),sq=0.03); sit(F); return dict(g=g)
    def update(st_,p): gp=st_['g']['L']; ka=KA['L']; ka=ka if ka.z>0 else -ka; setcyl(hd,gp-ka*0.08,gp+ka*0.08); setbeam(lv,piv[0],gp+ka*0.08); st.set(0.30*smooth(p))
    return dict(F=F,pose=pose,update=update,cam=tuple(OPT.get('srp_cam',((2.35,Y0+2.45,F+1.85),(0.0,Y0-0.08,F+1.02),42))))
@ex
def smith_incline_shoulder_press():
    # Smith_Machine_Incline_Shoulder_Press: a steep incline bench in a Smith machine, the bar at the upper chest; press it straight up
    OPT.setdefault('so_A',66); OPT.setdefault('so_y',0.165); OPT.setdefault('so_lo',0.045); OPT.setdefault('so_hi',0.525); r=smith_ohp(); activate(('clavicular part of&deltoid','acromial part of&deltoid'),('clavicular head of pectoralis major','triceps brachii','serratus anterior','descending part of&trapezius')); r['cam']=tuple(OPT.get('sis_cam',((2.55,Y0-2.25,1.55),(0.0,Y0+0.12,1.02),37))); return r
