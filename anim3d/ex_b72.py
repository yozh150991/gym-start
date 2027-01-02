# batch 73: stick and small-roller massage, kettlebell passes, finger work — foot, anterior tibialis, neck, brachialis; figure 8, pass between the legs, lunge pass through; finger curls, plate squeeze, plate pinch
STK=mat('stick',(0.10,0.26,0.32),0.6)
def _massage_stick(L=0.24,r=0.020,hl=0.125):
    """a hand-held muscle roller: the rolling part, two handles; local X = its axis"""
    e=group('mstick'); attach(cyl('msr',(-L/2,0,0),(L/2,0,0),r,STK),e); attach(cyl('msa',(-L/2-hl+0.005,0,0),(L/2+hl-0.005,0,0),0.008,STEEL),e)
    for i in range(1,8): x=-L/2+L*i/8; attach(cyl('msg',(x-0.002,0,0),(x+0.002,0,0),r+0.0008,GRAPH),e)
    for sx in (1,-1): attach(cyl('msh',(sx*(L/2+0.012),0,0),(sx*(L/2+hl),0,0),0.0145,GRIPM),e)
    return e
def _lift_off(key,poses,frame,r,half,soft=0.006):
    """distance from the bone line to the axis of a roller of radius r pressed into the skin by 'soft', for each of the n poses; frame() -> centre, outward normal, axis. Kept in smr_cal.json"""
    f=MODEL_DIR+'/smr_cal.json'; C=_js.load(open(f)) if _os.path.exists(f) else {}
    if key in C and not OPT.get('recal'): return C[key]
    H=[]
    for i,ps in enumerate(poses):
        ps(); upd(); c,n,ax=[Vector(v) for v in frame(i/(len(poses)-1))]; V=_skin_co()-np.array(c,dtype=np.float32); n=n.normalized(); ax=ax.normalized(); t=n.cross(ax); a=V@np.array(n,dtype=np.float32); b=V@np.array(t,dtype=np.float32); w=V@np.array(ax,dtype=np.float32); m=(np.abs(b)<r)&(np.abs(w)<half)&(a<0.16)&(a>-0.12); H.append(round(float((a[m]+np.sqrt(r*r-b[m]**2)).max())-soft,4)); 
        if OPT.get('gdbg'): print('LO %s %d %.4f'%(key,i,H[-1]))
    C=_js.load(open(f)) if _os.path.exists(f) else {}; C[key]=H; _js.dump(C,open(f,'w')); return H
def _hint(H,u):
    n=len(H); x=max(0.0,min(1.0,u))*(n-1); i=min(n-2,int(x)); w=x-i; g=lambda j:H[max(0,min(n-1,j))]; m1=(g(i+1)-g(i-1))/2; m2=(g(i+2)-g(i))/2; return (2*w**3-3*w*w+1)*g(i)+(w**3-2*w*w+w)*m1+(-2*w**3+3*w*w)*g(i+1)+(w**3-w*w)*m2
def _osc(p,n=1): return 0.5-0.5*math.cos(2*math.pi*p*n)

@ex
def smr_anterior_tibialis():
    # Anterior_Tibialis-SMR: sitting on the floor, knees bent, feet on the floor; a hand roller pressed on the outer front of the shin, from just below the knee to above the ankle and back
    OPT.setdefault('pronfix',1); floor_mat(Y0-0.05,1.8,0.80); activate(('tibialis anterior left','extensor digitorum longus left','extensor hallucis longus left'),()); st=_massage_stick(0.15); C_={}
    def body(u):
        _sit(Y0+0.20,16+17*u,5+5*u); rot('neck',R(12),'X'); leg('L',1,(0.115,Y0-0.34,0.080),(0.12,-0.6,1),(0.06,-0.93,-0.36)); leg('R',-1,(-0.16,Y0-0.40,0.080),(-0.25,-0.6,1),(-0.10,-0.93,-0.36)); upd()
    def frame(u):
        k=PB['shinL'].head.copy(); a=PB['shinL'].tail.copy(); d=(a-k).normalized(); fr=Vector((0,-1,0)); fr=(fr-d*fr.dot(d)).normalized(); sd=d.cross(fr).normalized(); sd=sd if sd.x>0 else -sd; n=(fr*0.93+sd*0.36).normalized(); ax=d.cross(n).normalized(); ax=ax if ax.x>0 else -ax; return k.lerp(a,0.26+0.52*u),n,ax
    def pose(p):
        if 'H' not in C_: C_['H']=_lift_off('tibialis',[(lambda i=i:body(i/4)) for i in range(5)],frame,0.020,0.06)
        u=_osc(p); body(u); c,n,ax=frame(u); c=c+n*_hint(C_['H'],u); g={}
        for sgn,s in ((1,'L'),(-1,'R')): g[s]=arm(s,sgn,c+ax*sgn*0.143,(sgn*1.0,0.25,0.15),-n,bar=ax,curl=CURL_RING)
        if OPT.get('gdbg'): print('AT %.2f'%p,'c',tuple(round(v,3) for v in c),'miss',[round((g[s]-(c+ax*sg*0.143)).length,3) for s,sg in (('L',1),('R',-1))],'el',tuple(round(v,2) for v in PB['fore1L'].head))
        return dict(c=c,ax=ax,n=n,u=u)
    def update(st_,p): _place_axes(st,st_['c'],st_['ax'],st_['n'])
    return dict(F=0.0,pose=pose,update=update,cam=tuple(OPT.get('at_cam',((2.15,Y0-1.75,1.05),(0.03,Y0-0.06,0.38),40))))

@ex
def smr_neck():
    # Neck-SMR: a hand roller behind the head on the muscles beside the spine; from the top of the neck slowly down to its base and back
    OPT.setdefault('pronfix',1); activate(('semispinalis capitis','splenius capitis','splenius cervicis','levator scapulae','semispinalis cervicis'),('descending part of&trapezius',),through=('semispinalis capitis','splenius capitis')); st=_massage_stick(0.36,hl=0.17); C_={}; GX=OPT.get('nk_x',0.285); OPT.setdefault('devmax',50)
    def body(u): _tall(dz=0.015,wx=0.14); rot('spine3',R(3),'X'); rot('neck',R(5+3*u),'X'); rot('head',R(9),'X'); upd()
    def frame(u):
        T=tf('neck'); a=T@Vector((0,Y0*0-0.0,1.545)); q=T@Vector((0,0,1.44)); P=Vector((0,PB['neck'].head.y,PB['neck'].head.z)); Q=Vector((0,PB['head'].head.y,PB['head'].head.z)); d=(P-Q).normalized(); n=Vector((0,1,0)); n=(n-d*n.dot(d)).normalized(); return Q.lerp(P,0.42+0.60*u),n,Vector((1,0,0))
    def pose(p):
        if 'H' not in C_: C_['H']=_lift_off('neck',[(lambda i=i:body(i/4)) for i in range(5)],frame,0.020,0.055)
        u=_osc(p); body(u); c,n,ax=frame(u); c=c+n*_hint(C_['H'],u); g={}
        for sgn,s in ((1,'L'),(-1,'R')): _clav(s,sgn,12,8); upd(); g[s]=arm(s,sgn,c+ax*sgn*GX,(sgn*0.75,0.05,-1.0),(0,-1,0.6),bar=ax,curl=CURL_RING,roll=OPT.get('nk_r',-35))
        if OPT.get('gdbg'): print('NK %.2f'%p,'c',tuple(round(v,3) for v in c),'miss',[round((g[s]-(c+ax*sg*GX)).length,3) for s,sg in (('L',1),('R',-1))],'el',tuple(round(v,2) for v in PB['fore1L'].head))
        return dict(c=c,ax=ax,n=n)
    def update(st_,p): _place_axes(st,st_['c'],st_['ax'],st_['n'])
    return dict(F=0.0,pose=pose,update=update,nape=OPT.get('nape',(1.472,-0.05,0.0)),cam=tuple(OPT.get('nk_cam',((0.30,Y0+2.10,1.72),(0.0,Y0+0.03,1.39),64))))

@ex
def smr_foot():
    # Foot-SMR: sitting on a chair, a small roller under the arch of one foot; press down and roll it along the sole
    OPT.setdefault('pronfix',1); YH=Y0+0.10; _seat_chair(YH+0.24); FR=0.034; e=group('froll'); attach(cyl('frc',(-0.10,0,0),(0.10,0,0),FR-0.004,FOAM),e); activate(('flexor digitorum brevis left','abductor hallucis left','quadratus plantae left','plantar aponeurosis left','flexor hallucis brevis left'),('gastrocnemius&left','soleus left'))
    for i in range(8):
        a=2*math.pi*i/8
        for j in range(5): attach(box('frb',(-0.08+0.04*j,(FR-0.005)*math.cos(a),(FR-0.005)*math.sin(a)),(0.030,0.015,0.010),FOAMR,rot_=(a-math.pi/2,0,0),bev=0.003),e)
    def pose(p):
        D=-0.055*math.cos(2*math.pi*p); _sit_chair(YH,3,2); rot('neck',R(16),'X'); hL=PB['thighL'].head.copy(); hR=PB['thighR'].head.copy(); leg('R',-1,(-0.14,hR.y-0.42,0.076),(-0.12,-1,0.6),(-0.08,-0.93,-0.36)); leg('L',1,(0.13,hL.y-0.43+D,0.071+2*FR-0.003),(0.10,-1,0.6),(0.05,-0.935,-0.345)); aim('toeL',(0.05,-1,0.02)); upd()
        for sgn,s in ((1,'L'),(-1,'R')): t=PB['thigh'+s]; d=(t.tail-t.head).normalized(); c=t.head.lerp(t.tail,0.62)+Vector((sgn*0.01,0,0.130)); W=c-d*0.07; arm(s,sgn,W,(sgn*0.8,0.8,-0.1),(0,0,-1),curl=FLAT,grab=False); _orient(s,(d+Vector((-sgn*0.12,0,-0.05))).normalized(),Vector((0,-0.1,-1)))
        return dict(D=D,y=hL.y-0.43)
    def update(st_,p): e.location=(0.135,st_['y']-0.045+st_['D']/2,FR); e.rotation_euler=(-st_['D']/2/FR,0,0)
    return dict(F=0.0,pose=pose,update=update,cam=tuple(OPT.get('sf_cam',((2.10,YH-1.95,0.95),(0.02,YH-0.12,0.66),34))))

@ex
def smr_brachialis():
    # Brachialis-SMR: on the side, the outer upper arm on the roller in line with the body, hips off the floor, weight on the arm and the feet; hold with small rolls
    OPT.setdefault('pronfix',1); box('mat',(-0.12,Y0-0.05,0.006),(0.90,2.1,0.012),MATM,None,0.003); OPT.setdefault('smr_len',0.34); activate(('brachialis right','lateral head of triceps brachii right','biceps brachii right'),('gluteus medius right','external oblique right')); AY=[None]
    def body(D,h):
        _on_side(Y0+D,h+0.03); rot('pelvis',R(-3),'X'); rot('neck',R(12),'X'); _clav('R',-1,-26,0); upd(); sh=PB['upperR'].head.copy(); arm('R',-1,sh+Vector((-0.115,-0.485,0.015)),(-0.7,0.1,0.35),(0.3,0,1),curl=FLAT,grab=False); _orient('R',(-0.05,-1,0.02),(0.5,0,0.8))
    def free(D):      # the lower foot lies on the mat: the height of the ankle follows the small roll of the body
        w=max(0.0,min(1.0,(1+D/0.05)/2))
        for sgn,s,dx,dz in ((-1,'R',0.03,0.078-0.028*w),): h=PB['thigh'+s].head.copy(); leg(s,sgn,(dx,Y0-0.735,dz),(-1,0,0.1),(-0.86,-0.50,-0.02)); aim('toe'+s,(-0.92,-0.38,-0.02))
        leg('L',1,(OPT.get('br_lx',-0.40),Y0+OPT.get('br_ly',-0.26),0.012+0.071),(-0.50,-0.15,1.0),(-0.62,-0.68,-0.36)); aim('toeL',(-0.66,-0.74,-0.02))      # the sole of the top leg stands on the mat in front of the hips: this leg pushes the body along the roller and pulls it back
        hp=PB['thighL'].head.copy(); u=(PB['chest'].head-PB['pelvis'].head).normalized(); arm('L',1,hp+u*0.085+Vector((-0.02,0,0.105)),(-0.25,0.35,1),(0,0,-1),curl=FLAT,grab=False); _orient('L',tuple(-u+Vector((-0.12,0,-0.12))),(0,0,-1))
    pose,update=_smr('brachialis',body,(OPT.get('br_x',-0.06),Y0+0.30),free,0.05,half=0.17,soft=0.010); return dict(F=0.0,pose=pose,update=update,cam=tuple(OPT.get('sm_cam',((-2.35,Y0-1.05,1.05),(0.0,Y0+0.02,0.26),37))))

def _wide_hinge(h,dy=0.0,dz=0.0,wx=0.30,sway=0.0,lean=52):
    """wide stance, hips back, flat back"""
    reset(); rot('pelvis',R(lean*h),'X'); move('pelvis',(sway,Y0+0.01+0.17*h+dy,0.806-0.225*h+dz)); rot('neck',R(-0.42*lean*h),'X'); upd()
    for sgn,s in ((1,'L'),(-1,'R')): leg(s,sgn,(sgn*wx,Y0-0.03,0.068),(sgn*0.75,-1,0.1),(sgn*0.34,-0.86,-0.36))
    upd()
def _kb_pass(HK,FK,lean,hz,wx=0.27,sw=0.05,tw=9,tz=0):
    """two hands pass one kettlebell between the legs; HK = keys (t, x, y, z) of the left hand over the whole cycle (it receives the bell at t=0 and gives it away at t=0.5), the right hand mirrors it half a cycle later; FK = elbow directions.
    The hands go round the legs: outside the knee, behind the shin, under the thigh (tools/capaudit.py)"""
    OPT.setdefault('pronfix',1); OPT.setdefault('hinge',1); OPT.setdefault('devmax',50); kb=kettlebell(0.070); activate(('rectus abdominis','external oblique','internal oblique'),('gluteus maximus','long head of biceps femoris','semitendinosus','semimembranosus','longissimus','iliocostalis','adductor magnus','clavicular part of&deltoid','rectus femoris','vastus'),through=ERECT)
    YW=OPT.get('kp_yw',[(0.0,0.0),(0.09,20.0),(0.155,62.0),(0.25,0.0),(0.345,62.0),(0.41,20.0),(0.50,0.0),(0.61,35.0),(0.75,45.0),(0.89,35.0)]); THD=lambda sg,u:Vector((-sg*math.sin(R(_per(YW,u))),-math.cos(R(_per(YW,u))),0)) if tz else Vector((sg*0.12,-1,0))      # where the thumb side of the handle points: forward between the legs and at the side, inward while the arm passes in front of the knee (a forearm must never be parallel to the handle)
    KP=lambda i,t:_per([(k[0],k[i]) for k in HK],t); PP=lambda i,t:_per([(k[0],k[i]) for k in FK],t)
    def pose(p):
        t=p%1.0; c1=math.cos(2*math.pi*t); reset(); rot('pelvis',R(lean),'X'); move('pelvis',(sw*c1,Y0+0.21,hz+0.006*math.cos(4*math.pi*t))); rot('neck',R(-0.40*lean),'X'); upd()
        for sgn,s in ((1,'L'),(-1,'R')): leg(s,sgn,(sgn*wx,Y0-0.03,0.068),(sgn*0.55,-1,0.1),(sgn*0.34,-0.86,-0.36))
        for b in ('spine2','spine3','chest'): rot(b,R(tw/3*c1),'Y'); rot(b,R(tw/3*c1),'Z'); rot(b,R(tz/3*math.sin(2*math.pi*t)),'Z')      # the receiving shoulder goes down and back toward its leg
        upd(); g={}; T={}
        for sgn,s,ph in ((1,'L',0.0),(-1,'R',0.5)):
            u=(t+ph)%1.0; c=Vector((sgn*KP(1,u),Y0+KP(2,u),KP(3,u))); po=Vector((sgn*PP(1,u),PP(2,u),PP(3,u))); T[s]=c; pd=Vector((-sgn*0.9,0.1,0.45)); g[s]=arm(s,sgn,c,tuple(po),tuple(pd),sq=0.02,bar=(sgn*0.12,-1,0),curl=CURL_RING)
            for _ in range(3 if tz else 0): fd=(PB['hand'+s].head-PB['fore1'+s].head).normalized(); th=THD(sgn,u); g[s]=arm(s,sgn,c,tuple(po),tuple(fd.cross(th)*sgn),sq=0.02,bar=tuple(th),curl=CURL_RING)      # thumb side forward in every position: medial when the arm hangs, down when it is out to the side
        w=t*2 if t<0.5 else (t-0.5)*2; own='L' if t<0.5 else 'R'; sg=1 if own=='L' else -1; k=max(0.0,1-w/0.10)+max(0.0,(w-0.90)/0.10); c=g[own]-Vector((sg*0.030,0,0))*smooth(min(1.0,k)); q=_keys([(0.0,0.0),(0.5,1.0),(1.0,0.0)],w)
        if OPT.get('gdbg'): print('KP %.3f'%t,own,'bell',tuple(round(v,2) for v in c),{s:(tuple(round(v,2) for v in T[s]),'miss %.3f'%(g[s]-T[s]).length) for s in 'LR'})
        return dict(c=c,sg=sg,tilt=q,th=THD(sg,t if own=='L' else (t+0.5)%1.0))
    def update(st_,p): c=st_['c']; up=Vector((-st_['sg']*0.10*st_['tilt'],0.0,1.0)).normalized(); _place_axes(kb,c-up*0.112,tuple(st_['th']) if tz else (0.25*st_['sg'],-1,0),up)
    return dict(F=0.0,pose=pose,update=update,cam=tuple(OPT.get('kp_cam',((1.55,Y0-2.75,1.25),(0.0,Y0+0.02,0.44),43))))

@ex
def kettlebell_figure_8():
    # Kettlebell_Figure_8: wide stance, hips back, flat back; the bell travels a figure of eight round the legs: through the middle from the front, the other hand takes it from behind the leg and brings it round outside to the front
    HK=[(0.0,0.130,0.025,0.275),(0.08,0.21,0.035,0.285),(0.17,0.43,0.010,0.35),(0.27,0.48,-0.20,0.41),(0.38,0.20,-0.36,0.37),(0.50,-0.070,0.025,0.275),(0.58,-0.01,-0.20,0.32),(0.67,0.20,-0.42,0.42),(0.77,0.50,-0.26,0.45),(0.86,0.46,0.01,0.37),(0.93,0.225,0.045,0.285)]
    FK=[(0.0,1.0,0.1,0.35),(0.25,1.0,0.2,0.3),(0.50,0.5,0.2,0.9),(0.75,1.0,0.3,0.4)]
    return _kb_pass(HK,FK,78,0.50,wx=0.24,sw=0.07,tw=22)
@ex
def kettlebell_pass_between_legs():
    # Kettlebell_Pass_Between_The_Legs: wide stance, hips back, flat back; the bell goes from hand to hand between the legs and swings out to the front on either side, like a W
    # each hand takes the bell between the legs, swings it round in front of the knee, out and up to the side (the outer stroke of the W), brings it back and gives it away
    HK=[(0.0,0.035,-0.06,0.370),(0.09,0.09,-0.30,0.370),(0.155,0.32,-0.46,0.47),(0.25,0.70,-0.36,0.78),(0.345,0.32,-0.46,0.47),(0.41,0.09,-0.30,0.370),(0.50,0.035,-0.06,0.370),(0.61,0.12,-0.28,0.45),(0.75,0.27,-0.36,0.56),(0.89,0.12,-0.26,0.45)]
    FK=[(0.0,0.7,0.2,0.8),(0.16,0.8,0.3,0.7),(0.25,0.1,0.9,0.3),(0.34,0.8,0.3,0.7),(0.50,0.7,0.2,0.8),(0.75,1.0,0.3,0.5)]
    return _kb_pass(HK,FK,62,0.56,sw=0.02,tw=5,tz=16)

@ex
def lunge_pass_through():
    # Lunge_Pass_Through: step forward into a lunge, trunk upright, pass the kettlebell under the front thigh to the other hand, push back to standing; the other leg
    OPT.setdefault('pronfix',1); OPT.setdefault('hinge',1); OPT.setdefault('devmax',50); kb=kettlebell(0.070); activate(('long head of biceps femoris','semitendinosus','semimembranosus'),('gluteus maximus','rectus femoris','vastus','adductor magnus','gastrocnemius','clavicular part of&deltoid','rectus abdominis'))
    ST=[(0.0,0.0),(0.06,0.0),(0.34,1.0),(0.64,1.0),(0.93,0.0),(1.0,0.0)]; DN=[(0.0,0.0),(0.12,0.0),(0.42,1.0),(0.60,1.0),(0.88,0.0),(1.0,0.0)]; LF=[(0.0,0.0),(0.06,0.0),(0.20,1.0),(0.34,0.0),(0.64,0.0),(0.79,1.0),(0.93,0.0),(1.0,0.0)]
    # half a cycle: the left leg steps, the bell starts in the right hand and ends in the left one. x across (positive = left), y from the root, z height of the handle
    # each hand has its own way round the front thigh: the giving one along the inner side, the taking one along the outer side; both meet under the thigh at u = 0.51
    GV=[(0.0,-0.27,0.0,0.752),(0.17,-0.29,-0.12,0.730),(0.30,-0.27,-0.33,0.490),(0.41,-0.12,-0.36,0.320),(0.51,0.060,-0.27,0.262),(0.61,-0.12,-0.34,0.350),(0.74,-0.29,-0.22,0.560),(0.90,-0.28,-0.05,0.745),(1.0,-0.27,0.0,0.752)]
    TK=[(0.0,0.27,0.0,0.752),(0.17,0.32,-0.05,0.710),(0.30,0.40,-0.14,0.500),(0.41,0.36,-0.22,0.310),(0.51,0.160,-0.27,0.262),(0.61,0.35,-0.21,0.310),(0.74,0.38,-0.10,0.480),(0.90,0.29,-0.02,0.735),(1.0,0.27,0.0,0.752)]
    def pose(p):
        t=p%1.0; half=0 if t<0.5 else 1; u=(t*2)%1.0; m=1 if half==0 else -1; f=_keys(ST,u); d=_keys(DN,u); l=_keys(LF,u); reset(); rot('pelvis',R(3+43*d),'X'); move('pelvis',(0.015*m*d,Y0+0.0-0.215*f,0.806-0.375*d)); rot('spine2',R(7*d),'X'); rot('spine3',R(8*d),'X'); [rot(b,R(-m*4*d),'Z') for b in ('spine2','spine3','chest')]; rot('neck',R(-26*d),'X'); upd()
        for sgn,s in ((1,'L'),(-1,'R')):
            if sgn==m: fs=min(1.0,max(f,l)); _ball_leg(s,sgn,(sgn*(0.105+0.010*fs),Y0-0.150-0.56*f,BZ0+0.002+0.085*l),-16*l,x_out=0.05+0.01*fs,pole=(0.05+0.07*fs,-1,0.2*fs),toe=(sgn*(0.05+0.01*fs),-1,-0.02*fs))      # the same stance as the other leg when it stands: a different one made both feet jump 1 cm when the roles change
            else: _ball_leg(s,sgn,(sgn*0.105,Y0-0.150,BZ0+0.002+0.016*d),-58*smooth(min(1.0,d*1.1)),x_out=0.05,pole=(0.05,-1,-0.35*d),toe=(sgn*0.05,-1,0.0))
        upd(); give='R' if m>0 else 'L'; take='L' if m>0 else 'R'; own=give if u<0.51 else take; g={}
        for sgn,s in ((1,'L'),(-1,'R')):
            K=GV if s==give else TK; q=[_cr1([(k[0],k[i]) for k in K],u) for i in (1,2,3)]; tg=Vector((m*q[0],Y0+q[1]-0.16*d,q[2])); sh=PB['upper'+s].head.copy(); v=tg-sh; tg=sh+v*min(1.0,0.578/v.length)
            g[s]=arm(s,sgn,tg,(sgn*0.8,0.6,0.2),(-sgn*0.9,0.1,0.35),sq=0.02,bar=(sgn*0.12,-1,0),curl=CURL_RING)
        c=g[own]+Vector((m*(0.050 if own==give else -0.050),0,0))*max(0.0,1-abs(u-0.51)/0.07)
        if OPT.get('gdbg'): print('LP %.3f'%t,own,'c',tuple(round(v,2) for v in c),{s:'miss %.3f'%(g[s]-c).length for s in 'LR'},[(s,round((PB['foot'+s].head-PB['thigh'+s].head).length,3),'kn z %.2f'%PB['shin'+s].head.z) for s in 'LR'])
        return dict(c=c,m=m)
    def update(st_,p): _place_axes(kb,st_['c']-Vector((0,0,0.112)),(0.15*st_['m'],-1,0),(0,0,1))
    return dict(F=0.0,pose=pose,update=update,cam=tuple(OPT.get('lp_cam',((2.35,Y0-2.55,1.35),(0.0,Y0-0.16,0.80),33))))

def _finger_hold(s,sgn,k,r):
    """fingers curled from open (k=0: the bar hangs in the last joints) to closed (k=1: the bar in the palm); returns the centre of a bar of radius r that lies in them"""
    lo=(0.12,0.42,0.80); hi=(1.22,1.40,0.85); c=tuple(a+(b-a)*k for a,b in zip(lo,hi)); ka,u,w=hand_frame(s); sg=1 if s=='L' else -1
    for f in FING:
        for j in range(3): PB['%s%d%s'%(f,j,s)].matrix_basis=Matrix.Identity(4)
    upd(); ka=(PB['index0'+s].head-PB['little0'+s].head).normalized()
    for f in FING:
        for j in range(3): rot('%s%d%s'%(f,j,s),-sg*c[j],ka)
    upd(); P=[sum((PB['%s%d%s'%(f,j,s)].head for f in FING),Vector())/4 for j in range(3)]+[sum((PB['%s2%s'%(f,s)].tail for f in FING),Vector())/4]; t=(1-k)*1.95; j=min(2,int(t)); d=(P[j+1]-P[j]).normalized(); n=(Matrix.Rotation(-sg*math.pi/2,3,ka)@d).normalized(); q=P[j].lerp(P[j+1],t-j); return q+n*(r+0.0105)+(w*0.004*k),ka

@ex
def finger_curls():
    # Finger_Curls: sitting, forearms on the thighs, palms up; let the bar roll down to the last joints of the fingers, then curl it back up by closing the hands. Only the fingers move
    d=_wrist_curl(True); bb=[o for o in bpy.data.objects if o.name.startswith('Empty') or o.type=='EMPTY'][-1]; p0=d['pose']; OPT['wc_a0']=-14; OPT['wc_rng']=0; OPT.setdefault('wc_lean',38); activate(('flexor digitorum superficialis','flexor digitorum profundus'),('flexor carpi','palmaris longus','lumbrical','flexor pollicis longus'))
    def pose(p):
        k=1-_osc(p); st=p0(0.0); G={}; OPT['breath']=0.0
        for sgn,s in ((1,'L'),(-1,'R')):
            for j in range(3): PB['thumb%d%s'%(j,s)].matrix_basis=Matrix.Identity(4)
            G[s]=_pocket_path('fc',s,sgn,OPT.get('fc_o',(0.02,0.30,0.55)),OPT.get('fc_c',(0.70,0.92,0.55)),RB,(1,0,0),k)
            upd(); t0=PB['thumb0'+s]; aim('thumb0'+s,(t0.tail-t0.head).normalized()*0.6+Vector((sgn*0.35,-0.75,0.10))); aim('thumb1'+s,(sgn*0.25,-1,0.05+0.25*k)); aim('thumb2'+s,(-sgn*0.10*k,-1,0.05+0.1*k))
        m=(G['L']+G['R'])/2; return dict(g={s:Vector((G[s].x,m.y,m.z)) for s in 'LR'})
    return dict(F=0.0,pose=pose,update=d['update'],cam=tuple(OPT.get('fc_cam',((1.15,Y0-1.65,1.22),(0.05,Y0-0.32,0.66),49))))

def _platepen(s,sgn,c,PR,p):
    import numpy as _np
    V=_skin_co(); C=_np.array([c[0],c[1],c[2]-(PR-0.012)]); m=_np.linalg.norm(V-_np.array(c),axis=1)<0.16; X=V[m]-C; x=X[:,0]*sgn; r=_np.hypot(X[:,1],X[:,2]); o={}
    inside=_np.zeros(len(x)); q=_np.hypot(x,r-(PR-0.012)); inside=_np.maximum(inside,0.012-q); a=(x>-0.046)&(x<-0.032)&(r<PR-0.006); inside=_np.where(a,_np.maximum(inside,_np.minimum(_np.minimum(x+0.046,-0.032-x),PR-0.006-r)),inside); w=(x>-0.042)&(x<-0.002)&(r<PR-0.003)&(r>PR-0.015); inside=_np.where(w,_np.maximum(inside,_np.minimum(PR-0.003-r,r-PR+0.015)),inside)
    B=[b for b in PB if b.name.endswith(s) and b.name[:4] in('hand','thum','inde','midd','ring','litt')]; W=X+C
    D=_np.stack([_np.linalg.norm(W-_np.array((b.head+b.tail)/2),axis=1) for b in B],1); k=D.argmin(1)
    print('PEN %.2f %s'%(p,s),{B[i].name:(int((inside[k==i]>0.001).sum()),round(1000*float(inside[k==i].max()),1)) for i in range(len(B)) if (k==i).any() and (inside[k==i]>0.001).any()})
@ex
def plate_hand_squeeze():
    # Standing_Olympic_Plate_Hand_Squeeze: a plate in each hand held by the lip at arm's length, palms in; let the fingers open until they almost let go, then close the hands
    OPT.setdefault('pronfix',1); OPT.setdefault('hinge',1); activate(('flexor digitorum superficialis','flexor digitorum profundus'),('flexor carpi','palmaris longus','lumbrical','brachioradialis')); PR=0.17; pl={s:_dish_plate(PR) for s in 'LR'}
    def pose(p):
        k=1-_osc(p); _tall(dz=0.015,wx=0.13); g={}; OPT['breath']=0.0
        for sgn,s in ((1,'L'),(-1,'R')):
            _clav(s,sgn,0,1); upd(); sh=PB['upper'+s].head.copy(); W=sh+Vector((sgn*0.150,-0.02,-0.480)); arm(s,sgn,W,(sgn*0.4,0.9,0),(-sgn,0,0),curl=FLAT,grab=False,bar=(0,-1,0)); _orient(s,Vector((sgn*0.02,-0.02,-1)).normalized(),Vector((-sgn,0,0))); upd()
            g[s]=_pocket_path('ps',s,sgn,OPT.get('ps_o',(0.05,0.30,0.95)),OPT.get('ps_c',(0.64,1.02,0.85)),0.0138,(0,1,0),k); TH_=OPT.get('ps_t',((0.10,-0.90,-0.40),(0.25,-0.90,-0.35),(0.20,-0.85,-0.50))); [aim('thumb%d'%q_+s,(sgn*d_[0],d_[1],d_[2])) for q_,d_ in enumerate(TH_)]      # the thumb lies forward along the top of the rim: across it, it went through the plate
        if OPT.get('gdbg'): print('PS %.2f k %.2f'%(p,k),tuple(round(v,3) for v in g['L']),'reach %.3f'%(PB['handL'].head-PB['upperL'].head).length)
        return dict(g=g)
    def update(st_,p):
        for sgn,s in ((1,'L'),(-1,'R')) if OPT.get('pen') else (): _platepen(s,sgn,st_['g'][s],PR,p)
        for sgn,s in ((1,'L'),(-1,'R')): c=st_['g'][s]; pl[s].location=c+Vector((0,0,-(PR-0.012))); pl[s].rotation_euler=(0,0,0 if sgn>0 else math.pi)
    return dict(F=0.0,pose=pose,update=update,cam=tuple(OPT.get('ps_cam',((1.45,Y0-1.75,1.02),(0.17,Y0-0.02,0.78),60))))
def _rim_plate(R_,th,hub=0.045):
    """olympic plate, axis along local X, with a raised rim and a hub"""
    e=group('rplate'); attach(cyl('rpd',(-th*0.28,0,0),(th*0.28,0,0),R_-0.004,IRON),e); bpy.ops.mesh.primitive_torus_add(major_radius=R_-0.012,minor_radius=0.5,major_segments=64,minor_segments=16); o=bpy.context.object; o.name='rprim'
    for v in o.data.vertices: r=math.hypot(v.co.x,v.co.y); a=math.atan2(v.co.y,v.co.x); q=r-(R_-0.012); v.co=((R_-0.012+q*0.024)*math.cos(a),(R_-0.012+q*0.024)*math.sin(a),v.co.z*th)
    o.rotation_euler=(0,math.pi/2,0); o.data.materials.append(IRON); bpy.ops.object.shade_smooth(); attach(o,e); attach(cyl('rph',(-th*0.5,0,0),(th*0.5,0,0),hub,IRON),e); attach(cyl('rpb',(-th*0.52,0,0),(th*0.52,0,0),0.026,STEEL),e); return e

@ex
def plate_pinch():
    # Plate_Pinch: two plates together, smooth sides out, pinched between the fingers and the thumb; lift them off the floor, stand and hold, lower
    OPT.setdefault('pronfix',1); OPT.setdefault('hinge',1); activate(('flexor digitorum superficialis left','flexor digitorum profundus left','flexor pollicis longus left','adductor pollicis left','flexor carpi&left'),('brachioradialis left','flexor pollicis brevis left','opponens pollicis left','descending part of&trapezius&left')); PR=0.155; TH=0.022; pp=group('ppair')
    for sx in (1,-1): attach(cyl('ppd',(sx*0.001,0,0),(sx*(TH+0.001),0,0),PR,IRON),pp); attach(cyl('pph',(sx*(TH+0.0005),0,0),(sx*(TH+0.002),0,0),0.027,STEEL),pp)
    SK=[(0.0,1.0),(0.08,1.0),(0.36,0.0),(0.70,0.0),(0.94,1.0),(1.0,1.0)]; XP=0.31
    def pose(p):
        h=_keys(SK,p%1.0); reset(); rot('pelvis',R(3+45*h),'X'); move('pelvis',(0.03*h,Y0+0.01+0.13*h,0.806-0.330*h)); rot('neck',R(-20*h),'X'); upd()
        for sgn,s in ((1,'L'),(-1,'R')): leg(s,sgn,(sgn*0.155,Y0-0.03,0.068),(sgn*0.35,-1,0.1),(sgn*0.20,-0.91,-0.36))
        upd(); sh=PB['upperL'].head.copy(); zt=2*PR+0.003+0.0; ez=zt+(sh.z-0.515-0.075-zt)*smooth(1-h) if h<1 else zt; ex=XP+(sh.x+0.12-XP)*(1-h); ey=(Y0-0.10)*h+(sh.y-0.02)*(1-h); E=Vector((ex,ey,min(ez,sh.z-0.40))); W=E+Vector((0.030+TH,0.0,0.072)); d=(W-sh)
        if d.length>0.512: W=sh+d*(0.512/d.length); E=W-Vector((0.030+TH,0.0,0.072))
        arm('L',1,W,(0.5,0.8,0.1),(-1,0,0),curl=FLAT,grab=False,bar=(0,-1,0)); _orient('L',Vector((-0.06,0.0,-1)).normalized(),Vector((-1,0,0))); upd(); ka=(PB['index0L'].head-PB['little0L'].head).normalized()
        for f in FING:
            for j,a in enumerate((0.10,0.12,0.06)): rot('%s%dL'%(f,j),-a,ka)
        upd(); A=E+Vector((-TH-0.014,-0.030,0.016)); aim('thumb0L',A+Vector((0.018,-0.006,0.012))-PB['thumb0L'].head); upd(); aim('thumb1L',A+Vector((-0.002,0.004,-0.022))-PB['thumb1L'].head); upd(); aim('thumb2L',(0.06,0.10,-1)); upd()
        sR=PB['upperR'].head.copy(); arm('R',-1,sR+Vector((-0.13,-0.03-0.05*h,-0.49)),(-0.3,1,0),(1,0,0),curl=FLAT,grab=False)
        if OPT.get('gdbg'): print('PP %.2f h %.2f'%(p,h),'E',tuple(round(v,3) for v in E),'reach %.3f'%(W-sh).length,'thumb tip',tuple(round(v,3) for v in PB['thumb2L'].tail-E),'idx tip',tuple(round(v,3) for v in PB['index2L'].tail-E))
        return dict(E=E)
    def update(st_,p): pp.location=st_['E']-Vector((0,0,PR))
    return dict(F=0.0,pose=pose,update=update,cam=tuple(OPT.get('pp_cam',((0.95,Y0-2.85,1.25),(0.05,Y0-0.02,0.78),36))))
