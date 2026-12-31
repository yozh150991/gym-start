# batch 78: two-person stretches. PART = the second figure (same model and mesh, own rig object, muted colours, never glows).
PART={}
def _partner(x=0.0,y=0.0,deg=0.0):
    """second figure: its local axes are those of the athlete (faces -Y, left = +X); it stands at (x, y) in the world, turned by deg"""
    r2=rig.copy(); r2.name='Rig2'; S.collection.objects.link(r2); PART.update(rig=r2); _pplace(x,y,deg)
def _pplace(x,y,deg=0.0):
    M=Matrix.Translation((x,y,0))@Matrix.Rotation(R(deg),4,'Z')@Matrix.Translation((0,-Y0,0)); PART['rig'].matrix_world=M; PART['M']=M; PART['Mi']=M.inverted(); PART['R']=PART['Mi'].to_3x3()
def _partner_body():
    b2=body.copy(); b2.name='Body2'; S.collection.objects.link(b2); r2=PART['rig']; b2.parent=r2; b2.matrix_parent_inverse=body.matrix_parent_inverse.copy()
    for m in b2.modifiers:
        if m.type=='ARMATURE': m.object=r2
    m=body.data.materials[0].copy(); nt=m.node_tree; nt.nodes['glow'].outputs[0].default_value=0.0; [setattr(q,'attribute_name','none_') for q in nt.nodes if q.type=='ATTRIBUTE' and q.attribute_name=='act']; bs=nt.nodes['Principled BSDF']; l=bs.inputs['Base Color'].links[0]; nt.nodes['Mix.027'].inputs[7].default_value=(0.02,0.10,0.42,1); h=nt.nodes.new('ShaderNodeHueSaturation'); h.inputs['Saturation'].default_value=OPT.get('p_sat',0.42); h.inputs['Value'].default_value=OPT.get('p_val',0.86); nt.links.new(l.from_socket,h.inputs['Color']); nt.links.new(h.outputs[0],bs.inputs['Base Color'])
    b2.material_slots[0].link='OBJECT'; b2.material_slots[0].material=m; PART['body']=b2
class _As:
    """with _As(): the posing helpers (PB, rig) work on the partner, in the partner's own axes"""
    def __enter__(self):
        global PB,rig
        self.o=(PB,rig); rig=PART['rig']; PB=rig.pose.bones; return self
    def __exit__(self,*a):
        global PB,rig
        if OPT.get('pjt'): print('PJ',' '.join('%.4f'%c for b in ('upperL','fore1L','handL','index0L','upperR','fore1R','handR','index0R','shinL','footL','shinR','footR','head') for c in PB[b].head))
        PB,rig=self.o; upd()
_pl=lambda v:PART['Mi']@Vector(v)      # world point -> partner axes
_pd=lambda v:PART['R']@Vector(v)      # world direction -> partner axes
_SURF={}
def _surf(x,z,axis=1,side=1,r=0.012,lim=None):
    """rest-pose skin point at (x, z): the outermost vertex along the axis (1 = front/back), side +1 = back; returned in rest coordinates (use tf(bone)@...)"""
    k=(round(x,3),round(z,3),axis,side)
    if k not in _SURF:
        if 'co' not in _SURF: n=len(body.data.vertices); c=np.empty(n*3,np.float32); body.data.vertices.foreach_get('co',c); _SURF['co']=c.reshape(-1,3)
        c=_SURF['co']; o=0 if axis==1 else 1; m=(np.abs(c[:,o]-x)<r)&(np.abs(c[:,2]-z)<r); v=c[m]; i=np.argmax(v[:,axis]*side); _SURF[k]=Vector([float(q) for q in v[i]])
    return _SURF[k].copy()
def _press(s,sgn,P,n,hd,pole,ft=0.0,bow=0.0):
    """open palm pressed on a surface point P (partner axes), n = outward normal of the surface, hd = finger direction"""
    n=Vector(n).normalized(); hd=Vector(hd); hd=(hd-hd.dot(n)*n).normalized(); W=Vector(P)+n*0.035-hd*0.062
    for _ in range(6):
        arm(s,sgn,W,pole,-n,curl=FLAT,grab=False,bar=hd.cross(n)); _orient(s,hd,-n); q=PB['hand'+s].head.lerp(PB['hand'+s].tail,0.72)-n*(0.018-ft); e_=Vector(P)-q
        if e_.length<0.0015: break
        W=W+e_
    if bow: _hook(s,(bow,bow*0.8,bow*0.6))
    if OPT.get('gdbg'): print('PRESS',s,'miss %.3f reach %.3f'%(e_.length,(W-PB['upper'+s].head).length))
def _clasp(s,sgn,a,b,r,t,n,hd,pole,fmax=None):
    """hand round a limb: the limb is the segment a-b of radius r (partner axes), t = place along it, n = side of the limb where the palm lies, hd = where the fingers go (made square to n); fingers close until they touch"""
    a,b=Vector(a),Vector(b); u=(b-a).normalized(); n=Vector(n); n=(n-u*n.dot(u)).normalized(); hd=Vector(hd); hd=(hd-n*hd.dot(n)).normalized(); c=a.lerp(b,t); P=c+n*r; W=P+n*0.032-hd*0.060
    for _ in range(7):
        arm(s,sgn,W,pole,-n,curl=FLAT,grab=False,bar=hd.cross(n)); _orient(s,hd,-n); q=PB['hand'+s].head.lerp(PB['hand'+s].tail,0.72)-n*0.016; e_=P-q
        if e_.length<0.0015: break
        W=W+e_
    d=lambda q:(q-a-u*max(0.0,min((b-a).length,(q-a).dot(u)))).length-r
    cup_shape(s,d)
    if OPT.get('gdbg'): print('CLASP',s,'miss %.3f reach %.3f'%(e_.length,(W-PB['upper'+s].head).length))
def _half_kneel(down='R',lean=8.0,cv=4.0,front=0.36,wx=0.13,fx=None,dy=0.0,ky=0.0,nk=0.0,x=0.0,toe=0.08,roll=0.0):
    """partner on one knee: 'down' = the knee on the floor at Y0+ky, the other foot flat at Y0-front (x = fx); knee and foot stay in place, the hips (dy) move over them and their height follows"""
    fx=wx+0.02 if fx is None else fx; reset(); rot('pelvis',R(lean),'X'); move('pelvis',(x,Y0+dy,0.47))
    for b,k in (('spine1',1.0),('spine2',1.0),('spine3',0.9),('chest',0.6)): rot(b,R(cv*k),'X'); rot(b,R(roll*k*0.28),'Y')      # roll < 0 = the right shoulder drops
    rot('neck',R(nk),'X'); rot('head',R(nk*0.6),'X'); upd(); sd=1 if down=='L' else -1; K=Vector((sd*wx+x,Y0+ky,0.062)); h=PB['thigh'+down].head.copy(); L=PB['thigh'+down].bone.length*0.9999; z=K.z+math.sqrt(max(0.0,L*L-(h.x-K.x)**2-(h.y-K.y)**2)); P=PB['pelvis'].head.copy(); move('pelvis',P+Vector((0,0,z-h.z)))
    for sgn,s in ((1,'L'),(-1,'R')):
        if s==down: aim('thigh'+s,K-PB['thigh'+s].head); aim('shin'+s,(0,1,0.03)); aim('foot'+s,(0,0.96,-0.28)); aim('toe'+s,(0,1,0.0))
        else: leg(s,sgn,(sgn*fx+x,Y0-front,0.068),(sgn*0.2,-1,0.4),(sgn*toe,-0.93,-0.36))
def _stagger(front='L',hz=0.70,lean=40.0,cv=6.0,yf=-0.18,yb=0.42,wx=0.13,nk=-10.0,dy=0.0):
    """partner standing with one foot in front, leaning forward"""
    reset(); rot('pelvis',R(lean),'X'); move('pelvis',(0,Y0+dy,hz))
    for b,k in (('spine1',1.0),('spine2',1.0),('spine3',0.9),('chest',0.6)): rot(b,R(cv*k),'X')
    rot('neck',R(nk),'X'); rot('head',R(nk*0.6),'X'); upd()
    for sgn,s in ((1,'L'),(-1,'R')):
        if s==front: leg(s,sgn,(sgn*wx,Y0+yf,0.068),(sgn*0.2,-1,0.2),(sgn*0.08,-0.93,-0.36))
        else: leg(s,sgn,(sgn*wx,Y0+yb,0.105),(sgn*0.2,-1,0.1),(sgn*0.12,-0.75,-0.66)); aim('toe'+s,(sgn*0.1,-1,-0.06))
def _legs_out(spread=0.05,k=0.0,az=0.097):
    """sitting: both legs forward on the floor, spread per side, k = height of the knees (0 = straight)"""
    for sgn,s in ((1,'L'),(-1,'R')):
        h=PB['thigh'+s].head.copy()
        if k: a=Vector((h.x+sgn*spread,h.y-math.sqrt(0.80**2-(2*k)**2)*0.99,0.085)); leg(s,sgn,a,(sgn*0.05,-0.1,1),(sgn*0.06,-0.60,0.75))
        else: d=Vector((sgn*spread,-1,(az-h.z)/0.80)).normalized(); aim('thigh'+s,d); aim('shin'+s,d); aim('foot'+s,(sgn*0.12,-0.36,0.93))
HAMS=('long head of biceps femoris','short head of biceps femoris','semitendinosus','semimembranosus')
def _back_hands(z=1.36,x=0.095,fing=(0.18,0.0,1.0),pole=(0.9,0.5,-0.7)):
    """both palms of the partner on the athlete's upper back; call with the athlete's chest frame ready"""
    T=tf('chest'); P={}; 
    for sgn,s in ((1,'L'),(-1,'R')): P[s]=(T@_surf(sgn*x,z),(T.to_3x3()@Vector((0,1,0.05))).normalized(),(T.to_3x3()@Vector((-sgn*fing[0],fing[1],fing[2]))).normalized())
    def go():
        for sgn,s in ((1,'L'),(-1,'R')): c,n,h=P[s]; _press(s,sgn,_pl(c),_pd(n),_pd(h),(sgn*pole[0],pole[1],pole[2]))
    return go
def _hand_on(s,sgn,a,b,t,r,pole,hd,n=(0,0,1)):
    """athlete's own relaxed hand on his leg (segment a-b, radius r)"""
    _clasp(s,sgn,a,b,r,t,n,hd,pole)
@ex
def seated_hamstring_partner():
    # Seated_Hamstring: sitting with the legs straight, the partner kneels behind with both hands on the upper back; push back into the hands, then relax and fold forward under gentle pressure
    OPT.setdefault('pronfix',1); YH=Y0-0.20; floor_mat(YH-0.10,2.0); _partner(0,YH+0.50); activate(HAMS,('gluteus maximus','longissimus','iliocostalis','gastrocnemius'),through=ERECT)
    def pose(p):
        e=smooth(p); _sit(YH,6+27*e,3+8*e,z=0.137+0.012*e); rot('neck',R(4+6*e),'X'); _legs_out(0.05)
        for sgn,s in ((1,'L'),(-1,'R')):
            _clav(s,sgn,-6*e,0); hp,kn,an=PB['thigh'+s].head.copy(),PB['shin'+s].head.copy(),PB['foot'+s].head.copy(); t=0.50+0.42*e; c=hp.lerp(an,t); rr=0.096-0.046*e; _clasp(s,sgn,hp,an,rr,t,(sgn*0.25,0,1),(-sgn*0.25,-1,0),(sgn*0.8,0.4,-0.3))
        go=_back_hands(z=1.35)
        with _As(): _half_kneel('R',lean=8+20*e,cv=4+3*e,front=0.32,fx=0.29,toe=0.22,ky=-0.02,dy=0.02-0.15*e,nk=8-10*e); go()
        return {}
    return dict(F=0.0,pose=pose,update=lambda st_,p:None,cam=tuple(OPT.get('shp_cam',((2.65,YH-1.75,1.35),(0.0,YH+0.0,0.50),44))))
@ex
def seated_glute_partner():
    # Seated_Glute: sitting, left knee bent, the right ankle over it, hands on the floor behind; the partner stands behind and presses the back forward to the shin
    OPT.setdefault('pronfix',1); YH=Y0-0.20; floor_mat(YH-0.10,1.9); _partner(0,YH+0.66); activate(('gluteus maximus right','gluteus medius right','piriformis right'),('gluteus minimus right','tensor fasciae latae right','longissimus','iliocostalis'),through=ERECT)
    def pose(p):
        e=smooth(p); _sit(YH,-20+17*e,2+5*e,z=0.137); rot('neck',R(10-4*e),'X'); hL=PB['thighL'].head.copy(); leg('L',1,(0.10,YH-0.43,0.081),(0.05,-0.4,1.0),(0.06,-0.93,-0.36)); upd()
        kL,aL=PB['shinL'].head.copy(),PB['footL'].head.copy(); hR=PB['thighR'].head.copy(); u=(kL-hL).normalized(); A=hL.lerp(kL,0.86)+Vector((0.075,-0.02,0.095)); leg('R',-1,A,(-1.0,-0.25,0.50),(0.75,-0.55,0.35))
        for sgn,s in ((1,'L'),(-1,'R')): sh=PB['upper'+s].head.copy(); w=Vector((sgn*0.33,YH+0.20,0.045)); d=w-sh; w=sh+d*min(1.0,0.508/d.length); _palms_mat(s,sgn,w,hd=(sgn*0.5,0.85,0),pole=(0.5,0.9,0.2))
        go=_back_hands(z=1.37)
        with _As(): _stagger('L',hz=0.70-0.02*e,lean=42+8*e,cv=5,yf=-0.10,yb=0.46,dy=0.14-0.04*e,nk=0); go()
        return {}
    return dict(F=0.0,pose=pose,update=lambda st_,p:None,cam=tuple(OPT.get('sgp_cam',((-2.85,YH-1.65,1.35),(0.0,YH+0.16,0.60),40))))
def _wrists(k=0.80):
    o={}
    for s in 'LR': o[s]=(PB['fore1'+s].head.copy(),PB['hand'+s].head.copy(),PB['hand'+s].tail.copy())
    return o
@ex
def seated_biceps_partner():
    # Seated_Biceps: sitting, leaning a little forward, both arms straight back with the palms facing each other; the kneeling partner holds the wrists and raises them
    OPT.setdefault('pronfix',1); YH=Y0-0.30; floor_mat(YH+0.02,2.0); _partner(0,YH+0.72); activate(('biceps brachii',),('brachialis','clavicular part of&deltoid','coracobrachialis','pectoralis major'))
    def pose(p):
        e=smooth(p); _sit(YH,20+4*e,5,z=0.140); rot('neck',R(-4),'X'); _legs_out(0.04,k=0.16); a=R(60+25*e)
        for sgn,s in ((1,'L'),(-1,'R')): _clav(s,sgn,8,4*e); sh=PB['upper'+s].head.copy(); d=Vector((sgn*0.10,math.sin(a),-math.cos(a))).normalized(); arm(s,sgn,sh+d*0.512,(sgn*0.4,-0.3,-1.0),(-sgn,0,0),curl=(0.25,0.35,0.25),grab=False); _orient(s,d,Vector((-sgn,0,0))); _hook(s,(0.15,0.2,0.15))
        W=_wrists()
        with _As():
            _half_kneel('R',lean=20-14*e,cv=8-5*e,front=0.36,wx=0.15,dy=-0.06+0.05*e,nk=10)
            for sgn,s in ((1,'L'),(-1,'R')): f,w,h=W[s]; _clasp(s,sgn,_pl(f),_pl(w),0.031,0.93,_pd((sgn*1.0,0.25,0.45)),_pd((0.0,-0.25,-1.0)),(sgn*0.8,0.8,-0.5))
        return {}
    return dict(F=0.0,pose=pose,update=lambda st_,p:None,cam=tuple(OPT.get('sbp_cam',((-2.85,YH-1.15,1.25),(0.0,YH+0.18,0.55),41))))
@ex
def seated_front_deltoid_partner():
    # Seated_Front_Deltoid: sitting, straight arms out to the sides with the palms down, taken back by the kneeling partner who holds the wrists
    OPT.setdefault('pronfix',1); YH=Y0-0.30; floor_mat(YH+0.02,2.0); _partner(0,YH+0.72); activate(('clavicular part of&deltoid','pectoralis major'),('acromial part of&deltoid','biceps brachii','coracobrachialis','serratus anterior'))
    def pose(p):
        e=smooth(p); _sit(YH,9+3*e,4,z=0.140); rot('neck',R(-3),'X'); _legs_out(0.04,k=0.14); b=R(48+25*e)
        for sgn,s in ((1,'L'),(-1,'R')): _clav(s,sgn,8+8*e,4); sh=PB['upper'+s].head.copy(); d=Vector((sgn*math.cos(b),math.sin(b),-0.22)).normalized(); arm(s,sgn,sh+d*0.512,(sgn*0.3,-1.0,-0.4),(0,-0.2,-1),curl=(0.25,0.35,0.25),grab=False); _orient(s,d,Vector((0,-0.2,-1))); _hook(s,(0.12,0.15,0.12))
        W=_wrists()
        with _As():
            _half_kneel('R',lean=15-4*e,cv=6,front=0.36,wx=0.15,dy=-0.04+0.05*e,nk=8)
            for sgn,s in ((1,'L'),(-1,'R')): f,w,h=W[s]; _clasp(s,sgn,_pl(f),_pl(w),0.031,0.93,_pd((sgn*0.5,-0.8,0.5)),_pd((sgn*0.3,-0.2,-1.0)),(sgn*0.9,0.5,-0.5))
        return {}
    return dict(F=0.0,pose=pose,update=lambda st_,p:None,cam=tuple(OPT.get('sfp_cam',((2.55,YH-2.05,1.35),(0.0,YH+0.14,0.55),41))))
@ex
def behind_head_chest_partner():
    # Behind_Head_Chest_Stretch: sitting upright, hands behind the head; the partner stands behind and draws the elbows back
    OPT.setdefault('pronfix',1); OPT.setdefault('hinge',1); YH=Y0-0.20; floor_mat(YH-0.10,2.0); _partner(0,YH+0.52); activate(('pectoralis major',),('clavicular part of&deltoid','serratus anterior','pectoralis minor','latissimus dorsi'))
    def pose(p):
        e=smooth(p); _sit(YH,-4,1-2*e,z=0.137); rot('neck',R(6),'X'); _legs_out(0.05,k=0.13); Th=tf('head'); Rh=Th.to_3x3(); b=R(-24+34*e)
        for sgn,s in ((1,'L'),(-1,'R')): _clav(s,sgn,-2+12*e,10); w=Th@Vector((sgn*0.065,0.085,1.555)); arm(s,sgn,w,Vector((sgn*math.cos(b),math.sin(b),0.18)),Rh@Vector((-sgn*0.3,-1.0,0.0)),curl=FLAT,grab=False); _orient(s,Rh@Vector((-sgn*0.95,0.15,0.25)),Rh@Vector((0,-1,0)))
        E={s:(PB['upper'+s].head.copy(),PB['fore1'+s].head.copy(),PB['hand'+s].head.copy()) for s in 'LR'}
        with _As():
            _stagger('L',hz=0.785,lean=16-3*e,cv=8-2*e,yf=-0.10,yb=0.34,dy=0.0+0.03*e,nk=14)
            for sgn,s in ((1,'L'),(-1,'R')): u,k,w=E[s]; _clasp(s,sgn,_pl(u),_pl(k),0.046,0.90,_pd((sgn*0.55,-0.75,0.15)),_pd((sgn*0.25,0.1,-1.0)),(sgn*1.0,0.6,0.1))
        return {}
    return dict(F=0.0,pose=pose,update=lambda st_,p:None,cam=tuple(OPT.get('bhp_cam',((2.45,YH-2.35,1.45),(0.0,YH+0.06,0.74),38))))
def _overhead_arm(YH,elev,fl,ret,Pyaw=0.0):
    """sitting, legs apart, right hand on the floor beside the hip, the left arm up with the elbow bent and the hand behind the neck"""
    _sit(YH,2,2,z=0.137); rot('spine2',R(-2-ret*0.3),'Y'); rot('spine3',R(-2-ret*0.4),'Y'); rot('neck',R(3+ret*0.5),'Y'); _legs_out(0.32); _clav('L',1,2,20)
    sR=PB['upperR'].head.copy(); w=Vector((-0.30,YH+0.03,0.045)); d=w-sR; w=sR+d*min(1.0,0.508/d.length); _palms_mat('R',-1,w,hd=(-0.8,-0.6,0),pole=(0.6,0.9,0.1))
    sh=PB['upperL'].head.copy(); a=R(elev); u=Vector((math.sin(a)*0.92,OPT.get('oa_f',-0.36)+0.004*ret*6,-math.cos(a))).normalized(); k=R(fl); bk=Vector((OPT.get('oa_b',-0.80),0.90,0)); bk=(bk-u*bk.dot(u)).normalized(); f=(u*math.cos(k)+bk*math.sin(k)).normalized(); lu=PB['upperL'].bone.length; lf=(PB['fore3L'].bone.tail_local-PB['fore1L'].bone.head_local).length; E=sh+u*lu; W=E+f*lf
    arm('L',1,W,tuple(E-(sh+W)/2),(-0.2,-1,0),curl=(0.25,0.35,0.25),grab=False,via=(0.35,-1,0.4)); _orient('L',f,Vector((-0.1,-1,-0.15))); _hook('L',(0.15,0.2,0.15)); return sh,E,W
@ex
def overhead_lat_partner():
    # Overhead_Lat: sitting, one arm up with the elbow bent; the partner behind holds the upper arm near the elbow and the wrist and draws the elbow further up and over
    OPT.setdefault('pronfix',1); OPT.setdefault('hinge',1); YH=Y0-0.10; floor_mat(YH-0.15,2.0); _partner(0.12,YH+0.465); activate(('latissimus dorsi left','teres major left'),('long head of triceps brachii left','external oblique left','serratus anterior left','infraspinatus left'))
    def pose(p):
        e=smooth(p); sh,E,W=_overhead_arm(YH,140+17*e,112,12*e)
        with _As():
            _half_kneel('R',lean=2,cv=3,front=0.40,wx=0.13,fx=0.21,toe=0.2,nk=14,dy=0.0)
            _clasp('L',1,_pl(sh),_pl(E),0.050,0.86,_pd((0.9,-0.35,0.1)),_pd((-0.1,-0.9,0.35)),(1.0,0.5,-0.4)); _clasp('R',-1,_pl(E),_pl(W),0.032,0.90,_pd((-0.35,0.9,0.1)),_pd((-0.2,0.0,-1.0)),(-1.0,0.4,-0.2))
        return {}
    return dict(F=0.0,pose=pose,update=lambda st_,p:None,cam=tuple(OPT.get('olp_cam',((2.85,YH-1.25,1.35),(0.03,YH+0.06,0.68),40))))
@ex
def overhead_triceps_partner():
    # Overhead_Triceps: the same position; the partner keeps the elbow in place and presses the wrist down so that the elbow bends further
    OPT.setdefault('pronfix',1); OPT.setdefault('hinge',1); YH=Y0-0.10; floor_mat(YH-0.15,2.0); _partner(0.10,YH+0.50); activate(('triceps brachii&left',),('latissimus dorsi left','teres major left'))
    def pose(p):
        e=smooth(p); sh,E,W=_overhead_arm(YH,150+4*e,96+40*e,4)
        with _As():
            _half_kneel('R',lean=2,cv=3,front=0.40,wx=0.13,fx=0.21,toe=0.2,nk=14,dy=0.0)
            _clasp('L',1,_pl(sh),_pl(E),0.050,0.86,_pd((0.9,-0.35,0.1)),_pd((-0.1,-0.9,0.35)),(1.0,0.5,-0.4)); _clasp('R',-1,_pl(E),_pl(W),0.032,0.90,_pd((-0.35,0.9,0.1)),_pd((-0.2,0.0,-1.0)),(-1.0,0.4,-0.2))
        return {}
    return dict(F=0.0,pose=pose,update=lambda st_,p:None,cam=tuple(OPT.get('otp_cam',((2.85,YH-1.25,1.35),(0.03,YH+0.06,0.68),40))))
@ex
def standing_towel_triceps_extension():
    # Standing_Towel_Triceps_Extension: standing, both fists hold one end of a towel overhead, the partner behind holds the other end and resists; upper arms still, extend the elbows
    OPT.setdefault('pronfix',1); OPT.setdefault('hinge',1); YP=0.88; _partner(0,Y0+YP); tw=_tube('towel',0.017,mat('towel',(0.10,0.24,0.42),0.9)); activate(('triceps brachii',),('anconeus','clavicular part of&deltoid','rectus abdominis'))
    def pose(p):
        e=smooth(p); _tall(wx=0.14); rot('neck',R(4),'X'); g={}; k=R(122-110*e); lu=PB['upperL'].bone.length; lf=(PB['fore3L'].bone.tail_local-PB['fore1L'].bone.head_local).length; upd()
        for sgn,s in ((1,'L'),(-1,'R')):
            _clav(s,sgn,0,20); sh=PB['upper'+s].head.copy(); u=Vector((-sgn*0.10,-0.12,1.0)).normalized(); bk=(Vector((-sgn*0.10,1,0.1))); bk=(bk-u*bk.dot(u)).normalized(); E=sh+u*lu; f=(u*math.cos(k)+bk*math.sin(k)).normalized(); G=E+f*(lf+0.070); G.x=sgn*0.040; G=E+(G-E).normalized()*(lf+0.070); ax=Vector((0,0.25,1)); g[s]=arm(s,sgn,G,tuple(E-(sh+G)/2),(-sgn,0,0),bar=tuple(f.cross(Vector((1,0,0)))),via=(sgn*0.1,-1,0.4))
        A=(g['L']+g['R'])/2
        with _As():
            _stagger('L',hz=0.80,lean=2+2*e,cv=2,yf=-0.12,yb=0.22,nk=-6); h={}; C=Vector((0,Y0-0.42,1.24+0.10*e)); bd=Vector((0,-0.50,0.86)).normalized()
            for sgn,s in ((1,'L'),(-1,'R')): h[s]=arm(s,sgn,C-bd*(0.0 if s=='L' else 0.095),(sgn*0.7,0.5,-1.0),(-sgn,0,0),bar=tuple(bd),sq=0.03)
            h={s:PART['M']@v for s,v in h.items()}
        return dict(A=A,h=h,bd=bd)
    def update(st_,p):
        A=st_['A']; hL,hR=st_['h']['L'],st_['h']['R']; b=st_['bd']; d=(A-hL-b*0.055).normalized(); _set_tube(tw,[A+d*0.065,A,hL+b*0.055,hL,hR,hR-b*0.05,hR-b*0.07+Vector((0,0.02,-0.12))],rnd=0.03)
    return dict(F=0.0,pose=pose,update=update,cam=tuple(OPT.get('stt_cam',((-3.25,Y0-0.55,1.45),(0.0,Y0+0.40,1.00),34))))
