# batch 84: band work on a chair and on the floor, L-sit, dumbbells on a bench (library of 965, exercises added 2026-12-24)
def _chair_y(yb,ST=0.47,W_=0.42,D_=0.42,H=0.92,face=-1):
    """plain chair in the middle of the picture: back rest at y = yb, the seat (top at ST) reaches from it toward face*y"""
    W=mat('wood',(0.42,0.27,0.15),0.6); yf=yb+face*(D_-0.035)
    for x in (-1,1):
        for y,h in ((yb,H),(yf,ST-0.03)): box('chl',(x*(W_/2-0.02),y,h/2),(0.035,0.035,h),W)
    box('chs',(0,(yb+yf)/2,ST-0.015),(W_,D_+0.006,0.03),W); box('cht',(0,yb,H-0.018),(W_+0.004,0.042,0.064),W); box('chm',(0,yb,0.70),(W_-0.06,0.02,0.08),W)
@ex
def seated_banded_shoulder_press():
    # Seated_Banded_Shoulder_Press: sitting tall on a chair, the band under the seat, its ends at the shoulders; press both hands overhead
    OPT.setdefault('pronfix',1); YH=Y0+0.02; _chair_y(YH+0.235); H=_handles(); tb=_tube('bsp',0.007,BANDM); activate(('clavicular part of&deltoid','acromial part of&deltoid'),('triceps brachii','descending part of&trapezius','serratus anterior')); AX,AY=0.235,YH-0.085
    def pose(p):
        e=smooth(p); _seated(YH,0.47); g={}
        for sgn,s in _XS:
            sh=PB['upper'+s].head.copy(); lo=Vector((sgn*0.305,sh.y-0.125,sh.z+0.045)); hi=Vector((sgn*0.205,sh.y-0.085,sh.z+0.545)); g[s]=arm(s,sgn,lo.lerp(hi,e)+Vector((sgn*0.02*math.sin(math.pi*e),0,0)),(sgn*0.85,-0.10,-0.75),(0,-1,0.05),sq=0.04)
        return dict(g=g,ka={s:KA[s].copy() for s in 'LR'})
    def update(st_,p):
        J={}
        for sgn,s in _XS: A=Vector((sgn*AX,AY,0.455)); d=(A-st_['g'][s]).normalized(); _trx_set(H[s],st_['g'][s],st_['ka'][s],st_['g'][s]+d*0.13,0.09); J[s]=st_['g'][s]+d*0.11
        _set_tube(tb,[J['L'],Vector((AX,AY,0.455)),Vector((AX-0.03,AY,0.428)),Vector((-AX+0.03,AY,0.428)),Vector((-AX,AY,0.455)),J['R']],rnd=0.02)
    return dict(F=0.0,pose=pose,update=update,cam=tuple(OPT.get('sbp_cam',((1.95,YH-2.75,1.50),(0.0,YH-0.08,0.84),36))))
@ex
def seated_banded_overhead_triceps():
    # Seated_Banded_Overhead_Triceps_Extension: sitting tall on a chair, the band fixed under the back of the seat, its end in both hands behind the head; straighten the arms overhead
    OPT.setdefault('pronfix',1); OPT.setdefault('hinge',1); YH=Y0+0.02; _chair_y(YH+0.265,D_=0.44); tb=_tube('bst',0.009,BANDM); bar=cyl('bstb',(0,0,0),(0,0,1),0.012,BANDM); activate(('long head of triceps brachii','lateral head of triceps brachii','medial head of triceps brachii'),('anconeus','rectus abdominis'))
    def pose(p):
        e=1-smooth(p); _seated(YH,0.47); rot('neck',R(8),'X'); g={}; Tc=tf('chest').to_3x3(); up=(Tc@Vector((0,0,1))).normalized(); fw=(Tc@Vector((0,-1,0))).normalized(); u=(up-fw*0.08).normalized(); bk=_behind(u,fw); th=R(20+100*e)
        for sgn,s in _XS: g[s]=_overhead_ext(s,sgn,u,bk,th,0.0,tw=R(184))
        return dict(g=g)
    def update(st_,p):
        g=st_['g']; m=(g['L']+g['R'])/2; x=(g['L']-g['R']).normalized(); w=(g['L']-g['R']).length/2+0.045; setcyl(bar,m-x*w,m+x*w); B=Vector((0,YH+0.185,0.475)); _set_tube(tb,_hull_even(_hull_band(m,B,(m+B)/2+Vector((0,1.0,0)),'legs',half=0.03)),rnd=0.01)
    return dict(F=0.0,pose=pose,update=update,cam=tuple(OPT.get('sbt_cam',((2.65,Y0+1.75,1.60),(0.0,Y0-0.05,0.92),40))))
@ex
def prone_banded_lower_trap_pull():
    # Prone_Banded_Lower_Trap_Pull: face down, the band round the feet and in both hands, arms in a Y; bend the elbows and draw the hands toward the head, shoulder blades down and together
    OPT.setdefault('pronfix',1); floor_mat(Y0-0.15,2.25); _HM.pop('all',None); H=_handles(); tb=_tube('bpl',0.007,BANDM); activate(('ascending part of&trapezius','transverse part of&trapezius'),('rhomboid','latissimus dorsi','spinal part of&deltoid','infraspinatus','teres major'))
    def pose(p):
        e=smooth(p); reset(); rot('pelvis',R(90),'X'); move('pelvis',(0,Y0+0.05,0.152)); rot('neck',R(-6),'X'); lu,lf=_arm_len(); g={}
        for b,k in (('spine3',4),('chest',3)): rot(b,R(-k*e),'X')
        for sgn,s in _XS: hip=PB['thigh'+s].head.copy(); leg(s,sgn,(sgn*0.09,hip.y+0.76,0.085),(0,0,-1),(0,0.94,-0.30)); rot('clav'+s,R(sgn*(-4+16*e)),'Z')
        for sgn,s in _XS:
            sh=PB['upper'+s].head.copy(); a0=Vector((sgn*0.42,-0.90,0.02)).normalized(); a1=Vector((sgn*0.86,0.50,0.02)).normalized(); w=a0.angle(a1); u=(a0*math.sin((1-e)*w)+a1*math.sin(e*w))/math.sin(w); f=Vector((sgn*0.34,-0.94,0.0)).lerp(Vector((-sgn*0.03,-1.0,0.02)),e).normalized()
            g[s]=_pin_arm(s,sgn,sh+u*lu,f,lf,(0,0,-1),sq=0.0,curl=CURL_RING)
        return dict(g=g,ka={s:KA[s].copy() for s in 'LR'},ft={s:PB['foot'+s].head.lerp(PB['toe'+s].head,0.45) for s in 'LR'})
    def update(st_,p):
        F=st_['ft']; P={}
        for sgn,s in _XS: A=st_['g'][s]; B=F[s]+Vector((sgn*0.045,0.02,0.0)); Q=_hull_even(_hull_band(A,B,(A+B)/2+Vector((0,0,1.0)),'all',half=0.02),30); d=(Q[5]-A).normalized(); _trx_set(H[s],A,st_['ka'][s],A+d*0.13,0.09); P[s]=[A+d*0.11]+[q for q in Q if (q-A).length>0.14]
        m=(F['L']+F['R'])/2+Vector((0,0.0,-0.045)); _set_tube(tb,P['L']+[F['L']+Vector((0,0.01,-0.045)),F['R']+Vector((0,0.01,-0.045))]+P['R'][::-1],rnd=0.01)
    return dict(F=0.0,pose=pose,update=update,cam=tuple(OPT.get('pbt_cam',((2.35,Y0-1.45,1.80),(0.0,Y0-0.16,0.12),39))))
@ex
def banded_kettlebell_deadlift():
    # Banded_Kettlebell_Deadlift: the bell between the feet, a band through its handle and under both feet; hips back, flat back, stand up against the band
    OPT.setdefault('pronfix',1); OPT.setdefault('hingemax',40); KS=1.2; kb=kettlebell(0.075); kb.scale=(KS,KS,KS); tb={s:_tube('bkd'+s,0.007,BANDM) for s in 'LR'}; activate(('gluteus maximus',),('long head of biceps femoris','semitendinosus','semimembranosus','rectus femoris','vastus','longissimus','iliocostalis','descending part of&trapezius'),through=ERECT)
    def pose(p):
        e=smooth(p); zb=0.250*(1-e)+0.700*e; pz=0.675+0.130*e; py=Y0+0.265*(1-e); reset(); rot('pelvis',math.acos(max(-1.0,min(1.0,(zb+0.575-pz)/0.507)))*(1-e)+R(3)*e,'X'); move('pelvis',(0,py,pz)); rot('neck',R(-28*(1-e)),'X'); g={}
        for sgn,s in _XS: leg(s,sgn,(sgn*0.185,Y0-0.03,0.068),(sgn*0.22,-1,0.05),(sgn*0.16,-0.92,-0.36))
        sh=_shmid(); y=(Y0-0.10)*(1-e)+(Y0-0.165)*e; sL=PB['upperL'].head; z=max(zb,_hang_z(sL,0.045,y)); c=Vector((0,y,z))
        for sgn,s in _XS: g[s]=arm(s,sgn,c+Vector((sgn*0.045,0,0)),(sgn*0.8,0.8,0.0),(0,1,0),sq=0.03,bar=(1,0,0))
        return dict(g=g)
    def update(st_,p):
        c=(st_['g']['L']+st_['g']['R'])/2; _place_axes(kb,c-Vector((0,0,0.128*KS)),(1,0,0),(0,0,1))
        for sgn,s in _XS: a=PB['foot'+s].head; b=PB['toe'+s].head; m=a.lerp(b,0.50); _set_tube(tb[s],[Vector((m.x+sgn*0.055,m.y,0.010)),Vector((m.x-sgn*0.050,m.y,0.010)),c+Vector((sgn*0.085,0,-0.050)),c+Vector((sgn*0.030,0,-0.026)),c+Vector((0,0,-0.026))],rnd=0.02)
    return dict(F=0.0,pose=pose,update=update,cam=tuple(OPT.get('bkd_cam',((2.15,Y0-2.45,1.25),(0.0,Y0+0.03,0.80),37))))
@ex
def banded_push_up_chair():
    # Banded_Push_Up_With_Hands_On_Chair: hands on the seat of a chair, the band across the upper back with its ends under the palms; chest to the seat and back up
    n0={o.name for o in bpy.data.objects}; OPT.setdefault('ip_hx',0.165); r=incline_push_up()
    for o in [o for o in bpy.data.objects if o.name not in n0]: bpy.data.objects.remove(o,do_unlink=True)
    _chair_y(Y0-0.20-0.44,ST=0.425,W_=0.46,D_=0.46,face=1); tb=_tube('bpc',0.010,BANDM)
    def update(st_,p):
        A,B=[PB['hand'+s].head.lerp(PB['hand'+s].tail,0.55) for s in 'LR']; A.z=B.z=0.458; C=tf('chest')@Vector((0,Y0+0.20,1.30)); _set_tube(tb,_hull_even(_hull_band(A,B,C,'back',half=0.022,off=0.010),48),rnd=0.01)
    r.update(update=update,cam=tuple(OPT.get('bpc_cam',((2.75,Y0-1.35,1.35),(0.0,Y0+0.25,0.52),43)))); return r
@ex
def l_sit_bars():
    # Parallel_Bar_L_Sit: straight arms on the parallel bars, shoulders pressed down; lift the straight legs until they are level and hold
    HB=1.12; YB=Y0; activate(('rectus abdominis','iliacus','psoas'),('rectus femoris','triceps brachii','external oblique','latissimus dorsi','ascending part of&trapezius'))
    for sx in (1,-1):
        cyl('dbar',(sx*0.25,YB-0.38,HB),(sx*0.25,YB+0.36,HB),RB,KNURL)
        for y in (YB-0.36,YB+0.34): box('dpost',(sx*0.25,y,HB/2),(0.06,0.056,HB),STEEL)
        box('dbase',(sx*0.25,YB,0.025),(0.12,0.86,0.05),STEEL)
    def pose(p):
        e=smooth(min(1.0,p/0.70)); reset(); rot('pelvis',R(4-7*e),'X'); rot('spine2',R(4*e),'X'); rot('spine3',R(3*e),'X'); rot('neck',R(-3),'X'); upd(); P=PB['pelvis'].head.copy(); move('pelvis',P+Vector((0,YB+0.055*e,HB+0.565))-Vector((0,_shmid().y,_shmid().z))); a=R(-86+86*e); g={}
        for sgn,s in _XS: d=Vector((sgn*0.02,-math.cos(a),math.sin(a))).normalized(); aim('thigh'+s,d); aim('shin'+s,d); u=Vector((0,math.sin(a),math.cos(a))); aim('foot'+s,u*0.42+d*0.90)
        for sgn,s in _XS: g[s]=arm(s,sgn,(sgn*0.25,YB-0.01,HB),(sgn*0.15,1.0,-0.15),(-sgn,0,0),bar=(0,1,0))
        return dict(g=g)
    return dict(F=0.0,pose=pose,update=lambda st_,p:None,cam=tuple(OPT.get('lsb_cam',((2.85,Y0-2.05,1.55),(0.0,Y0-0.16,0.98),33))))
@ex
def chest_supported_lateral_raise():
    # Chest_Supported_Dumbbell_Lateral_Raise: chest on a steep bench, arms at the sides; raise the dumbbells out to shoulder height
    OPT.setdefault('lr_th',26); OPT.setdefault('lr_pz',0.815); r=lying_rear_lateral(); f0=r['pose']; activate(('acromial part of&deltoid',),('clavicular part of&deltoid','scapular spinal part of deltoid','supraspinatus','descending part of&trapezius','serratus anterior'))
    def pose(p):
        st_=f0(p); e=smooth(p); a=R(9+77*e); g={}
        for sgn,s in _XS: leg(s,sgn,(sgn*0.15,Y0+0.10+0.24,0.068),(sgn*0.15,-1,0.1),(sgn*0.10,-0.93,-0.36))
        for sgn,s in _XS: sh=PB['upper'+s].head.copy(); g[s]=arm(s,sgn,sh+Vector((sgn*(0.045+math.sin(a)*0.545),0.02-0.05*e,-math.cos(a)*0.545)),(sgn*0.3*math.cos(a),0.9,0.35),Vector((-sgn*math.cos(a),0,-math.sin(a))),sq=0.04)
        st_['g']=g; return st_
    r.update(pose=pose,cam=tuple(OPT.get('csl_cam',((2.15,Y0-2.45,1.50),(0.0,Y0+0.05,0.86),40)))); return r
@ex
def dumbbell_hex_press():
    # Dumbbell_Hex_Press: on a flat bench, two dumbbells pressed together over the chest the whole time; down to the chest and up
    OPT.setdefault('pronfix',1); BT=0.44; PZ=BT+0.122; YH=Y0; flat_bench(YH+0.30,BT); activate(('pectoralis major',),('triceps brachii','clavicular part of&deltoid','anconeus')); dbs={s:dumbbell(0.056,0.062,0.065) for s in 'LR'}
    def pose(p):
        e=smooth(p); supine(PZ,YH); rot('neck',R(4),'X'); feet_floor(YH); c0=tf('chest')@Vector((0,-0.262,1.20)); c1=_shmid()+Vector((0,-0.02,0.540)); c=c0.lerp(c1,e); g={}
        for sgn,s in _XS: g[s]=arm(s,sgn,c+Vector((sgn*0.0575,0,0)),Vector((sgn*1.0,-0.45,-0.55)),(-sgn,0,0),bar=(0,1,0),sq=0.02)
        return dict(c=c)
    def update(st_,p):
        for sgn,s in _XS: place(dbs[s],st_['c']+Vector((sgn*0.0575,0,0)),Vector((0,1,0)))
    return dict(F=0.0,pose=pose,update=update,cam=((2.55,YH-1.45,1.70),(0.0,YH+0.08,0.58),42))
@ex
def dumbbell_lying_leg_curl():
    # Dumbbell_Lying_Leg_Curl: face down on a flat bench, the thighs off its end, a dumbbell upright between the feet; curl the heels toward the glutes
    OPT.setdefault('pronfix',1); BT=0.50; rz=BT+0.115; flat_bench(Y0-0.42,BT,L=1.15,W=0.30); db=dumbbell(0.046,0.055,0.055); activate(('biceps femoris','semitendinosus','semimembranosus'),('gastrocnemius','gracilis','sartorius','gluteus maximus'))
    def pose(p):
        e=smooth(p); reset(); rot('pelvis',R(90),'X'); move('pelvis',(0,Y0,rz)); rot('neck',R(-10),'X'); rot('head',R(-8),'X'); ph=R(5+92*e); sd=Vector((0,math.cos(ph),math.sin(ph))); an=Vector((0,math.sin(ph),-math.cos(ph)))
        for sgn,s in _XS: aim('thigh'+s,(sgn*0.035,1,-0.015)); aim('shin'+s,sd+Vector((-sgn*0.012,0,0))); aim('foot'+s,an*0.97+sd*0.22+Vector((-sgn*0.05,0,0))); aim('toe'+s,an)
        g={}
        for sgn,s in _XS: sh=PB['upper'+s].head.copy(); g[s]=arm(s,sgn,(sgn*0.170,sh.y-0.16,BT-0.045),(sgn*1.0,0.15,0.1),(-sgn,0,0),bar=(0,1,0),sq=0.03)
        m=sum(((PB['foot'+s].head.lerp(PB['foot'+s].tail,0.62)) for s in 'LR'),Vector())/2; return dict(c=m+sd*0.012,sd=sd)
    return dict(F=0.0,pose=pose,update=lambda st_,p:place(db,st_['c'],st_['sd']),cam=tuple(OPT.get('dlc_cam',((2.65,Y0-1.35,1.45),(0.0,Y0-0.0,0.55),44))))
@ex
def back_supported_db_curl():
    # Back_Supported_Standing_Dumbbell_Curl: standing with the back and the glutes against an upright pad; curl both dumbbells, the back stays on the pad
    r=db_curl(); YP=Y0+OPT.get('bsc_y',0.190); box('bpad',(0,YP,1.10),(0.30,0.07,0.78),PAD); box('bpost',(0,YP+0.065,0.72),(0.06,0.06,1.44),STEEL); box('bbase',(0,YP+0.18,0.03),(0.08,0.62,0.06),STEEL); box('bbase2',(0,YP+0.46,0.03),(0.56,0.07,0.06),STEEL); beam('bbrace',(0,YP+0.44,0.06),(0,YP+0.07,0.95),0.045,STEEL); return r
