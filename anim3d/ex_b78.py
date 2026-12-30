# batch 79: partner stretches on the floor, manual hamstring curl, medicine ball full twist back to back (second figure: ex_b77.py)
_XS=((1,'L'),(-1,'R'))
def _shank(s): return PB['shin'+s].head.copy(),PB['foot'+s].head.copy()
@ex
def adductor_groin_partner():
    # Adductor_Groin: on the back with the straight legs raised; the partner stands at the feet, holds the ankles from the inside and moves the legs apart
    OPT.setdefault('pronfix',1); YH=Y0+0.10; floor_mat(YH+0.12,2.0); _partner(0,YH-0.64,180); activate(('adductor longus','adductor magnus','adductor brevis','gracilis','pectineus'),('semitendinosus','semimembranosus'))
    def pose(p):
        e=smooth(p); supine(0.135,YH); aim('neck',(0,1,0.22)); aim('head',(0,1,0.22)); b=R(9+21*e); a=R(66+2*e); K={}
        for sgn,s in _XS:
            d=Vector((sgn*math.sin(b),-math.cos(b)*math.cos(a),math.cos(b)*math.sin(a))); aim('thigh'+s,d); aim('shin'+s,d); up=Vector((sgn*0.25,0.75,0.55)); up=(up-d*up.dot(d)).normalized(); aim('foot'+s,up*0.92+d*0.38); K[s]=_shank(s)+(d,)
            sh=PB['upper'+s].head.copy(); arm(s,sgn,(sh.x+sgn*0.24,sh.y-0.43,0.045),(sgn*0.6,0.5,0.3),(0,0,-1),curl=FLAT,grab=False); _orient(s,Vector((sgn*0.35,-1,0)),Vector((0,0,-1)))
        with _As():
            _stagger('L',hz=0.77-0.02*e,lean=20+14*e,cv=6,yf=-0.12,yb=0.26,dy=0.0,nk=4)
            for sgn,s in _XS: k,an,d=K['R' if s=='L' else 'L']; w=-sgn; _clasp(s,sgn,_pl(k),_pl(an),0.040,0.90,_pd((-w*0.9,-0.35,-0.1)),_pd((0,0.8,0.3)),(sgn*0.8,0.4,-0.9))
        return {}
    return dict(F=0.0,pose=pose,update=lambda st_,p:None,cam=tuple(OPT.get('agp_cam',((2.35,YH+1.50,1.55),(0.0,YH-0.16,0.66),37))))
@ex
def lying_bent_leg_groin_partner():
    # Lying_Bent_Leg_Groin: on the back, knees bent, soles together; the partner kneels at the feet and presses the knees toward the floor
    OPT.setdefault('pronfix',1); OPT.setdefault('hingemax',45); YH=Y0+0.05; floor_mat(YH+0.05,2.15); _partner(0,YH-0.87,180); activate(('adductor longus','adductor magnus','adductor brevis','gracilis','pectineus'),('rectus femoris',))
    def pose(p):
        e=smooth(p); supine(0.135,YH); aim('neck',(0,1,0.22)); aim('head',(0,1,0.22)); K={}
        for sgn,s in _XS:
            an=Vector((sgn*0.045,YH-0.44,0.085)); t=R(52-28*e); leg(s,sgn,an,(sgn*math.cos(t),-0.1,math.sin(t)),(-sgn*0.10,-0.95,-0.15)); K[s]=(PB['thigh'+s].head.copy(),)+_shank(s)
            sh=PB['upper'+s].head.copy(); arm(s,sgn,(sh.x+sgn*0.26,sh.y-0.42,0.045),(sgn*0.6,0.5,0.3),(0,0,-1),curl=FLAT,grab=False); _orient(s,Vector((sgn*0.35,-1,0)),Vector((0,0,-1)))
        with _As():
            _half_kneel('R',lean=30+10*e,cv=7,front=0.36,wx=0.17,fx=0.30,toe=0.3,ky=-0.06,dy=-0.06-0.08*e,nk=-4)
            for sgn,s in _XS: h,k,an=K['R' if s=='L' else 'L']; w=-sgn; u=(k-h).normalized(); n=Vector((-w*0.55,-0.10,0.83)); n=(n-u*n.dot(u)).normalized(); _press(s,sgn,_pl(h.lerp(k,0.90)+n*0.062),_pd(n),_pd((w*0.65,0.75,0)),(sgn*0.8,0.5,0.1),bow=0.12)
        return {}
    return dict(F=0.0,pose=pose,update=lambda st_,p:None,cam=tuple(OPT.get('lbg_cam',((2.35,YH+1.55,1.45),(0.0,YH-0.16,0.40),42))))
@ex
def lying_crossover_partner():
    # Lying_Crossover: on the back, the bent left leg crosses over the straight right one; the partner kneels at the left side, one hand keeps the shoulder down, the other presses the knee toward the floor
    OPT.setdefault('pronfix',1); YH=Y0+0.05; floor_mat(YH+0.02,2.15); _partner(0.48,YH+0.20,-90); C_={}; activate(('gluteus medius left','tensor fasciae latae left','gluteus minimus left'),('gluteus maximus&left','external oblique&right','piriformis left','quadratus lumborum left'))
    def pose(p):
        e=smooth(p); _anchor(C_,lambda:supine(0.135,YH),0.095); supine(0.135,YH); _roll_low(1,1.0,34+22*e); _hold(C_,0.02+0.01*e,-1); aim('neck',(0.10,1,0.22)); aim('head',(0.12,1,0.22)); hR=PB['thighR'].head.copy(); d=Vector((C_['R'].x-hR.x,-0.80,C_['R'].z-hR.z)).normalized(); aim('thighR',d); aim('shinR',d); aim('footR',(-0.05,-0.42,0.90))
        hL=PB['thighL'].head.copy(); td=Vector((-0.50-0.22*e,-0.50,0.52-0.50*e)).normalized(); k=hL+td*PB['thighL'].bone.length; sd=Vector((-0.10,-0.92,-0.40+0.33*e)).normalized(); an=k+sd*PB['shinL'].bone.length*0.9995; an.z=max(an.z,0.085); leg('L',1,an,tuple(k-(hL+an)/2),(-0.60,-0.62,0.30))
        k=PB['shinL'].head.copy(); sL=PB['upperL'].head.copy(); Tc=tf('chest').to_3x3()
        for sgn,s in _XS: sh=PB['upper'+s].head.copy(); arm(s,sgn,(sh.x+sgn*0.42,sh.y+(-0.24 if sgn<0 else 0.26),0.045),(sgn*0.2,0.6,0.5),(0,0,1),curl=(0.25,0.35,0.25),grab=False); _orient(s,Vector((sgn*1.0,-0.4 if sgn<0 else 0.5,0)),Vector((0,0,1))); _hook(s,(0.15,0.2,0.15))
        with _As():
            _half_kneel('R',roll=-26,lean=48+6*e,cv=10,front=0.10,wx=0.14,fx=0.36,toe=0.4,ky=-0.05,dy=-0.06-0.05*e,nk=-4); u=(k-hL).normalized(); n=Vector((0.45+0.1*e,0.05,0.85)); n=(n-u*n.dot(u)).normalized()
            _press('L',1,_pl(hL.lerp(k,0.80)+n*0.072),_pd(n),_pd((-0.9,-0.3,0)),(1.0,0.4,0.1),bow=0.10); _press('R',-1,_pl(sL+Vector((-0.015,-0.01,0.066))),_pd((0.1,0,1)),_pd((-0.75,0.65,0)),(-1.0,0.4,0.1),bow=0.10)
        return {}
    return dict(F=0.0,pose=pose,update=lambda st_,p:None,cam=tuple(OPT.get('lcp_cam',((-1.75,YH-2.55,1.65),(0.02,YH+0.0,0.36),44))))
@ex
def lying_glute_partner():
    # Lying_Glute: on the back, the left hip bent with the shin across the body; the partner kneels at the right side, holds the knee and the ankle and presses both toward the chest
    OPT.setdefault('pronfix',1); OPT.setdefault('hingemax',80); YH=Y0+0.05; floor_mat(YH+0.02,2.15); _partner(-0.52,YH-0.14,90); activate(('gluteus maximus&left','piriformis left','gluteus medius left'),('gluteus minimus left','obturator','long head of biceps femoris left'))
    def pose(p):
        e=smooth(p); supine(0.135,YH); aim('neck',(0,1,0.22)); aim('head',(0,1,0.22)); hR=PB['thighR'].head.copy(); d=Vector((-0.03,-0.80,0.095-hR.z)).normalized(); aim('thighR',d); aim('shinR',d); aim('footR',(-0.12,-0.36,0.93))
        hL=PB['thighL'].head.copy(); a=R(76+34*e); td=Vector((0.22,-math.cos(a),math.sin(a))).normalized(); k=hL+td*PB['thighL'].bone.length; sd=Vector((-0.88,-0.30+0.22*e,-0.16)).normalized(); an=k+sd*PB['shinL'].bone.length*0.9995; leg('L',1,an,tuple(k-(hL+an)/2),tuple(sd*0.35+Vector((0.1,-0.30-0.3*e,0.75)))); k,an=_shank('L')
        for sgn,s in _XS: sh=PB['upper'+s].head.copy(); arm(s,sgn,(sh.x+sgn*(0.10 if sgn<0 else 0.26),sh.y-(0.48 if sgn<0 else 0.42),0.045),(sgn*0.6,0.5,0.3),(0,0,-1),curl=FLAT,grab=False); _orient(s,Vector((sgn*0.15,-1,0)),Vector((0,0,-1)))
        with _As():
            _half_kneel('L',lean=42+2*e,cv=8,front=0.14,wx=0.15,fx=0.32,toe=0.35,ky=0.0,dy=-0.06-0.06*e,nk=0)
            _clasp('R',-1,_pl(k),_pl(an),0.040,0.88,_pd((0,-0.95,0.15)),_pd((0.3,0.0,-0.9)),(-0.9,0.3,-0.6)); u=(k-hL).normalized(); n=Vector((0.0,-0.75,0.55)); n=(n-sd*n.dot(sd)).normalized(); _press('L',1,_pl(k+n*0.058-td*0.015),_pd(n),_pd((0.95,0.1,0.25)),(0.9,0.4,0.1),bow=0.22)
        return {}
    return dict(F=0.0,pose=pose,update=lambda st_,p:None,cam=tuple(OPT.get('lgp_cam',((2.45,YH-2.05,1.45),(-0.10,YH-0.02,0.42),44))))
@ex
def lying_hamstring_partner():
    # Lying_Hamstring: on the back, the straight left leg raised; the partner kneels by the leg, one hand behind the ankle, the other above the knee, and moves the leg toward the head
    OPT.setdefault('pronfix',1); YH=Y0+0.05; floor_mat(YH+0.02,2.15); _partner(0.29,YH-0.57,180); activate(tuple(m+' left' for m in HAMS),('gluteus maximus&left','gastrocnemius&left','medial head of gastrocnemius left','lateral head of gastrocnemius left'))
    def pose(p):
        e=smooth(p); supine(0.135,YH); aim('neck',(0,1,0.22)); aim('head',(0,1,0.22)); hR=PB['thighR'].head.copy(); d=Vector((-0.03,-0.80,0.095-hR.z)).normalized(); aim('thighR',d); aim('shinR',d); aim('footR',(-0.12,-0.36,0.93))
        hL=PB['thighL'].head.copy(); a=R(58+28*e); d=Vector((0.05,-math.cos(a),math.sin(a))).normalized(); aim('thighL',d); aim('shinL',d); up=Vector((0,math.sin(a),math.cos(a))); aim('footL',up*0.95+d*0.30); k,an=_shank('L')
        for sgn,s in _XS: sh=PB['upper'+s].head.copy(); arm(s,sgn,(sh.x+sgn*0.20,sh.y-0.45,0.045),(sgn*0.6,0.5,0.3),(0,0,-1),curl=FLAT,grab=False); _orient(s,Vector((sgn*0.25,-1,0)),Vector((0,0,-1)))
        with _As():
            _half_kneel('R',lean=12+16*e,cv=6,front=0.36,wx=0.12,fx=0.17,toe=0.1,ky=0.0,dy=0.02-0.16*e,nk=2)
            _clasp('L',1,_pl(k),_pl(an),0.040,0.88,_pd(-up+Vector((0.25,0,0))),_pd((-1.0,0.0,0.0)),(1.0,0.4,-0.4)); _clasp('R',-1,_pl(k),_pl(an),0.052,0.36,_pd(up*0.35+Vector((1.0,0,0))),_pd(up+Vector((-0.35,0,0.0))),(-1.0,0.3,-0.6))
        return {}
    return dict(F=0.0,pose=pose,update=lambda st_,p:None,cam=tuple(OPT.get('lhp_cam',((-2.55,YH-1.75,1.45),(0.05,YH-0.10,0.52),43))))
@ex
def lying_prone_quadriceps_partner():
    # Lying_Prone_Quadriceps: face down, the left knee bent and the thigh a little off the floor; the kneeling partner holds the knee and the ankle and brings the heel to the glute
    OPT.setdefault('pronfix',1); YH=Y0-0.45; HY=YH+0.55; floor_mat(YH+0.55,2.15); _partner(0.50,HY+0.28,-90); activate(('rectus femoris left','vastus lateralis left','vastus medialis left','vastus intermedius left'),('iliacus','psoas','tensor fasciae latae left'))
    def pose(p):
        e=smooth(p); _prone_lie(YH,0,-8); hL=PB['thighL'].head.copy(); t=R(9+8*e); d=Vector((0.10,math.cos(t),math.sin(t))).normalized(); f,top,an=_fold_leg('L',1,d,(0,0,1),84+44*e); k=PB['shinL'].head.copy()
        for sgn,s in _XS: sh=PB['upper'+s].head.copy(); _palms_mat(s,sgn,(sgn*0.12,sh.y-0.25,0.05),hd=(-sgn*0.75,-0.5,0),pole=(1.0,-0.1,0.0))
        sd=(an-k).normalized()
        with _As():
            _half_kneel('R',lean=46+2*e,cv=10,front=0.12,wx=0.16,fx=0.34,toe=0.35,ky=0.0,dy=0.05-0.02*e,nk=-18)
            _clasp('L',1,_pl(k),_pl(an),0.042,0.90,_pd(top+Vector((0.35,0,0))),_pd((-1.0,-0.2,0.0)),(1.0,0.4,-0.2)); n=Vector((0.55,0.45,-0.5)); n=(n-d*n.dot(d)).normalized(); _clasp('R',-1,_pl(hL),_pl(k),0.062,0.92,_pd((0.75,0.25,0.35)),_pd((0.1,0.55,-0.9)),(-0.9,0.4,-0.1))
        return {}
    return dict(F=0.0,pose=pose,update=lambda st_,p:None,cam=tuple(OPT.get('lpq_cam',((-2.55,HY+1.05,1.05),(0.10,HY+0.0,0.36),42))))
@ex
def prone_manual_hamstring():
    # Prone_Manual_Hamstring: face down with straight legs, the partner kneels at the feet with the hands on the heels and resists while the knees bend and straighten again
    OPT.setdefault('pronfix',1); YH=Y0-0.60; HY=YH+0.55; floor_mat(YH+0.65,2.2); _partner(0,HY+1.20,0); activate(HAMS,('gastrocnemius','medial head of gastrocnemius','lateral head of gastrocnemius','gluteus maximus'))
    def pose(p):
        e=smooth(p); _prone_lie(YH,0,-8); k_=R(8+88*e); K={}
        for sgn,s in _XS:
            hp=PB['thigh'+s].head.copy(); d=Vector((sgn*0.03,0.41,0.072-hp.z)).normalized(); aim('thigh'+s,d); sd=Vector((0,math.cos(k_),math.sin(k_))); aim('shin'+s,sd); bk=Vector((0,-math.sin(k_),math.cos(k_))); aim('foot'+s,sd*(0.90-0.45*e)-bk*(0.42+0.40*e)); aim('toe'+s,sd*(0.95-0.5*e)-bk*(0.25+0.45*e)); K[s]=_shank(s)+(bk,)
            sh=PB['upper'+s].head.copy(); _palms_mat(s,sgn,(sgn*0.12,sh.y-0.25,0.05),hd=(-sgn*0.75,-0.5,0),pole=(1.0,-0.1,0.0))
        with _As():
            _half_kneel('R',lean=58-14*e,cv=9,front=0.24,wx=0.17,fx=0.30,toe=0.3,ky=0.0,dy=0.26-0.38*e,nk=-12+8*e)
            for sgn,s in _XS: kn,an,bk=K[s]; _clasp(s,sgn,_pl(kn),_pl(an),0.038,0.97,_pd(bk+Vector((sgn*0.45,0,0))),_pd((-sgn*0.8,-0.35*(1-e),-0.2)),(sgn*1.0,0.4,-0.1))
        return {}
    return dict(F=0.0,pose=pose,update=lambda st_,p:None,cam=tuple(OPT.get('pmh_cam',((2.55,HY+0.05,1.45),(0.0,HY+0.42,0.40),36))))
@ex
def medicine_ball_full_twist():
    # Medicine_Ball_Full_Twist: back to back with a partner; turn with the ball to one side and hand it over, the partner carries it round to the other side; both keep turning (cyclic: hand-over at +x at t=0, at -x at t=0.5)
    OPT.setdefault('pronfix',1); OPT.setdefault('hinge',1); D=0.62; BR=0.115; _partner(0,Y0+D,180); mb=_mball(BR); activate(('external oblique','internal oblique','rectus abdominis'),('gluteus medius','serratus anterior','clavicular part of&deltoid','multifidus','longissimus')); HZ=1.10; HX=0.37
    AE=math.atan2(HX,-D/2); RE=math.hypot(HX,D/2)
    def figure(c,held,up):
        """own axes; c = cos of the phase (1 = turned to the left), held = 1 while this one carries the ball"""
        s_=math.copysign(abs(c)**0.92,c); ph=AE*s_; r=0.40+(RE-0.40)*abs(s_)**3; z=HZ-0.05*(1-c*c); P=Vector((r*math.sin(ph),Y0-r*math.cos(ph),z)); tw=ph*0.72; hip=R(30)*s_
        reset(); rot('pelvis',R(4),'X'); rot('pelvis',hip,'Z'); move('pelvis',(0.025*s_,Y0+0.02,0.792)); q=tw-hip
        for b,k in (('spine1',0.22),('spine2',0.27),('spine3',0.29),('chest',0.22)): rot(b,q*k,'Z')
        rot('neck',R(12)*s_,'Z'); rot('head',R(14)*s_,'Z'); rot('head',R(8),'X')
        for sgn,s in _XS: x_=max(0.0,-sgn*s_); _clav(s,sgn,-16*x_*x_,0)      # the arm that crosses the body reaches with the shoulder blade
        for sgn,s in _XS:
            lift=max(0.0,-sgn*s_); lift=lift*lift; leg(s,sgn,(sgn*0.17,Y0+0.0-0.035*lift,0.068+0.045*lift),(sgn*0.25,-1,0.05),tuple(Vector((sgn*0.14,-0.93,-0.36)).lerp(Vector((-sgn*0.12,-0.80,-0.60)),lift)))
        rd=Vector((math.sin(ph),-math.cos(ph),0)); sd=Vector((math.cos(ph),math.sin(ph),0)); g=0.030*(1-held); N={}; F={}
        for sgn,s in _XS: N[s]=(sd*sgn*0.90-rd*0.35+Vector((0,0,up))); F[s]=rd*0.9+Vector((0,0,-0.25*up))
        pr=Matrix.Rotation(tw,3,'Z'); _ball_hands(P,BR+g,N,F,{'L':pr@Vector((0.9,0.3,-0.9)),'R':pr@Vector((-0.9,0.3,-0.9))}); return P      # elbow poles turn with the trunk (fixed ones flipped the elbow at full twist)
    def pose(p):
        t=p%1.0; c=math.cos(2*math.pi*t); w=0.05; sq=lambda x:smooth(max(0.0,min(1.0,x)))
        hb=sq((t+w)/w) if t<0.5-w/2 else 1-sq((t-0.5)/w); hb=1.0 if t<=0.5 else 1-sq((t-0.5)/w); hb=max(hb,sq((t-(1-w))/w)); ha=1.0 if t>=0.5 else 1-sq(t/w); ha=max(ha,sq((t-(0.5-w))/w) if t<0.5 else 0.0)
        PA=figure(c,ha,0.42)
        with _As(): PBl=figure(-c,hb,-0.42)
        return dict(c=PA if t>=0.5 else PART['M']@PBl)
    def update(st_,p): mb.location=st_['c']
    return dict(F=0.0,pose=pose,update=update,cam=tuple(OPT.get('mft_cam',((3.0,Y0-1.35,1.65),(0.0,Y0+D/2,0.90),37))))
