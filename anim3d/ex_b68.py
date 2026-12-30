# batch 69: box and cone drills driven by one event engine — quick leap, bench sprint, single-leg push-off, single-leg stride jump, stride jump crossover, side-to-side box shuffle, box jump (multiple response),
# linear depth jump, box skip, single-leg hop progression.  Cyclic
BOXM=mat('plybox',(0.42,0.27,0.15),0.6)

def _pbox(h,w=0.60,d=0.52):
    e=group('pbox'); attach(box('pbx',(0,0,h/2),(w,d,h),BOXM,bev=0.012),e); return e

def _wrapk(K,t,S=0.0):
    """smooth keys over one cycle that continue into the next one (value + S per cycle): cubic Hermite through (t, v)"""
    n=len(K); g=lambda j:(K[j%n][0]+(j//n),K[j%n][1]+S*(j//n)); i=max([j for j in range(-1,n) if g(j)[0]<=t+1e-9]); (t0,v0),(t1,v1),(t2,v2),(t3,v3)=g(i-1),g(i),g(i+1),g(i+2); h=t2-t1; u=(t-t1)/h; s=(v2-v1)/h
    def lim(a,b,ta,tb): return 0.0 if a*b<=0 else 2*a*b/(a+b)      # monotone tangents: no overshoot, so the feet never dive under the floor
    m1=lim((v1-v0)/(t1-t0),s,0,0)*h; m2=lim(s,(v3-v2)/(t3-t2),0,0)*h; return (2*u**3-3*u*u+1)*v1+(u**3-2*u*u+u)*m1+(-2*u**3+3*u*u)*v2+(u**3-u*u)*m2

def _plyo(body,feet,arms,lean,S=0.0,props=(),scr=None,carry=None,elb=46,tilt=None,out=0.40,cam=None,x_out=0.10,wk=None,hands=None,extra=None):
    """event engine. body = keys (t, forward, side, height of the hips above the ground); feet[s] = [(t0, t1, forward, side, height, arc, pitch in the air)] steps in the order of time, positions of the balls of the feet when the
    hips are above them; arms = {s: keys of the swing angle}; S = distance per cycle (everything scrolls back); carry[s] = ankle offset from the hip for a leg that never lands;
    wk = keys of the distance covered by the camera (default: constant speed); hands(t, W) poses the arms instead of the swing; extra(t, W) is called last in update"""
    OPT.setdefault('hinge',1); KW=[(a,b) for a,b,c,d in body]; KX=[(a,c) for a,b,c,d in body]; KZ=[(a,d) for a,b,c,d in body]
    def foot(s,t):
        E=feet[s]; X=[(a+k,b+k,w+S*k,x,z,arc,pp) for k in (-2,-1,0,1) for a,b,w,x,z,arc,pp in E]; i=max(j for j in range(len(X)) if X[j][0]<=t); a,b,w,x,z,arc,pp=X[i]; _,_,w0,x0,z0,_,_=X[i-1]
        nx=X[i+1][0] if i+1<len(X) else 9
        if t>=b:      # on the ground: heel comes up before the next take-off
            r=smooth(max(0.0,min(1.0,(t-(nx-0.085))/0.085))); l=1-smooth(min(1.0,(t-b)/0.045)); return w,x,z,-46*r-13*l,True
        v=(t-a)/(b-a); f=smooth(v)*0.5+v*0.5; up=smooth(min(1.0,v*1.7)) if z>z0 else smooth(max(0.0,(v-0.40)/0.60)); q=(-46*(1-smooth(min(1.0,v/0.35)))+pp*math.sin(math.pi*v)**0.7-13*smooth(max(0.0,(v-0.6)/0.4))); return w0+(w-w0)*f,x0+(x-x0)*f,z0+(z-z0)*up+arc*4*v*(1-v),q,False
    def pose(p):
        t=p%1.0; W=_wrapk(wk,t,S) if wk else S*t; w=_wrapk(KW,t,S)-W; x=_wrapk(KX,t); z=_wrapk(KZ,t); ln=_wrapk(lean,t); reset(); move('pelvis',(x,Y0-w,TZ+z)); rot('pelvis',R(ln),'X')
        if tilt: rot('pelvis',R(_wrapk(tilt,t)),'Y')
        rot('chest',R(-0.16*ln),'X'); rot('neck',R(-0.55*ln),'X')
        for sgn,s in ((1,'L'),(-1,'R')):
            if carry and s in carry: continue
            fw,fx,fz,q,gr=foot(s,t); an=-R(q); own=Vector((sgn*0.08,-math.cos(an),-math.sin(an))); _ball_leg(s,sgn,(fx,Y0-0.145-(fw-W),TZ+BZ0+0.003+fz),q,x_out=x_out,pole=(0.16,-1,0.22),toe=tuple(own.lerp(Vector((sgn*0.08,-1,0)),1.0 if gr and q<=0 else 0.3)))
        upd()
        for s in (carry or {}): sgn=1 if s=='L' else -1; o=carry[s]; hp=PB['thigh'+s].head.copy(); leg(s,sgn,hp+Vector((sgn*o[0],o[1],o[2])),(sgn*0.06,-1,0.4),(0.0,-0.75,-0.66))
        upd()
        if hands: hands(t,W)
        for sgn,s in (() if hands else ((1,'L'),(-1,'R'))): a=_wrapk(arms[s],t); _swing_arm(s,sgn,a,elb,inw=-0.14+0.16*max(0.0,min(1.0,a/60)),out=out-0.16*max(0.0,min(1.0,a/90)))
        if OPT.get('gdbg'): print('PL %.3f'%t,'hip z %.2f w %.2f x %.2f'%(z,w,x),[(s,round((PB['foot'+s].head-PB['thigh'+s].head).length,3)) for s in 'LR'])
        return dict(W=W,t=t)
    def update(st_,p):
        if scr: scr(st_['W']/S)
        for o,w,x in props: d=w-st_['W']; _pput(o,d,x,Y0-0.145)
        if extra: extra(st_['t'],st_['W'])
    return dict(F=0.0,pose=pose,update=update,cam=tuple(OPT.get('pl_cam',cam or ((2.95,Y0-1.95,1.45),(0.0,Y0-0.10,0.98),32))))
SIDE=((0.95,Y0-3.75,1.45),(0.0,Y0-0.05,0.98),33); BOTH=lambda K:{'L':K,'R':K}
def _same(E,x=0.13): return {'L':[(a,b,w,x,z,c,q) for a,b,w,z,c,q in E],'R':[(a,b,w,-x,z,c,q) for a,b,w,z,c,q in E]}

@ex
def quick_leap():
    # Quick_Leap: hop onto the box, extend at once and leap off it with the arms overhead, absorb the landing
    activate(JP,('gastrocnemius','soleus','gluteus maximus','long head of biceps femoris','semitendinosus')); S=2.15; H=0.36; scr=_track(S,gap=0.43,w=1.15); bx=[(_pbox(H),0.90+S*k,0.0) for k in (-1,0,1)]
    return _plyo([(0.0,0.0,0,0.800),(0.09,-0.03,0,0.640),(0.19,0.14,0,0.850),(0.28,0.52,0,1.13),(0.38,0.84,0,1.08),(0.44,0.89,0,0.99),(0.53,1.04,0,1.21),(0.64,1.55,0,1.50),(0.76,2.05,0,0.80),(0.83,2.12,0,0.590),(0.94,2.15,0,0.795)],_same([(0.19,0.38,0.88,H,0.17,-12),(0.53,0.76,S,0.0,0.34,-26)]),BOTH([(0.0,2),(0.10,-42),(0.22,58),(0.36,34),(0.44,-14),(0.55,95),(0.64,142),(0.76,52),(0.86,26)]),[(0.0,8),(0.10,30),(0.20,10),(0.38,24),(0.46,26),(0.55,6),(0.66,4),(0.78,18),(0.84,34)],S=S,scr=scr,props=bx,cam=((3.10,Y0-2.00,1.60),(0.0,Y0-0.10,1.16),26))

def _bench_step(same):
    """one foot on the edge of a box; push up off it, swap (bench sprint) or land with the same foot (push-off)"""
    H=0.36; b=_pbox(H,0.62,0.56); b.location=(0,Y0-0.145-0.40,0); f0=-0.10; f1=0.30; X=0.105
    if not same:
        ev=lambda up,a:[(a+0.115,a+0.375,f1 if up else f0,X,H if up else 0.0,0.17 if up else 0.13,-22)]; L=[(0.115,0.385,f0,X,0.0,0.13,-20),(0.605,0.865,f1,X,H,0.19,-22)]; Rr=[(0.105,0.365,f1,-X,H,0.19,-22),(0.615,0.885,f0,-X,0.0,0.13,-20)]
        Z=[(0.0,0.05,0,0.755),(0.05,0.07,0,0.745),(0.125,0.14,0,0.955),(0.24,0.15,0,1.19),(0.37,0.09,0,0.880)]; body=[(a+k,b_,c,d) for k in (0,0.5) for a,b_,c,d in Z]; arms={'L':[(0.0,-34),(0.12,-6),(0.25,48),(0.40,40),(0.50,36),(0.62,8),(0.75,-30),(0.90,-38)],'R':[(0.0,36),(0.12,8),(0.25,-30),(0.40,-38),(0.50,-34),(0.62,-6),(0.75,48),(0.90,40)]}
        return _plyo(body,{'L':L,'R':Rr},arms,[(0.0,17),(0.125,9),(0.25,5),(0.38,13),(0.5,17),(0.625,9),(0.75,5),(0.88,13)],elb=72,cam=((2.95,Y0-1.75,1.45),(0.0,Y0-0.12,1.00),33))
    return _plyo([(0.0,0.04,0,0.750),(0.10,0.06,0,0.735),(0.25,0.17,0,1.010),(0.31,0.19,0,1.130),(0.43,0.18,0,1.300),(0.56,0.13,0,1.080),(0.68,0.06,0,0.800),(0.80,0.04,0,0.742)],{'L':[(0.30,0.56,f1,X,H,0.20,-24)],'R':[(0.22,0.64,f0,-X,0.0,0.52,-34)]},{'L':[(0.0,-14),(0.11,-40),(0.27,62),(0.43,118),(0.58,42),(0.74,0)],'R':[(0.0,-14),(0.11,-40),(0.27,62),(0.43,118),(0.58,42),(0.74,0)]},[(0.0,16),(0.11,24),(0.29,8),(0.44,2),(0.60,12),(0.75,19)],cam=((2.95,Y0-1.75,1.55),(0.0,Y0-0.16,1.04),29))
@ex
def bench_sprint():
    # Bench_Sprint: push off the foot on the bench, change feet in the air
    activate(JP,JS); return _bench_step(False)
@ex
def single_leg_push_off():
    # Single_Leg_Push-off: push off the foot on the box as high as possible, land with the same foot on it
    activate(JP,('gastrocnemius','soleus','long head of biceps femoris','semitendinosus','semimembranosus')); return _bench_step(True)

@ex
def single_leg_stride_jump():
    # Single-Leg_Stride_Jump: beside a box, the inside foot on it; push up through that leg, drive the other knee up, land in the same position
    activate(JP,('gluteus medius','adductor magnus','adductor longus','gastrocnemius','soleus','long head of biceps femoris','semitendinosus')); H=0.36; b=_pbox(H,0.56,0.62); b.location=(0.40,Y0-0.10,0)
    return _plyo([(0.0,0.0,0.03,0.755),(0.10,-0.02,0.04,0.720),(0.25,0.0,0.12,1.020),(0.31,0.0,0.14,1.130),(0.43,0.0,0.14,1.320),(0.56,0.0,0.12,1.080),(0.68,0.0,0.06,0.800),(0.80,0.0,0.03,0.745)],{'L':[(0.30,0.56,0.0,0.235,H,0.21,-24)],'R':[(0.21,0.65,0.0,-0.10,0.0,0.56,-30)]},BOTH([(0.0,-6),(0.11,-38),(0.27,70),(0.43,140),(0.58,48),(0.74,4)]),[(0.0,14),(0.11,24),(0.29,7),(0.44,2),(0.60,11),(0.75,17)],cam=((1.35,Y0-3.55,1.55),(0.08,Y0-0.05,1.10),31))

def _cross(shuffle):
    """from one side of a box to the other, the feet change places on top of it"""
    H=0.36 if not shuffle else 0.28; b=_pbox(H,0.50,0.62); b.location=(0,Y0-0.10,0); a1,a2=(0.10,0.375) if not shuffle else (0.11,0.40); pk=1.27 if not shuffle else 0.99; ar=0.24 if not shuffle else 0.13; tk=0.42 if not shuffle else 0.16; xf=0.42; xb=0.055; bz=0.755 if not shuffle else 0.725
    Z=[(0.0,-0.27,bz),(0.05,-0.285,bz-0.035),(0.13,-0.18,bz+0.20),(0.245,0.0,pk),(0.375,0.20,bz+0.13),(0.44,0.265,bz-0.01)]; body=[(a,0.0,x,z) for a,x,z in Z]+[(a+0.5,0.0,-x,z) for a,x,z in Z]
    F={'L':[(a1+0.02,a2+0.02,0.0,xf,0.0,ar,-24),(a1+0.49,a2+0.49,0.0,-xb,H,tk,-24)],'R':[(a1-0.01,a2-0.01,0.0,xb,H,tk,-24),(a1+0.52,a2+0.52,0.0,-xf,0.0,ar,-24)]}
    A=[(0.0,2),(0.06,-34),(0.16,54),(0.25,122 if not shuffle else 62),(0.38,44),(0.46,10)] if not shuffle else [(0.0,8),(0.07,-22),(0.17,34),(0.25,56),(0.38,28),(0.46,10)]
    if shuffle:      # reference photos: low step, the trunk stays low; the floor foot leaves first, the foot on the step pushes the body across and is replaced by it on the way
        H=0.20; b.scale=(1,1,H/0.28); Z=[(0.0,-0.225,0.755),(0.055,-0.235,0.715),(0.12,-0.15,0.860),(0.185,-0.02,0.985),(0.235,0.075,1.005),(0.30,0.165,0.945),(0.385,0.225,0.775),(0.43,0.235,0.735)]; body=[(a,0.0,x,z) for a,x,z in Z]+[(a+0.5,0.0,-x,z) for a,x,z in Z]
        F={'L':[(0.185,0.385,0.0,0.40,0.0,0.07,-20),(0.575,0.840,0.0,-0.045,H,0.13,-22)],'R':[(0.075,0.340,0.0,0.045,H,0.13,-22),(0.685,0.885,0.0,-0.40,0.0,0.07,-20)]}
        AL=[(0.0,30),(0.10,6),(0.24,-26),(0.38,-20),(0.5,-24),(0.60,2),(0.74,42),(0.88,38)]; return _plyo(body,F,{'L':AL,'R':[((a+0.5)%1.0,v) for a,v in AL[4:]+AL[:4]]},[(0.0,16),(0.06,20),(0.20,9),(0.30,9),(0.40,17),(0.5,16),(0.56,20),(0.70,9),(0.80,9),(0.90,17)],tilt=[(0.0,3),(0.12,7),(0.25,3),(0.38,-5),(0.5,-3),(0.62,-7),(0.75,-3),(0.88,5)],elb=66,out=0.46,cam=SIDE)
    return _plyo(body,F,BOTH(A+[(a+0.5,v) for a,v in A]),[(0.0,17),(0.06,24),(0.15,9),(0.25,4),(0.40,16),(0.5,17),(0.56,24),(0.65,9),(0.75,4),(0.90,16)],tilt=[(0.0,4),(0.12,-5),(0.25,0),(0.40,4),(0.5,-4),(0.62,5),(0.75,0),(0.90,-4)],cam=((0.95,Y0-3.75,1.55),(0.0,Y0-0.05,1.06),31) if not shuffle else SIDE)
@ex
def stride_jump_crossover():
    # Stride_Jump_Crossover: high jump off the inside leg, land on the other side of the box with the feet changed
    activate(JP,('gluteus medius','adductor magnus','adductor longus','gastrocnemius','soleus','long head of biceps femoris','semitendinosus')); return _cross(False)
@ex
def side_to_side_box_shuffle():
    # Side_to_Side_Box_Shuffle: quick low hops from side to side over the box, one foot always lands on top
    activate(JP,('gluteus medius','adductor magnus','adductor longus','gastrocnemius','soleus','long head of biceps femoris','semitendinosus')); return _cross(True)

@ex
def box_jump_multiple_response():
    # Box_Jump_(Multiple_Response): jump onto the box with both feet, drop straight back down and repeat without a pause
    activate(('long head of biceps femoris','semitendinosus','semimembranosus'),JP+('gluteus maximus','gluteus medius','adductor magnus','gastrocnemius','soleus')); H=0.42; b=_pbox(H,0.66,0.56); b.location=(0,Y0-0.145-0.70,0)
    return _plyo([(0.0,0.0,0,0.690),(0.07,-0.03,0,0.600),(0.18,0.12,0,0.850),(0.29,0.46,0,1.22),(0.40,0.66,0,1.10),(0.46,0.69,0,1.03),(0.55,0.66,0,1.16),(0.62,0.52,0,1.22),(0.74,0.24,0,1.02),(0.87,0.03,0,0.80)],_same([(0.18,0.40,0.68,H,0.19,-14),(0.60,0.89,0.0,0.0,0.05,-22)]),BOTH([(0.0,-16),(0.08,-46),(0.20,56),(0.30,92),(0.42,40),(0.56,14),(0.72,34),(0.90,10)]),[(0.0,24),(0.08,34),(0.20,10),(0.32,14),(0.42,26),(0.48,28),(0.60,12),(0.75,9),(0.90,16)],cam=((3.05,Y0-1.75,1.55),(0.0,Y0-0.28,1.04),31))

@ex
def linear_depth_jump():
    # Linear_Depth_Jump: step off one box, land with soft knees and rebound at once onto the next one
    activate(JP,JS); S=1.60; H=0.36; scr=_track(S,gap=0.40,w=1.15); bx=[(_pbox(H,0.64,0.50),S*k-0.02,0.0) for k in (-1,0,1,2)]
    return _plyo([(0.0,0.0,0,H+0.800),(0.05,0.01,-0.03,H+0.798),(0.13,0.12,-0.045,H+0.775),(0.205,0.29,-0.02,H+0.735),(0.255,0.47,0,H+0.655),(0.305,0.66,0,0.800),(0.365,0.745,0,0.610),(0.415,0.79,0,0.690),(0.460,0.88,0,0.890),(0.510,1.07,0,1.155),(0.560,1.25,0,1.245),(0.598,1.39,0,1.205),(0.640,1.52,0,1.080),(0.705,1.57,0,H+0.61),(0.83,1.60,0,H+0.780),(0.92,1.60,0,H+0.800)],{'L':[(0.045,0.303,0.78,0.13,0.0,0.05,4),(0.455,0.640,S,0.13,H,0.18,-14)],'R':[(0.195,0.312,0.78,-0.13,0.0,0.03,-10),(0.455,0.640,S,-0.13,H,0.18,-14)]},BOTH([(0.0,4),(0.13,8),(0.23,22),(0.31,-10),(0.375,-46),(0.470,58),(0.56,100),(0.65,46),(0.76,18),(0.90,5)]),[(0.0,4),(0.13,3),(0.24,8),(0.31,18),(0.37,33),(0.46,12),(0.56,9),(0.65,24),(0.71,31),(0.85,8)],S=S,scr=scr,props=bx,cam=((3.10,Y0-2.05,1.60),(0.0,Y0-0.10,1.08),29))

@ex
def box_skip():
    # Box_Skip: a row of boxes; bound onto a box, drive the other knee up and leap off it, land between the boxes on the same leg, step and bound onto the next box
    activate(('long head of biceps femoris','semitendinosus','semimembranosus'),JP+('gluteus maximus','gluteus medius','adductor magnus','gastrocnemius','soleus')); S=2.50; H=0.30; scr=_track(S,gap=0.50,w=1.15); bx=[(_pbox(H,0.62,0.50),1.02+S*k,0.0) for k in (-2,-1,0,1,2)]; X=0.085
    return _plyo([(0.0,0.0,0,0.800),(0.08,0.24,0,0.855),(0.19,0.56,0,1.09),(0.31,0.90,0,1.045),(0.36,1.04,0,1.040),(0.43,1.20,0,1.150),(0.545,1.52,0,1.20),(0.67,1.84,0,0.790),(0.73,1.98,0,0.750),(0.84,2.18,0,0.790)],{'L':[(-0.15,0.31,1.00,X,H,0.10,-34),(0.43,0.67,1.92,X,0.0,0.20,-26)],'R':[(0.08,0.80,2.42,-X,0.0,0.52,-34)]},{'L':[(0.0,30),(0.10,-20),(0.30,-34),(0.45,42),(0.56,64),(0.70,20),(0.86,-14)],'R':[(0.0,-24),(0.10,38),(0.30,40),(0.45,-26),(0.56,-38),(0.70,-4),(0.86,18)]},[(0.0,12),(0.20,7),(0.36,14),(0.55,5),(0.72,17),(0.86,14)],S=S,scr=scr,props=bx,elb=78,cam=((3.10,Y0-2.05,1.55),(0.0,Y0-0.10,1.03),30))

@ex
def single_leg_hop_progression():
    # Single-Leg_Hop_Progression: hop on one leg over a line of cones, the other knee held up, arms help, land softly and rebound
    activate(('rectus femoris left','vastus&left','rectus femoris&left'),('gluteus medius','adductor magnus left','adductor longus left','gastrocnemius&left','soleus&left','long head of biceps femoris left','semitendinosus left')); S=0.82; scr=_track(S,gap=0.41,w=1.05); cn=[(_cone(0.20),S*(k+0.5)+0.02,0.045) for k in (-2,-1,0,1)]
    return _plyo([(0.0,-0.04,0.035,0.735),(0.13,0.02,0.035,0.655),(0.27,0.13,0.035,0.780),(0.36,0.23,0.035,0.880),(0.62,0.50,0.035,1.075),(0.86,0.70,0.035,0.870)],{'L':[(0.36,1.0,S,0.045,0.0,0.31,-18)]},BOTH([(0.0,6),(0.14,-32),(0.34,42),(0.56,64),(0.82,28)]),[(0.0,17),(0.14,25),(0.34,9),(0.60,7),(0.85,13)],S=S,scr=scr,props=cn,carry={'R':(-0.01,-0.25,-0.33)},elb=52)
