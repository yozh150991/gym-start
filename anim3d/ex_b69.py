# batch 70: agility and balance — inline skating, moving claw run, carioca, wall acceleration drill, kneeling jump squat, balance board, Conan's wheel, side hop into a sprint, depth jump to a higher box, dumbbell seated box jump.  Cyclic
def _drill(body,feet,arms=None,lean=None,S=0.0,Sx=0.0,wk=None,props=(),scr=None,elb=46,tilt=None,yaw=None,out=0.40,cam=None,x_out=0.10,hands=None,post=None):
    """_plyo with more freedom: the ground may scroll forward (S) or sideways (Sx), at a changing speed (wk = keys of the share of the cycle's way covered), the hips turn (yaw), a foot may swing round the other one
    (8th element of a step = (forward, side) bulge of its path), hands(t) replaces the free arm swing"""
    OPT.setdefault('hinge',1); KW=[(a,b) for a,b,c,d in body]; KX=[(a,c) for a,b,c,d in body]; KZ=[(a,d) for a,b,c,d in body]
    def foot(s,t):
        X=[(e[0]+k,e[1]+k,e[2]+S*k,e[3]+Sx*k)+tuple(e[4:7])+(e[7] if len(e)>7 else (0.0,0.0),) for k in (-2,-1,0,1) for e in feet[s]]; i=max(j for j in range(len(X)) if X[j][0]<=t); a,b,w,x,z,arc,pp,bg=X[i]; w0,x0,z0=X[i-1][2:5]; nx=X[i+1][0] if i+1<len(X) else 9
        if t>=b: r=smooth(max(0.0,min(1.0,(t-(nx-0.085))/0.085))); l=1-smooth(min(1.0,(t-b)/0.045)); return w,x,z,-46*r-13*l,True
        v=(t-a)/(b-a); f=smooth(v)*0.5+v*0.5; pr=4*v*(1-v); up=smooth(min(1.0,v*1.7)) if z>z0 else smooth(max(0.0,(v-0.40)/0.60)); q=(-46*(1-smooth(min(1.0,v/0.35)))+pp*math.sin(math.pi*v)**0.7-13*smooth(max(0.0,(v-0.6)/0.4)))
        return w0+(w-w0)*f+bg[0]*pr,x0+(x-x0)*f+bg[1]*pr,z0+(z-z0)*up+arc*pr,q,False
    def pose(p):
        t=p%1.0; u=_wrapk(wk,t,1.0) if wk else t; W=S*u; WX=Sx*u; w=_wrapk(KW,t,S)-W; x=_wrapk(KX,t,Sx)-WX; z=_wrapk(KZ,t); ln=_wrapk(lean,t); reset(); move('pelvis',(x,Y0-w,TZ+z)); rot('pelvis',R(ln),'X')
        if tilt: rot('pelvis',R(_wrapk(tilt,t)),'Y')
        if yaw: a=R(_wrapk(yaw,t)); rot('pelvis',a,'Z'); rot('spine1',-a*0.4,'Z'); rot('spine3',-a*0.6,'Z')
        rot('chest',R(-0.16*ln),'X'); rot('neck',R(-0.55*ln),'X')
        for sgn,s in ((1,'L'),(-1,'R')):
            fw,fx,fz,q,gr=foot(s,t); an=-R(q); own=Vector((sgn*0.08,-math.cos(an),-math.sin(an))); _ball_leg(s,sgn,(fx-WX,Y0-0.145-(fw-W),TZ+BZ0+0.003+fz),q,x_out=x_out,pole=(0.16,-1,0.22),toe=tuple(own.lerp(Vector((sgn*0.08,-1,0)),1.0 if gr and q<=0 else 0.3)))
        upd(); st=dict(u=u,W=W,WX=WX)
        if hands: st.update(hands(t) or {})
        else:
            for sgn,s in ((1,'L'),(-1,'R')): a=_wrapk(arms[s],t); _swing_arm(s,sgn,a,elb,inw=-0.14+0.16*max(0.0,min(1.0,a/60)),out=out-0.16*max(0.0,min(1.0,a/90)))
        if OPT.get('gdbg'): print('DR %.3f'%t,'hip z %.2f w %.2f x %.2f'%(z,w,x),[(s,round((PB['foot'+s].head-PB['thigh'+s].head).length,3)) for s in 'LR'])
        return st
    def update(st_,p):
        if scr: scr(st_['u'])
        for o,w,x in props: d=w-st_['W']; _pput(o,d,x-st_['WX'],Y0-0.145)
        if post: post(st_)
    return dict(F=0.0,pose=pose,update=update,cam=tuple(OPT.get('dr_cam',cam or ((2.95,Y0-1.95,1.45),(0.0,Y0-0.10,0.98),32))))

@ex
def side_hop_sprint():
    # Side_Hop-Sprint: quick two-footed hops sideways over a cone and back, then a short sprint forward (to the next cone)
    activate(JP,('gluteus medius','adductor magnus','adductor longus','gastrocnemius','soleus','long head of biceps femoris','semitendinosus')); S=3.20; scr=_track(S,gap=0.40,w=1.30); cn=[(_cone(0.24),S*k,0.0) for k in (-1,0,1)]; X=0.25; d=0.085
    L=[(0.065,0.165,0.0,-X+d,0.0,0.30,-22),(0.225,0.325,0.0,X+d,0.0,0.30,-22),(0.47,0.60,1.30,X+d,0.0,0.34,-52),(0.68,0.80,2.55,X+d,0.0,0.34,-52),(0.875,0.965,S,X+d,0.0,0.16,-20)]
    Rr=[(0.065,0.165,0.0,-X-d,0.0,0.30,-22),(0.225,0.325,0.0,X-d,0.0,0.30,-22),(0.375,0.50,0.66,X-d,0.0,0.22,-34),(0.575,0.70,1.93,X-d,0.0,0.34,-52),(0.78,0.90,S,X-d,0.0,0.30,-44)]
    return _drill([(0.0,0.0,X,0.690),(0.06,0.0,X-0.03,0.735),(0.115,0.0,0.0,0.985),(0.165,0.0,-X+0.05,0.765),(0.195,0.0,-X+0.01,0.680),(0.23,0.0,-X+0.05,0.745),(0.28,0.0,0.0,0.985),(0.325,0.02,X-0.05,0.765),(0.36,0.08,X,0.690),(0.42,0.30,X,0.740),(0.50,0.72,X,0.770),(0.60,1.35,X,0.785),(0.70,1.98,X,0.785),(0.80,2.58,X,0.775),(0.90,3.06,X,0.740),(0.965,3.19,X,0.700)],{'L':L,'R':Rr},
        {'L':[(0.0,-4),(0.05,-24),(0.115,44),(0.195,-20),(0.28,44),(0.36,-10),(0.44,46),(0.54,-42),(0.64,52),(0.74,-42),(0.84,44),(0.93,6)],'R':[(0.0,-4),(0.05,-24),(0.115,44),(0.195,-20),(0.28,44),(0.36,-10),(0.44,-40),(0.54,52),(0.64,-42),(0.74,52),(0.84,-34),(0.93,2)]},
        [(0.0,22),(0.06,16),(0.115,8),(0.195,22),(0.28,8),(0.36,26),(0.42,34),(0.52,24),(0.64,17),(0.80,12),(0.90,12)],S=S,wk=[(0.0,0.0),(0.36,0.012),(0.50,0.200),(0.60,0.400),(0.70,0.605),(0.80,0.800),(0.92,0.975)],scr=scr,props=cn,elb=66,tilt=[(0.0,0),(0.07,-6),(0.16,7),(0.20,4),(0.24,7),(0.32,-6),(0.38,0),(0.8,0)],cam=((2.55,Y0-2.75,1.50),(0.0,Y0-0.05,0.93),33))

@ex
def depth_jump_leap():
    # Depth_Jump_Leap: drop off a low box, rebound at once with both feet onto a higher box; step down to the next low box
    activate(JP,JS); S=2.20; H1=0.34; H2=0.58; scr=_track(S,gap=0.44,w=1.15); bx=[(_pbox(H1,0.64,0.50),S*k-0.02,0.0) for k in (-1,0,1,2)]+[(_pbox(H2,0.64,0.52),S*k+1.55,0.0) for k in (-2,-1,0,1)]; X=0.13
    two=[(0.09,0.255,0.76,0.0,0.02,-14),(0.345,0.525,1.52,H2,0.13,-12)]; F={s:[(a,b,w,sg*X,z,c,q) for a,b,w,z,c,q in two] for s,sg in (('L',1),('R',-1))}; F['R'].append((0.700,0.815,S,-X,H1,0.05,-22)); F['L'].append((0.835,0.940,S,X,H1,0.07,-26))
    return _drill([(0.0,0.0,0,H1+0.790),(0.09,0.08,0,H1+0.775),(0.17,0.42,0,H1+0.69),(0.255,0.70,0,0.785),(0.305,0.75,0,0.580),(0.355,0.86,0,0.810),(0.44,1.20,0,1.44),(0.525,1.47,0,H2+0.70),(0.575,1.51,0,H2+0.58),(0.68,1.55,0,H2+0.785),(0.80,1.92,0,H1+0.755),(0.94,2.17,0,H1+0.785)],F,BOTH([(0.0,4),(0.10,16),(0.20,-8),(0.305,-48),(0.37,58),(0.45,122),(0.53,54),(0.61,24),(0.72,2),(0.84,12)]),
        [(0.0,4),(0.12,7),(0.25,17),(0.31,36),(0.37,10),(0.45,10),(0.53,28),(0.585,34),(0.68,8),(0.78,14),(0.94,5)],S=S,wk=[(0.0,0.0),(0.09,0.03),(0.255,0.31),(0.33,0.37),(0.525,0.665),(0.66,0.71),(0.80,0.87),(0.94,0.985)],scr=scr,props=bx,cam=((3.30,Y0-2.15,1.75),(0.0,Y0-0.10,1.20),27))

def _goblet_hands(db,cy=0.285,cz=1.245):
    """vertical dumbbell in front of the chest, both palms up under its top head (the goblet grip of goblet_squat)"""
    Tc=tf('chest'); Rc=Tc.to_3x3(); c=Tc@Vector((0,-cy,cz)); up=(Rc@Vector((0,0,1))).normalized(); fw=(Rc@Vector((0,-1,0))).normalized(); xs=(Rc@Vector((1,0,0))).normalized(); HC=c+up*0.11; HR=0.065; HH=0.08
    def dcyl(q):
        v=q-HC; a=v.dot(up); r=(v-up*a).length; aa=abs(a)-HH/2; rr=r-HR; return max(aa,rr) if (aa<=0 and rr<=0) else math.hypot(max(aa,0.0),max(rr,0.0))
    for sgn,s in ((1,'L'),(-1,'R')):
        hd_=(fw*0.55+xs*sgn*0.85).normalized(); W=HC-up*(HH/2+0.024)+xs*sgn*0.066-hd_*0.080
        for _ in range(4):
            arm(s,sgn,W,Rc@Vector((sgn*0.4,-0.2,-1)),up,grab=False); aim('hand'+s,hd_); upd(); ka_,u_,w_=hand_frame(s); bd=(PB['hand'+s].tail-PB['hand'+s].head).normalized(); w2=(w_-w_.dot(bd)*bd).normalized(); wp=(up-up.dot(bd)*bd).normalized(); rot('hand'+s,math.atan2(bd.dot(w2.cross(wp)),w2.dot(wp)),bd); upd(); g_=palm_dist(s,dcyl,pt=0.024)
            if abs(g_)<0.0015: break
            W=W+up*g_
        close_fingers(s,0.75); cup_shape(s,dcyl,ft=0.012); KA[s]=(PB['index0'+s].head-PB['little0'+s].head).normalized()
    return dict(c=c,up=up)

@ex
def dumbbell_seated_box_jump():
    # Dumbbell_Seated_Box_Jump: seated on a bench, a dumbbell held at the chest; lean forward, jump onto the box, absorb; step down and sit again
    activate(JP,JS); H=0.42; b=_pbox(H,0.66,0.52); b.location=(0,Y0-0.145-0.74,0); bench_x(0,Y0+0.40,0.42,0.95,0.30); db=dumbbell(0.065,0.07,0.08); X=0.12
    two=[(0.205,0.325,0.72,H,0.14,-10)]; F={s:[(a,b_,w,sg*X,z,c,q) for a,b_,w,z,c,q in two] for s,sg in (('L',1),('R',-1))}; F['R'].append((0.545,0.655,0.0,-X,0.0,0.05,-20)); F['L'].append((0.680,0.790,0.0,X,0.0,0.06,-18))
    return _drill([(0.0,-0.36,0,0.505),(0.08,-0.36,0,0.505),(0.155,-0.27,0,0.535),(0.21,-0.02,0,0.780),(0.27,0.34,0,1.17),(0.325,0.60,0,H+0.68),(0.375,0.64,0,H+0.57),(0.47,0.70,0,H+0.785),(0.55,0.66,0,H+0.765),(0.655,0.24,0,0.775),(0.79,0.04,0,0.785),(0.84,-0.04,0,0.745),(0.93,-0.34,0,0.515)],F,
        lean=[(0.0,5),(0.07,8),(0.155,38),(0.21,22),(0.27,12),(0.33,30),(0.38,34),(0.47,4),(0.56,12),(0.66,12),(0.79,6),(0.87,30),(0.94,9)],hands=lambda t:_goblet_hands(db),post=lambda st_:place(db,st_['c'],st_['up']),cam=((2.95,Y0-2.05,1.60),(0.0,Y0-0.22,1.02),30))

@ex
def carioca_quick_step():
    # Carioca_Quick_Step: moving to the left; the right foot steps quickly behind, the left steps out, then the right knee is pulled straight up and crosses in front; the chest keeps facing forward
    activate(JA+('gluteus medius',),('gluteus maximus','rectus femoris','vastus','external oblique','internal oblique','gastrocnemius','soleus','long head of biceps femoris')); S=1.04; scr=_track_x(S,gap=0.52,w=1.15); d=0.10
    F={'L':[(0.200,0.315,0.0,0.52+d,0.0,0.05,-14),(0.735,0.850,0.0,S+d,0.0,0.05,-14)],'R':[(0.045,0.185,-0.17,0.26,0.0,0.07,-18,(-0.05,0.0)),(0.340,0.720,0.17,0.80,0.0,0.44,-24,(0.17,-0.03))]}
    return _drill([(0.0,0.0,0.03,0.780),(0.10,0.0,0.15,0.772),(0.20,0.0,0.26,0.772),(0.315,0.0,0.44,0.765),(0.42,0.0,0.57,0.785),(0.55,0.0,0.66,0.800),(0.72,0.0,0.78,0.770),(0.85,0.0,0.96,0.765)],F,BOTH([(0.0,24),(0.19,6),(0.34,10),(0.52,58),(0.72,30)]),[(0.0,8),(0.19,12),(0.35,8),(0.53,2),(0.72,9)],Sx=S,scr=scr,yaw=[(0.0,4),(0.19,-20),(0.32,-4),(0.53,6),(0.72,20),(0.86,8)],elb=76,out=0.62,x_out=0.08,cam=((0.75,Y0-3.60,1.35),(0.0,Y0-0.05,0.94),34))

def _run_legs(YK,ZK,PK,sf,x,pz,bob,ph0,lean,turn=7):
    """running legs from keys of the ball of the foot (y from Y0, height, pitch), both sides half a cycle apart"""
    def go(t):
        c=math.cos(4*math.pi*(t-ph0)); w=math.cos(2*math.pi*(t-0.0)); reset(); move('pelvis',(0,Y0-0.02,TZ+pz+bob*c)); rot('pelvis',R(lean),'X'); rot('pelvis',R(-turn*w),'Z'); rot('spine2',R(turn*w),'Z'); rot('neck',R(-lean*0.8),'X')
        for sgn,s,ph in ((1,'L',0.0),(-1,'R',0.5)):
            u=(t+ph)%1.0; f=_per(PK,u); tw=1.0 if u<sf else max(0.0,1-(u-sf)/0.10); a=-R(f); own=Vector((sgn*0.06,-math.cos(a),-math.sin(a))); _ball_leg(s,sgn,(sgn*x,Y0+_per(YK,u),TZ+BZ0+max(0.0,_per(ZK,u))),f,pole=(0.10,-1,0.25),toe=tuple(own.lerp(Vector((sgn*0.06,-1,0)),tw) if f<0 and tw>0 else own))
        upd(); return w
    return go

@ex
def moving_claw_series():
    # Moving_Claw_Series: a run in which the heel kicks up to the buttock as the hip extends, the thigh comes high in front, the shin reaches out and the foot attacks the ground backwards (the claw); fast arms
    OPT.setdefault('hinge',1); activate(('long head of biceps femoris','short head of biceps femoris','semitendinosus','semimembranosus'),('gluteus maximus','rectus femoris','vastus','gastrocnemius','soleus')); sf=0.30; YF=-0.355; TR=0.52; scr=_track(TR/sf,gap=0.43)
    YK=[(i*0.075,YF+TR*i/4) for i in range(5)]+[(0.40,0.345),(0.50,0.300),(0.60,0.105),(0.70,-0.170),(0.80,-0.440),(0.90,-0.545)]
    ZK=[(0.0,0.0),(0.075,0.0),(0.15,0.0),(0.225,0.0),(0.30,0.008),(0.40,0.270),(0.50,0.505),(0.60,0.500),(0.70,0.385),(0.80,0.330),(0.90,0.170)]
    PK=[(0.0,-3),(0.075,-2),(0.15,-4),(0.225,-24),(0.30,-54),(0.40,-98),(0.50,-122),(0.60,-92),(0.70,-34),(0.80,4),(0.90,8)]; go=_run_legs(YK,ZK,PK,sf,0.075,0.808,0.020,0.41,7)
    def pose(p):
        t=p%1.0; w=go(t)
        for sgn,s,ph in ((1,'L',0.0),(-1,'R',0.5)): c=math.cos(2*math.pi*(t+ph)); a=4-46*c; _swing_arm(s,sgn,a,88+14*(-c),inw=0.02+0.10*max(0.0,-c),out=0.22)
        if OPT.get('gdbg'): print('DR %.3f'%t,[(s,round((PB['foot'+s].head-PB['thigh'+s].head).length,3),'an %.2f'%PB['foot'+s].head.z) for s in 'LR'])
        return dict(t=t)
    return dict(F=0.0,pose=pose,update=lambda st_,p:scr(st_['t']),cam=tuple(OPT.get('mc_cam',((3.05,Y0-1.15,1.25),(0.0,Y0-0.03,0.94),35))))

SKB=mat('skateboot',(0.05,0.055,0.065),0.45); WHL=mat('wheel',(0.80,0.42,0.05),0.4); ASPH=mat('asph',(0.17,0.17,0.175),0.95)
def _skates():
    """inline skates strapped to the feet: built round the resting foot (sole at z=0), then carried by the foot bone; returns set() for every frame"""
    G={}; WR=0.036; ZS=-0.012
    for s in 'LR':
        a=PB['foot'+s].bone.head_local.copy(); b=PB['foot'+s].bone.tail_local.copy(); d=Vector((b.x-a.x,b.y-a.y,0)).normalized(); yaw=math.atan2(d.x,-d.y); e=group('skate'+s); y0,y1=-0.200,0.085
        attach(box('sksole',(0,(y0+y1)/2,ZS),(0.088,y1-y0,0.022),SKB,bev=0.008),e); attach(box('skheel',(0,y1-0.020,0.030),(0.074,0.030,0.090),SKB,bev=0.012),e)
        for sx in (1,-1): attach(box('skfr',(sx*0.017,(y0+y1)/2-0.004,ZS-0.032),(0.004,(y1-y0)*0.92,0.048),STEEL,bev=0.001),e); attach(box('sksd',(sx*0.044,-0.115,0.014),(0.006,0.125,0.040),SKB,bev=0.003),e)
        for i in range(4): y=y1-0.030-i*0.0755; attach(cyl('skw',(-0.0125,y,ZS-0.052),(0.0125,y,ZS-0.052),WR,WHL),e); attach(cyl('ska',(-0.021,y,ZS-0.052),(0.021,y,ZS-0.052),0.008,STEEL),e)
        attach(_ptube('skst',[(-0.047,-0.13,0.018),(-0.040,-0.128,0.050),(0.0,-0.126,0.064),(0.040,-0.128,0.050),(0.047,-0.13,0.018)]),e); attach(_ptube('sksa',[(-0.046,0.045,0.060),(-0.048,-0.005,0.088),(-0.030,-0.045,0.100),(0.0,-0.056,0.103),(0.030,-0.045,0.100),(0.048,-0.005,0.088),(0.046,0.045,0.060)]),e)
        G[s]=(e,Matrix.Translation((a.x+d.x*0.0,a.y,0.0))@Matrix.Rotation(yaw,4,'Z'))
    def put():
        for s,(e,M0) in G.items(): e.matrix_world=tf('foot'+s)@M0
    return put,-(ZS-0.052)+WR
def _ptube(name,P,r=0.0075):
    o=_tube(name,r,RUB); _set_tube(o,[Vector(q) for q in P],rnd=0.02); return o

@ex
def skating():
    # Skating (inline): knees bent, trunk forward; glide on one skate while the other pushes out to the side and slightly back, comes back behind and is set down under the hips
    OPT.setdefault('hinge',1); activate(('rectus femoris','vastus'),('gluteus medius','gluteus maximus','adductor magnus','adductor longus','gastrocnemius','soleus','long head of biceps femoris','semitendinosus')); put,HS=_skates(); S=3.2; scr=_track(S,gap=0.80,w=1.50)
    XK=[(0.0,0.035),(0.12,0.050),(0.26,0.085),(0.38,0.150),(0.48,0.300),(0.57,0.500),(0.64,0.525),(0.74,0.400),(0.85,0.185),(0.94,0.060)]; YK=[(0.0,-0.150),(0.12,-0.125),(0.26,-0.095),(0.38,-0.070),(0.48,-0.010),(0.57,0.100),(0.64,0.215),(0.74,0.330),(0.85,0.240),(0.94,-0.035)]; LK=[(0.0,0.0),(0.12,0.0),(0.26,0.0),(0.38,0.0),(0.48,0.0),(0.57,0.0),(0.64,0.045),(0.74,0.120),(0.85,0.110),(0.94,0.035)]; PK=[(0.0,0),(0.26,0),(0.48,0),(0.57,-3),(0.66,-22),(0.76,-34),(0.88,-14),(0.96,0)]; OK=[(0.0,0.02),(0.26,0.04),(0.42,0.14),(0.57,0.30),(0.70,0.30),(0.85,0.10)]
    def pose(p):
        t=p%1.0; c=math.sin(2*math.pi*(t+0.02)); reset(); bx=0.105*c; move('pelvis',(bx,Y0+0.10,TZ+HS+0.625+0.012*math.cos(4*math.pi*(t-0.05)))); rot('pelvis',R(36),'X'); rot('pelvis',R(4*c),'Y'); rot('chest',R(4),'X'); rot('neck',R(-20),'X'); rot('head',R(-10),'X')
        for sgn,s,ph in ((1,'L',0.0),(-1,'R',0.5)):
            u=(t+ph)%1.0; f=_per(PK,u); o=_per(OK,u); fv=Vector(_foot_vec(sgn,f,o)); ball=Vector((sgn*_per(XK,u),Y0-0.02+_per(YK,u)-0.03,TZ+HS+BZ0+max(0.0,_per(LK,u)))); _ball_leg(s,sgn,tuple(ball),f,x_out=o,pole=(0.30,-1,0.25)); aim('toe'+s,(PB['foot'+s].tail-PB['foot'+s].head).normalized().lerp(Vector((sgn*o,-1,0)),0.7))
        upd()
        for sgn,s,ph in ((1,'L',0.0),(-1,'R',0.5)): c2=math.cos(2*math.pi*(t+ph-0.27)); a=6-54*c2; _swing_arm(s,sgn,a,50+18*max(0.0,-c2),inw=0.18*max(0.0,-c2)-0.10*max(0.0,c2),out=0.30)
        if OPT.get('gdbg'): print('DR %.3f'%t,[(s,round((PB['foot'+s].head-PB['thigh'+s].head).length,3)) for s in 'LR'])
        return dict(t=t)
    def update(st_,p): scr(st_['t']); put()
    return dict(F=0.0,pose=pose,update=update,cam=tuple(OPT.get('sk_cam',((2.10,Y0-2.75,1.35),(0.0,Y0+0.06,0.82),36))))

@ex
def wall_acceleration_drill():
    # Linear_Acceleration_Wall_Drill: hands on a wall, the body one straight line leaning in; lift a knee, pause, drive the foot straight down behind while the other knee comes up; then fast alternations
    OPT.setdefault('hinge',1); OPT.setdefault('pronfix',1); activate(('long head of biceps femoris','semitendinosus','semimembranosus'),('gluteus maximus','rectus femoris','vastus','iliopsoas','gastrocnemius','soleus')); A=R(OPT.get('wd_a',37)); YB=Y0+0.36; C_={}
    SW=[(0.0,1.0),(0.13,1.0),(0.21,0.0),(0.36,0.0),(0.44,1.0),(0.505,1.0),(0.57,0.0),(0.615,0.0),(0.68,1.0),(0.725,1.0),(0.79,0.0),(0.85,0.0),(0.93,1.0),(1.0,1.0)]
    def pose(p):
        t=p%1.0; eR=_keys(SW,t); eL=1-eR; reset(); rot('pelvis',A,'X'); bt=0.010*(1-abs(2*eR-1)); hp=Vector((0,YB+0.01-0.800*math.sin(A),0.115+0.800*math.cos(A))); move('pelvis',(0,Y0,0.8)); upd(); h0=(PB['thighL'].head+PB['thighR'].head)/2; move('pelvis',PB['pelvis'].head+hp+Vector((0,0,-bt))-h0+Vector((-PB['pelvis'].head.x,0,0))); rot('neck',R(-10),'X'); upd(); Rb=Matrix.Rotation(A,3,'X')
        for sgn,s,e in ((1,'L',eL),(-1,'R',eR)):
            g=Vector((sgn*0.085,YB-0.125,BZ0+0.0105)); h=PB['thigh'+s].head.copy(); up=h+Rb@Vector((-sgn*0.005,-0.395,-0.390)); k=e**2.2; q=-32*(1-k)+(-6)*k-16*math.sin(math.pi*k); q_=q-math.degrees(A)*0.0; b=g.lerp(up,k)+Vector((0,-0.02,0.015))*math.sin(math.pi*k); an=-R(q_); own=Vector((sgn*0.05,-math.cos(an),-math.sin(an))); _ball_leg(s,sgn,tuple(b),q_,x_out=0.05,pole=(0.06,-1,0.45),toe=tuple(own.lerp(Vector((sgn*0.05,-1,0)),1-min(1.0,k*5))))
        upd(); sm=_shmid()
        if 'YW' not in C_: C_['YW']=sm.y-OPT.get('wd_w',0.515); C_['Z']=sm.z-0.02; box('wall',(0,C_['YW']-0.05,1.05),(1.5,0.10,2.10),mat('wallm',(0.62,0.62,0.60),0.8))
        for sgn,s in ((1,'L'),(-1,'R')): _flat_palm(s,sgn,Vector((sgn*0.20,C_['YW']+0.05,C_['Z']-0.05)),Vector((sgn*0.08,0,1)).normalized(),Vector((0,-1,0)),lambda q:q.y-C_['YW']-0.022,(sgn*0.6,0.2,-1.0),(0,-1,-0.6),bar=(1,0,0))
        if OPT.get('gdbg'): print('DR %.3f'%t,[(s,round((PB['foot'+s].head-PB['thigh'+s].head).length,3)) for s in 'LR'],'arm %.3f'%(PB['handL'].head-PB['upperL'].head).length)
        return {}
    return dict(F=0.0,pose=pose,update=lambda st_,p:None,cam=tuple(OPT.get('wd_cam',((3.05,Y0+0.55,1.20),(0.0,Y0-0.22,0.88),34))))

@ex
def balance_board():
    # Balance_Board: standing on a board on a roller, feet wide, knees soft; keep it level with small corrections of the ankles and hips, arms out to the sides
    OPT.setdefault('hinge',1); activate(('gastrocnemius','soleus','peroneus','fibularis','tibialis anterior','tibialis posterior'),('rectus femoris','vastus','long head of biceps femoris','semitendinosus','gluteus medius')); RR=0.058; floor_mat(Y0-0.05,1.5) if False else None
    rl=cyl('roller',(0,Y0-0.30,RR),(0,Y0+0.12,RR),RR,GRAPH); st1=[cyl('rst%d'%i,(0,Y0-0.301,RR),(0,Y0+0.121,RR),0.010,ACC) for i in range(2)]; bd=group('bboard'); attach(box('bbd',(0,0,0.010),(0.86,0.30,0.020),BOXM,bev=0.006),bd); attach(box('bbg',(0,0,0.0215),(0.80,0.26,0.004),RUB),bd)
    for sx in (1,-1): attach(box('bbs',(sx*0.40,0,-0.010),(0.03,0.28,0.022),GRAPH),bd)
    TK=[(0.0,0),(0.12,6.5),(0.27,-3),(0.40,2.5),(0.54,-7),(0.68,1.5),(0.80,-2.5),(0.91,3)]; RK=[(0.0,0.0),(0.12,0.030),(0.27,-0.012),(0.40,0.010),(0.54,-0.034),(0.68,0.004),(0.80,-0.010),(0.91,0.014)]
    def pose(p):
        t=p%1.0; th=R(_per(TK,t)); xr=_per(RK,t); xb=2*xr; Rm=Matrix.Rotation(th,3,'Y'); C=Vector((xb,Y0-0.09,2*RR-(xb-xr)*math.tan(th)*1.0)); reset(); lag=R(_per(TK,t-0.035)); bx=0.55*xr-0.10*lag*0.4; move('pelvis',(bx,Y0+0.035,C.z+0.024+0.735-0.03*abs(lag)/R(7))); rot('pelvis',R(9),'X'); rot('pelvis',th*0.35,'Y'); rot('spine2',-lag*0.55,'Y'); rot('chest',-lag*0.45,'Y'); rot('chest',R(-3),'X'); rot('neck',R(4),'X'); rot('neck',lag*0.35,'Y')
        for sgn,s in ((1,'L'),(-1,'R')):
            fv=Vector((sgn*0.20,-0.92,-0.36)).normalized(); lf=PB['foot'+s].bone.length; b=C+Rm@Vector((sgn*0.255,-0.055,0.0235+BZ0)); leg(s,sgn,b-(Rm@fv)*lf,(sgn*0.45,-1,0.2),tuple(Rm@fv)); upd()
            fd=(PB['foot'+s].tail-PB['foot'+s].head).normalized(); rot('foot'+s,_foot_roll(s,Rm@Vector((0,0,1)),fd),fd); aim('toe'+s,tuple(Rm@Vector((sgn*0.20,-1,0))))
        upd()
        for sgn,s in ((1,'L'),(-1,'R')): k=sgn*_per(TK,t-0.05)/7.0; ab=R(62+20*k); sh=PB['upper'+s].head.copy(); lu=PB['upper'+s].bone.length; u=Vector((sgn*math.sin(ab),-0.22,-math.cos(ab))).normalized(); fo=Vector((sgn*math.sin(ab+R(12)),-0.52,-math.cos(ab+R(16)))).normalized(); e=sh+u*lu; w=e+fo*0.255; arm(s,sgn,w,tuple(e-(sh+w)/2+Vector((0,0.03,-0.02))),(0,-0.25,-1),curl=FLAT,grab=False); flat_hand(s,tuple(fo))
        if OPT.get('gdbg'): print('DR %.3f'%t,[(s,round((PB['foot'+s].head-PB['thigh'+s].head).length,3)) for s in 'LR'])
        return dict(C=C,th=th,xr=xr)
    def update(st_,p):
        bd.location=st_['C']; bd.rotation_euler=(0,st_['th'],0); rl.location.x=st_['xr']; a=st_['xr']/RR
        for i,o in enumerate(st1): o.location.x=st_['xr']+0.034*math.sin(a+i*math.pi); o.location.z=RR+0.034*math.cos(a+i*math.pi)
    return dict(F=0.0,pose=pose,update=update,cam=tuple(OPT.get('bb_cam',((0.95,Y0-3.45,1.35),(0.0,Y0-0.02,0.98),33))))
def _foot_roll(s,n,fd):
    """angle about the foot's own axis that turns the sole flat onto a plane with normal n"""
    z=(tf('foot'+s).to_3x3()@Vector((0,0,1))); z=(z-z.dot(fd)*fd).normalized(); w=(n-n.dot(fd)*fd).normalized(); return math.atan2(fd.dot(z.cross(w)),z.dot(w))

@ex
def conans_wheel():
    # Conans_Wheel: the end of a loaded beam lies in the crooks of the elbows, hands clasped; upright, short fast steps in a circle round the pivot
    OPT.setdefault('hinge',1); OPT.setdefault('devmax',50); activate(('rectus femoris','vastus'),('gluteus maximus','biceps brachii','brachialis','brachioradialis','rectus abdominis','gastrocnemius','soleus','deltoid','descending part of&trapezius'),through=ERECT); go,SP=_walk(-0.300,0.284,0.62,0.115,0.785,0.007,3,lift=0.8,heel=7,push=32,turn=3); RP=1.75; YC=Y0-0.05; N=24
    disc=cyl('cwd',(-RP,YC,0.0),(-RP,YC,TZ),RP+0.62,TRACK); hub=group('cwhub'); hub.location=(-RP,YC,0)
    for i in range(N): a=2*math.pi*i/N; r0=RP-0.55; r1=RP+0.58; attach(box('cwl%d'%i,((r0+r1)/2*math.cos(a),(r0+r1)/2*math.sin(a),TZ+0.0006),(r1-r0,0.022,0.002),TLINE,rot_=(0,0,a),bev=0.0005),hub)
    cyl('cwb',(-RP,YC,TZ),(-RP,YC,0.10),0.24,GRAPH); cyl('cwp',(-RP,YC,0.05),(-RP,YC,1.02),0.045,STEEL); head=cyl('cwh',(-RP,YC,0.98),(-RP,YC,1.24),0.065,GRAPH); bm=cyl('cwbeam',(0,0,0),(1,0,0),0.030,STEEL); lg=group('cwload')
    for j in range(4): attach(cyl('cwpl',(-0.12+j*0.062,0,0),(-0.065+j*0.062,0,0),0.215,IRON),lg)
    attach(cyl('cwcol',(-0.155,0,0),(-0.125,0,0),0.05,STEEL),lg); attach(cyl('cwcol',(0.130,0,0),(0.160,0,0),0.05,STEEL),lg)
    def pose(p):
        t=p%1.0; go(t); rot('spine3',R(-5),'X'); upd(); Tc=tf('chest'); T3=Tc.to_3x3(); g={}
        for sgn,s in ((1,'L'),(-1,'R')): E=Tc@Vector((sgn*0.15,-0.24,1.15)); W=Tc@Vector((sgn*0.035,-0.31,1.39)); g[s]=arm(s,sgn,W,E-(PB['upper'+s].head+W)/2,T3@Vector((-sgn,0,0)),grab=False)
        cr=[PB['fore1'+s].head.lerp(PB['hand'+s].head,0.16) for s in 'LR']; up=(T3@Vector((0,0.35,1))).normalized(); return dict(t=t,c=(cr[0]+cr[1])/2+up*0.127)
    def update(st_,p): hub.rotation_euler=(0,0,st_['t']*2*math.pi/N); c=st_['c']; a=Vector((-RP,YC,1.12)); d=(c-a).normalized(); setcyl(bm,a,c+d*0.30); place(lg,a.lerp(c,0.44),d)
    return dict(F=0.0,pose=pose,update=update,cam=tuple(OPT.get('cn_cam',((1.75,Y0-3.35,1.75),(-0.42,Y0-0.02,0.86),31))))

@ex
def kneeling_jump_squat():
    # Kneeling_Jump_Squat: barbell across the back of the shoulders; from kneeling sit back onto the heels, explode with the hips and land with both feet flat in a squat, stand up; step back down to the knees one leg at a time
    OPT.setdefault('devmax',50); OPT.setdefault('hinge',1); activate(('gluteus maximus',),('rectus femoris','vastus','long head of biceps femoris','semitendinosus','semimembranosus','gastrocnemius','soleus'),through=ERECT); floor_mat(Y0+0.16); bb=barbell(0.20,1.05,1); KY=Y0+0.04; PL=-0.13; KZ=0.085
    pl=(PL,0.068,21,0); kn=(0.360,KZ+0.004,165,180); tp=(0.350,0.192,98,4)      # ankle back from the knee line, ankle height, foot angle below the forward horizontal, toe angle
    LG={'R':[(0.0,)+pl,(0.02,)+pl,(0.085,0.12,0.190,62,20),(0.145,)+tp,(0.185,)+tp,(0.225,0.360,0.170,132,85),(0.262,)+kn,(0.480,)+kn,(0.518,0.300,0.165,132,112),(0.546,0.06,0.185,62,40),(0.575,)+pl,(0.95,)+pl],
        'L':[(0.0,)+pl,(0.19,)+pl,(0.245,0.12,0.185,66,20),(0.295,)+tp,(0.320,)+tp,(0.352,0.360,0.170,132,85),(0.385,)+kn,(0.480,)+kn,(0.518,0.300,0.165,132,112),(0.546,0.06,0.185,62,40),(0.575,)+pl,(0.95,)+pl]}
    HB=[(0.0,PL+0.035,0.795,3),(0.03,PL+0.035,0.790,4),(0.10,-0.06,0.665,10),(0.175,0.015,0.478,8),(0.24,0.015,0.476,6),(0.31,0.015,0.474,6),(0.375,0.015,0.470,6),(0.408,0.13,0.448,16),(0.437,0.28,0.350,27),(0.462,0.335,0.300,31),(0.480,0.24,0.365,27),(0.500,0.10,0.480,17),(0.522,0.02,0.580,12),(0.543,-0.02,0.618,13),(0.575,-0.045,0.560,22),(0.615,0.015,0.470,33),(0.655,0.01,0.480,32),(0.74,-0.06,0.655,17),(0.82,PL+0.035,0.785,5),(0.90,PL+0.035,0.797,3)]
    def kv(K,t,i): return _wrapk([(k[0],k[i]) for k in K],t)
    def pose(p):
        t=p%1.0; hy,hz,ln=(kv(HB,t,i) for i in (1,2,3)); reset(); rot('pelvis',R(ln),'X'); move('pelvis',(0,KY+hy,hz)); rot('neck',R(-0.6*ln),'X')
        for sgn,s in ((1,'L'),(-1,'R')):
            ay,az,fa,ta=(kv(LG[s],t,i) for i in (1,2,3,4)); k=min(1.0,max(0.0,(fa-21)/144)); x=sgn*(0.17*(1-k)+0.12*k); ox=0.24*(1-k); f=Vector((sgn*ox,-math.cos(R(fa)),-math.sin(R(fa)))); leg(s,sgn,(x,KY+ay,az),(sgn*(0.35*(1-k)+0.05*k),-1,0.1-1.3*k),tuple(f)); aim('toe'+s,(sgn*ox,-math.cos(R(ta)),-math.sin(R(ta))))
        upd(); Tc=tf('chest'); c=Tc@Vector((0,0.045,1.395)); ax=(Tc.to_3x3()@Vector((1,0,0))).normalized()
        if OPT.get('gdbg'): print('DR %.3f'%t,'pelvis',round(hy,2),round(hz,2),[(s,round((PB['foot'+s].head-PB['thigh'+s].head).length,3),'kn y %.2f z %.2f'%(PB['shin'+s].head.y-KY,PB['shin'+s].head.z),'toe z %.3f'%PB['toe'+s].tail.z) for s in 'LR'])
        return dict(g=_bar_back_arms(Tc,c,ax),c=c,ax=ax)
    def update(st_,p): place(bb,st_['c'],st_['ax'])
    return dict(F=0.0,pose=pose,update=update,cam=tuple(OPT.get('kj_cam',((2.85,Y0-1.85,1.35),(0.0,Y0+0.08,0.80),36))))
