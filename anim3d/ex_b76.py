# batch 77: chest pushes from a run and from the three-point stance, three-part start, tyre flip; Turkish get-ups, open palm cleans, Bosu cable crunch.
def _hkeys(K,t,W,S,s,sgn):
    """free hands by keys (t, kind, (forward, side, up), elbow pole, finger direction, palm direction): kind 'S' = from the shoulder, 'A' = on the ground plan (forward distance, side, height). x and the directions are given for the left hand"""
    n=len(K); g=lambda j:(K[j%n][0]+(j//n),K[j%n],j//n); i=max(j for j in range(-1,n) if g(j)[0]<=t+1e-9); (t0,a,ka),(t1,b,kb_)=g(i),g(i+1); u=smooth((t-t0)/(t1-t0)); sh=PB['upper'+s].head.copy()
    def pos(k,c):
        f,x,z=k[2]; f=f+(S*c if k[1]=='A' else 0.0); return sh+Vector((sgn*x,-f,z)) if k[1]=='S' else Vector((sgn*x,Y0-(f-W),TZ+z))
    mir=lambda v:Vector((sgn*v[0],v[1],v[2])); mix=lambda q:mir(Vector(a[q]).normalized().lerp(Vector(b[q]).normalized(),u)); P=pos(a,ka).lerp(pos(b,kb_),u); d=P-sh; P=sh+d*min(1.0,0.512/d.length) if d.length>0 else P
    arm(s,sgn,P,mix(3),mix(5),curl=FLAT,grab=False); _orient(s,mix(4),mix(5)); return P
RUNF=lambda f:('S',(0.30,0.02,-0.20),(0.5,0.9,-0.6),(0.0,-1.0,0.35),(-1,0,0)) if f else ('S',(-0.16,0.10,-0.34),(0.4,1.0,0.1),(0.0,-0.8,-0.6),(-1,0,0))
FLR=((0.30,0.9,0.2),(0.0,-1.0,-0.1),(0.0,0.0,-1.0))

def _run_push(body,feet,lean,wk,S,TC,TR,BE,HK,free,cam,BR=0.115):
    """run with a chest push: the ball is held from TC to TR (offsets HK from the middle of the shoulders, unwrapped time), flies, lands, rolls and stops BE ahead of the start of the next cycle"""
    mb=_mball(BR); scr=_track(S,gap=0.40,w=1.20,y0=-3.4,y1=1.6); C_={}; L=(TR-TC)%1.0; xs=Vector((1,0,0)); z0=TZ+BR
    wy=lambda w,W:Y0-(w-W)
    def ball(t,W):
        tau=(t-TC)%1.0
        if tau<=L:
            sm=_shmid(); fl=Vector((0,wy(BE+(S if t>=TC and TC>TR else 0.0),W),z0))
            if 'O' not in C_ : C_['O']=(HK[0][1],HK[0][2])
            K=[(0.0,C_['O'][0],C_['O'][1])]+[(a,b,c) for a,b,c in HK[1:]]; dw=_cr1([(a,b) for a,b,c in K],tau); dz=_cr1([(a,c) for a,b,c in K],tau); P=sm+Vector((0,-dw,dz)); k=smooth(min(1.0,tau/0.05)); return fl.lerp(P,k),True
        u=t-TR if t>=TR else t+1-TR; base=S if t<TR else 0.0
        wr,zr=C_['R']; wl=BE+S-0.75; f=0.125
        if u<f: v=u/f; w=wr+(wl-wr)*v; z=zr+(z0-zr)*v+0.16*4*v*(1-v)
        elif u<f+0.055: v=(u-f)/0.055; w=wl+0.22*v; z=z0+0.10*4*v*(1-v)
        else: v=min(1.0,(u-f-0.055)/0.17); w=wl+0.22+0.53*(1-(1-v)**2.2); z=z0
        return Vector((0,wy(w-base,W),z)),False
    def hands(t,W):
        if 'R' not in C_ and not C_.get('busy'):
            C_['busy']=1; C_['R']=(0,0); rel(TR); q=ball(TR,C_['W'])[0]; C_['R']=(C_['W']-(q.y-Y0),q.z); C_['HR']=grab_(q); rel(TC+1e-4); q=ball(TC+1e-4,C_['W'])[0]; C_['HC']=grab_(q); rel(t)
        C_['W']=W
        if C_.get('probe'): return
        c,held=ball(t,W); C_['c']=c
        if held: grab_(c); return
        a=min(1.0,((t-TR)%1.0)/0.07); b=min(1.0,((TC-t)%1.0)/0.07)
        for sgn,s in ((1,'L'),(-1,'R')):
            P=_hkeys(free[s],t,W,S,s,sgn)
            if a<1 or b<1:
                h0=C_['HR'] if a<1 else C_['HC']; k=smooth(1-(a if a<1 else b)); Q=PB['upper'+s].head+h0[s][0]; fd=(PB['hand'+s].tail-PB['hand'+s].head).normalized(); _,_,pn=hand_frame(s); el=(PB['fore1'+s].head-(PB['upper'+s].head+P)/2).normalized(); arm(s,sgn,P.lerp(Q,k),el.lerp(h0[s][3],k),pn.lerp(h0[s][2],k),curl=FLAT,grab=False); _orient(s,fd.lerp(h0[s][1],k),pn.lerp(h0[s][2],k))
    def grab_(c):
        N={'L':xs*0.90+Vector((0,0.42,0)),'R':-xs*0.90+Vector((0,0.42,0))}; F={s:Vector((0,-0.9,-0.6+0.95*smooth(max(0.0,min(1.0,(c.z-0.30)/0.65))))) for s in 'LR'}; _ball_hands(c,BR,N,F,{'L':Vector((0.45,0.5,-0.9)),'R':Vector((-0.45,0.5,-0.9))}); o={}
        for s in 'LR': _,_,pn=hand_frame(s); o[s]=(PB['hand'+s].head-PB['upper'+s].head,(PB['hand'+s].tail-PB['hand'+s].head).normalized(),pn.copy(),(PB['fore1'+s].head-(PB['upper'+s].head+PB['hand'+s].head)/2).normalized())
        return o
    def rel(t): C_['probe']=1; r['pose'](t%1.0); C_.pop('probe')
    r=_plyo(body,feet,{'L':[(0,0),(0.5,0)],'R':[(0,0),(0.5,0)]},lean,S=S,scr=scr,wk=wk,hands=hands,extra=lambda t,W:(setattr(mb,'location',C_['c']),setattr(mb,'rotation_euler',(-(W-C_['c'].y)/BR,0,0))),cam=cam); return r
RPACT=(('pectoralis major',),('rectus abdominis','external oblique','clavicular part of&deltoid','triceps brachii','gluteus maximus','rectus femoris','vastus','gastrocnemius'))
@ex
def chest_push_run_release():
    # Chest_Push_with_Run_Release: athletic stance, the ball at the legs; draw it to the chest with the first step, push it forward with the second one and sprint after it, pick it up
    activate(*RPACT); S=3.2; run=lambda s0:[]
    fr={'L':[(0.0,)+RUNF(1),(0.42,)+RUNF(0),(0.53,)+RUNF(1),(0.65,)+RUNF(0),(0.80,'S',(0.30,0.05,-0.36),(0.6,0.7,-0.4),(0,-0.8,-0.6),(-1,0,0))],'R':[(0.0,)+RUNF(0),(0.42,)+RUNF(1),(0.53,)+RUNF(0),(0.65,)+RUNF(1),(0.80,'S',(0.30,0.05,-0.36),(0.6,0.7,-0.4),(0,-0.8,-0.6),(-1,0,0))]}
    return _run_push([(0.0,-0.12,0,0.655),(0.08,-0.10,0,0.655),(0.20,0.32,0,0.745),(0.34,1.02,0,0.790),(0.46,1.72,0,0.800),(0.57,2.35,0,0.800),(0.69,2.86,0,0.780),(0.78,3.04,0,0.680),(0.87,3.05,0,0.520),(0.95,3.07,0,0.630)],
        {'L':[(0.09,0.20,0.55,0.13,0.0,0.10,-20),(0.36,0.46,1.95,0.11,0.0,0.20,-30),(0.59,0.69,S,0.20,0.0,0.14,-24)],'R':[(0.23,0.34,1.25,-0.11,0.0,0.16,-28),(0.475,0.575,2.62,-0.11,0.0,0.20,-30),(0.71,0.80,S,-0.20,0.0,0.10,-18)]},
        [(0.0,44),(0.08,44),(0.20,28),(0.34,14),(0.46,11),(0.57,9),(0.69,16),(0.78,42),(0.87,70),(0.95,50)],[(0.0,0.0),(0.10,0.05),(0.35,1.05),(0.66,2.75),(0.85,3.18)],S,0.86,0.345,0.46,[(0.0,0.24,-0.52),(0.09,0.35,-0.43),(0.22,0.35,-0.43),(0.34,0.31,-0.15),(0.485,0.585,0.03)],fr,((3.45,Y0-2.05,1.45),(0.0,Y0-0.55,0.80),31))
@ex
def chest_push_3_point():
    # Chest_Push_from_3_point_stance: one hand on the ground, back flat, the ball in front; pull it to the chest with the first step, push it forward with the second step, run after it and settle in the stance again
    activate(*RPACT); S=3.2; st=[('S',(-0.02,0.12,-0.36),(0.5,1.0,0.3),(0.0,-0.9,-0.3),(-1,0,0))]
    fr={'R':[(0.0,'A',(0.33,0.13,0.062))+FLR,(0.12,'A',(0.33,0.13,0.062))+FLR,(0.43,)+RUNF(0),(0.545,)+RUNF(1),(0.665,)+RUNF(0),(0.80,'S',(0.18,0.04,-0.42),(0.5,0.9,-0.2),(0,-0.7,-0.7),(-0.6,0,-0.8)),(0.91,'A',(S+0.33,0.13,0.062))+FLR],'L':[(0.0,)+st[0],(0.12,)+st[0],(0.43,)+RUNF(1),(0.545,)+RUNF(0),(0.665,)+RUNF(1),(0.82,)+st[0]]}
    return _run_push([(0.0,-0.27,0,0.600),(0.12,-0.27,0,0.600),(0.20,0.00,0,0.660),(0.275,0.45,0,0.740),(0.365,1.08,0,0.790),(0.46,1.70,0,0.800),(0.57,2.28,0,0.800),(0.68,2.70,0,0.780),(0.78,2.90,0,0.720),(0.90,2.93,0,0.605)],
        {'R':[(0.145,0.255,0.62,-0.12,0.0,0.12,-22),(0.385,0.475,2.02,-0.11,0.0,0.20,-30),(0.62,0.71,S-0.40,-0.15,0.0,0.12,-22)],'L':[(0.265,0.365,1.32,0.12,0.0,0.18,-28),(0.495,0.595,2.57,0.11,0.0,0.18,-30),(0.73,0.82,S+0.08,0.16,0.0,0.08,-14)]},
        [(0.0,83),(0.12,83),(0.20,62),(0.275,36),(0.365,15),(0.46,11),(0.57,9),(0.68,12),(0.78,40),(0.90,83)],[(0.0,0.0),(0.12,0.02),(0.365,1.05),(0.66,2.70),(0.86,3.18)],S,0.15,0.368,0.62,[(0.0,0.34,-0.46),(0.075,0.36,-0.36),(0.135,0.31,-0.14),(0.218,0.585,0.03)],fr,((3.45,Y0-2.05,1.45),(0.0,Y0-0.55,0.76),31))

@ex
def linear_3_part_start():
    # Linear_3-Part_Start_Technique: one foot behind the other, the opposite hand on the line, head lower than the hips, weight on the front leg; the other arm goes straight up behind, then explode into the first strides; settle in the stance again
    activate(('long head of biceps femoris','semitendinosus','semimembranosus'),('gastrocnemius','soleus','rectus femoris','vastus','gluteus maximus')); S=2.8; scr=_track(S,gap=S/7,w=1.15,y0=-3.0,y1=1.5); dn=lambda w:('A',(w,0.11,0.060))+FLR; up=('S',(-0.42,0.12,0.16),(0.5,0.5,0.8),(0.0,0.85,0.5),(-1,0,0)); low=('S',(0.10,0.02,-0.46),(0.5,0.9,-0.2),(0,-0.5,-0.85),(-0.5,0,-0.85))
    H={'R':[(0.0,)+dn(0.42),(0.33,)+dn(0.42),(0.435,)+RUNF(0),(0.545,)+RUNF(1),(0.655,)+RUNF(0),(0.77,)+RUNF(1),(0.86,)+low,(0.94,)+dn(S+0.42)],'L':[(0.0,)+low,(0.10,)+low,(0.16,'S',(-0.10,0.08,-0.46),(0.5,0.9,0.2),(0.0,0.30,-0.95),(-1,0,0)),(0.225,)+up,(0.31,)+up,(0.375,'S',(-0.02,0.07,-0.48),(0.5,0.9,-0.1),(0.0,-0.15,-1.0),(-1,0,0)),(0.435,)+RUNF(1),(0.545,)+RUNF(0),(0.655,)+RUNF(1),(0.77,)+RUNF(0),(0.88,)+low]}
    return _plyo([(0.0,-0.10,0,0.690),(0.30,-0.09,0,0.690),(0.37,0.10,0,0.700),(0.44,0.52,0,0.760),(0.55,1.25,0,0.800),(0.66,1.95,0,0.805),(0.75,2.60,0,0.750),(0.84,2.70,0,0.765),(0.93,2.70,0,0.690)],
        {'L':[(0.445,0.555,1.62,0.10,0.0,0.22,-32),(0.67,0.76,S,0.085,0.0,0.20,-28)],'R':[(0.335,0.44,0.82,-0.10,0.0,0.18,-30),(0.56,0.665,2.36,-0.10,0.0,0.22,-32),(0.775,0.855,S-0.24,-0.085,0.0,0.07,-20)]},{'L':[(0,0),(0.5,0)],'R':[(0,0),(0.5,0)]},
        [(0.0,103),(0.30,104),(0.37,82),(0.44,46),(0.55,24),(0.66,14),(0.76,10),(0.84,34),(0.93,101)],S=S,scr=scr,wk=[(0.0,0.0),(0.32,0.02),(0.55,1.15),(0.76,2.40),(0.90,2.78)],hands=lambda t,W:[_hkeys(H[s],t,W,S,s,sg) for sg,s in ((1,'L'),(-1,'R'))],cam=((3.35,Y0-2.05,1.40),(0.0,Y0-0.30,0.76),32))

def _tyre(R_,w):
    """(the lugs lean the same way on both halves, so the turned tyre looks as before the flip and the loop closes) a tractor tyre as a group: axis along local Z, origin in the middle of its bottom face"""
    T_=mat('tyre',(0.022,0.022,0.024),0.85); e=group('tyreg'); r=w/2*0.62
    for z in (r,w-r): bpy.ops.mesh.primitive_torus_add(major_radius=R_-r-0.012,minor_radius=r,major_segments=72,minor_segments=20,location=(0,0,z)); o=bpy.context.object; o.name='tyre'; o.data.materials.append(T_); bpy.ops.object.shade_smooth(); attach(o,e)
    bpy.ops.mesh.primitive_torus_add(major_radius=R_-w*0.40,minor_radius=w*0.33,major_segments=72,minor_segments=20,location=(0,0,w/2)); o=bpy.context.object; o.name='tyre'; o.data.materials.append(T_); bpy.ops.object.shade_smooth(); attach(o,e)
    for i in range(26):
        a=2*math.pi*i/26
        for q in (1,-1): attach(box('trd',((R_-0.014)*math.cos(a+0.045*q),(R_-0.014)*math.sin(a+0.045*q),w/2+q*w*0.23),(0.036,0.055,w*0.40),T_,rot_=(0.35,0,a),bev=0.006),e)
    return e

@ex
def tire_flip():
    # Tire_Flip: squat behind the tyre with the chest on it and the hands under its edge, drive forward and up with the legs, step in with a knee, change the grip to the upper part and push it over; walk up to it and repeat
    activate(('rectus femoris','vastus'),('gluteus maximus','long head of biceps femoris','semitendinosus','gastrocnemius','pectoralis major','triceps brachii','clavicular part of&deltoid','descending part of&trapezius','flexor digitorum superficialis'),through=ERECT); RT=0.56; WT=0.32; S=2*RT+WT; N0=0.40; ty=_tyre(RT,WT); xs=Vector((1,0,0))
    AL=[(0.0,0.0),(0.09,0.0),(0.17,12.0),(0.27,38.0),(0.35,50.0),(0.42,56.0),(0.50,76.0),(0.565,98.0),(0.61,120.0),(0.65,150.0),(0.685,180.0)]
    al=lambda t:_cr1(AL,min(t,0.685))
    def mid(a):
        """middle of the bottom face (forward, up): the tyre turns about its far bottom edge until it stands on the tread, then about the other edge of the tread"""
        b=R(a); w1=N0+2*RT
        if a<=90: return (w1-RT*math.cos(b),RT*math.sin(b))
        c=b-math.pi/2; return (w1+WT-WT*math.cos(c)+RT*math.sin(c),RT*math.cos(c)+WT*math.sin(c))
    def E(a,d=0.0,o=0.0):
        """point of the bottom face at the angle a: d from the lifted edge toward the pivot, o out of the face (toward the athlete)"""
        b=R(a); m=mid(a); return (m[0]-(RT-d)*math.cos(b)-o*math.sin(b),m[1]+(RT-d)*math.sin(b)-o*math.cos(b))
    BODY=[(0.0,-0.205,0,0.392),(0.09,-0.195,0,0.395),(0.17,-0.065,0,0.505),(0.27,0.10,0,0.680),(0.35,0.33,0,0.720),(0.42,0.49,0,0.750),(0.50,0.76,0,0.760),(0.57,0.97,0,0.770),(0.63,1.08,0,0.780),(0.69,1.14,0,0.785),(0.77,1.24,0,0.760),(0.86,1.24,0,0.500),(0.94,S-0.205,0,0.392)]
    FEET={'L':[(0.27,0.37,0.46,0.17,0.0,0.13,-20),(0.545,0.655,S-0.10,0.18,0.0,0.10,-26),(0.80,0.85,S,0.20,0.0,0.03,-10)],'R':[(0.40,0.51,0.76,-0.17,0.0,0.10,-24),(0.665,0.765,S,-0.20,0.0,0.07,-20)]}
    LEAN=[(0.0,80),(0.09,79),(0.17,62),(0.27,52),(0.35,46),(0.42,35),(0.50,28),(0.57,24),(0.66,8),(0.75,14),(0.86,62),(0.94,80)]
    def hands(t,W):
        a=al(t)
        for sgn,s,c0 in ((1,'L',0.195),(-1,'R',0.265)):
            sh=PB['upper'+s].head.copy(); wz=lambda q,w0=0.0:Vector((0,Y0-(q[0]+w0-W),TZ*0+q[1]))
            def grip(g,a_,w0=0.0,rel=0.0):
                """palm on the tyre: g=0 under the rounded lower edge, fingers toward the far side; g=1 higher on the face, fingers up; between them the hand opens outward and turns about the palm while the elbow drops under it"""
                b=R(a_); no=Vector((0,math.sin(b),-math.cos(b))); eo=Vector((0,math.cos(b),math.sin(b))); ga=1-smooth(min(1.0,max(0.0,a_)/14.0)); dl=R((48+26*ga)*(1-g)); n=no*math.cos(dl)+eo*math.sin(dl); rho=0.075; rd=lambda x_:RT-math.sqrt(RT*RT-x_*x_); P=(wz(E(a_,rho+rd(0.25)-0.012),w0)-no*rho+n*rho)*(1-g)+Vector((0,0,0.050*ga*(1-g)))+wz(E(a_,OPT.get('tf_d',0.115)),w0)*g+xs*sgn*(0.25-0.05*g); f1=-eo; f1=(f1-n*f1.dot(n)).normalized(); m=n.cross(f1); q=1 if m.x*sgn>0 else -1; f=Matrix.Rotation(q*math.pi*g,3,n)@f1; P2=P+n*(0.055*math.sin(math.pi*g)+rel)
                if OPT.get('gdbg'): print('TG %.3f %s want %.3f'%(t,s,(P2+n*0.03-f*0.06-sh).length),'dy %.3f dz %.3f'%(P2.y-sh.y,P2.z-sh.z),'face gap y',round(P2.y-sh.y,3))
                _shape_hand(s,sgn,P2,n,f,tuple((-f*0.9+n*0.55+xs*sgn*0.30).lerp(Vector((sgn*0.45,0.9,-0.75)),(1-g)*smooth(min(1.0,max(0.0,(a_-4)/16.0))))),lambda v:(v-P2).dot(n))
            def free(): arm(s,sgn,sh+Vector((sgn*0.08,-0.16,-0.42)),(sgn*0.5,0.9,-0.2),(-sgn,0,0),curl=(0.25,0.3,0.25),grab=False); _orient(s,Vector((0,-0.55,-0.85)),Vector((-sgn,0,0)))
            g=max(0.0,min(1.0,(t-c0)/0.120)); fr=max(0.0,min(1.0,(t-0.565)/0.095)); gb=max(0.0,min(1.0,(t-0.79)/0.12))
            if gb>0: _mixarm(s,sgn,free,lambda:grip(0.0,0.0,S),gb,(sgn*0.05,0.03,0))
            elif fr>0: _mixarm(s,sgn,lambda:grip(1.0,min(a,99)),free,fr)
            else: _mixarm(s,sgn,lambda:grip(0.0,a),lambda:grip(1.0,a),g,(sgn*0.05,0.065,-0.02),via=((-sgn*0.10,-0.75,0.65),(-sgn,-0.10,0.0)))      # one hand at a time: off the edge, a half turn through the thumb-up hand, palm on the face
            d=PB['hand'+s].head-sh
            if OPT.get('gdbg'): print('TF %.3f %s d %.3f a %.0f'%(t,s,d.length,a))
    def extra(t,W):
        a=al(t); w,z=mid(a); ty.location=(0,Y0-(w-W),z+0.002); ty.rotation_euler=(R(a),0,0)
    r=_plyo(BODY,FEET,{'L':[(0,0),(0.5,0)],'R':[(0,0),(0.5,0)]},LEAN,S=S,wk=[(0.0,0.0),(0.10,0.02),(0.50,0.66),(0.80,1.24),(0.93,S)],hands=hands,extra=extra,cam=((3.35,Y0-1.85,1.55),(0.0,Y0-0.42,0.72),32)); return r

def _get_up(style):
    """Turkish get-up from the back to standing with the bell locked out in the left hand. Everything is keyed over 0..1 (the video plays it back down)"""
    OPT.setdefault('pronfix',1); OPT.setdefault('devmax',50); OPT.setdefault('hinge',1); OPT.setdefault('kt_lo',0.62); lunge=style=='lunge'; YP=Y0+0.10; FY=YP-0.43; kb={'L':kettlebell(0.075)}; box('mat',(-0.10,Y0+0.0,0.006),(1.15,2.15,0.012),MATM,None,0.003); fl=0.012
    activate(('clavicular part of deltoid&left','acromial part of deltoid&left','scapular spinal part of deltoid left'),('rectus abdominis','external oblique','rectus femoris','vastus','gluteus maximus','long head of biceps femoris','semitendinosus','triceps brachii&left','triceps brachii&right')+(() if lunge else ('gastrocnemius','soleus')))
    if lunge:
        T=[0.0,0.08,0.28,0.37,0.45,0.53,0.64,0.72,0.86,1.0]
        PX=[0,0,-0.02,-0.02,-0.04,-0.05,-0.01,0,0.0,0.0]; PY=[0,0,0.02,0.02,0.03,0.04,0.0,-0.04,-0.24,-0.43]; PZ=[0.150,0.150,0.143,0.143,0.275,0.375,0.475,0.500,0.66,0.795]; PT=[-90,-88,-40,-38,-26,-14,2,4,10,2]; RL=[0,0,-10,-10,-24,-34,-8,0,0,0]
        RF=[(0.0,-0.17,-0.728,0.075),(0.345,-0.17,-0.728,0.075),(0.44,-0.15,-0.46,0.115),(0.51,-0.10,0.02,0.175),(0.56,-0.11,0.28,0.165),(0.62,-0.13,0.40,0.105),(0.72,-0.13,0.41,0.118),(0.78,-0.13,0.28,0.200),(0.88,-0.15,-0.20,0.150),(0.96,-0.15,-0.43,0.071),(1.0,-0.15,-0.43,0.071)]; FA=[(0.0,-78),(0.37,-78),(0.445,0),(0.51,75),(0.56,125),(0.62,165),(0.68,165),(0.725,98),(0.80,60),(0.90,24),(0.96,21),(1.0,21)]
        HR=[(0.0,0.0),(0.525,0.0),(0.68,1.0),(1.0,1.0)]
    else:
        T=[0.0,0.08,0.28,0.38,0.50,0.60,0.72,0.86,1.0]
        PX=[0,0,-0.02,-0.02,-0.03,-0.01,0,0,0]; PY=[0,0,0.02,0.02,-0.08,-0.24,-0.29,-0.34,-0.43]; PZ=[0.150,0.150,0.143,0.143,0.215,0.300,0.360,0.58,0.795]; PT=[-90,-88,-40,-38,-12,20,27,20,2]; RL=[0,0,-10,-10,-14,-4,0,0,0]
        RF=[(0.0,-0.17,-0.728,0.075),(0.345,-0.17,-0.728,0.075),(0.43,-0.19,-0.62,0.110),(0.50,-0.19,-0.44,0.078),(1.0,-0.19,-0.44,0.078)]; FA=[(0.0,-78),(0.36,-78),(0.44,0),(0.50,21),(1.0,21)]
        HR=[(0.0,0.0),(0.47,0.0),(0.60,1.0),(1.0,1.0)]
    WP=[(0.0,0.0),(0.05,0.0721),(0.1,0.1442),(0.15,0.2147),(0.2,0.2864),(0.25,0.3548),(0.3,0.3915),(0.35,0.417),(0.4,0.4447),(0.45,0.4761),(0.5,0.4985),(0.55,0.5173),(0.6,0.5426),(0.65,0.5864),(0.7,0.6488),(0.75,0.6957),(0.8,0.7237),(0.85,0.7838),(0.9,0.8558),(0.95,0.9279),(1.0,1.0)]      # the sweep of the free leg took 6 frames (26 deg per frame): time is spread so that no bone turns faster than about 10 deg per frame
    kv=lambda A,t:_cr1(list(zip(T,A)),t); rv=lambda K,i,t:_cr1([(k[0],k[i]) for k in K],t)
    def pose(p):
        t=_cr1(WP,p) if lunge else p; pt=kv(PT,t); rl=kv(RL,t); reset(); rot('pelvis',R(pt),'X'); rot('pelvis',R(rl),'Y'); move('pelvis',(kv(PX,t),YP+kv(PY,t),kv(PZ,t)+fl*0.5)); up=max(0.0,min(1.0,(pt+90)/50))
        cv=_cr1([(0.0,0.0),(0.12,10.0),(0.28,9.0),(0.45,2.0),(1.0,0.0)],t)
        for b in ('spine1','spine2','spine3','chest'): rot(b,R(cv),'X')
        rot('neck',R(-8*up-6*(1-up)),'X'); rot('neck',R(-10*math.sin(math.pi*min(1.0,max(0.0,(t-0.05)/0.9)))),'Y'); rot('clavL',R(-12*up),'Y'); upd()
        lf=(0.17,FY,0.071+fl); leg('L',1,lf,(0.10,-0.35,1.0) if t<0.3 else tuple(Vector((0.10,-0.35,1.0)).lerp(Vector((0.35,-1,0.15)),smooth(min(1.0,(t-0.3)/0.3)))),(0.18,-0.91,-0.36))
        fa=rv(FA,1,t); a=R(fa); q=(rv(RF,1,t),YP+rv(RF,2,t),rv(RF,3,t)+fl)
        kn=smooth(max(0.0,min(1.0,(t-0.36)/0.14))); po=Vector((-0.05,-0.15,1.0)).lerp(Vector((-0.30,-1.0,0.4)),kn)
        if lunge and t>0.33:      # the knee follows its own path to the floor: with the ankle close to the hip a fixed pole makes it jump
            KN=[(0.33,-0.132,-0.376,0.150),(0.39,-0.175,-0.372,0.165),(0.44,-0.310,-0.285,0.205),(0.50,-0.370,-0.120,0.135),(0.56,-0.310,0.015,0.065),(0.63,-0.236,0.072,0.085),(0.73,-0.232,0.040,0.110),(0.85,-0.21,-0.40,0.30),(1.0,-0.17,-0.62,0.42)]; Q=Vector([_cr1([(k_[0],k_[i_]) for k_ in KN],t) for i_ in (1,2,3)]); w=smooth(max(0.0,min(1.0,(t-0.33)/0.05)))*(1-smooth(max(0.0,min(1.0,(t-0.70)/0.10)))); pk=(Q-(PB['thighR'].head+Vector(q))/2).normalized(); po=Vector((-0.05,-0.15,1.0) if t<0.5 else (-0.30,-1.0,0.0)).normalized().lerp(pk,w)
        leg('R',-1,q,tuple(po),(-0.10,-math.cos(a),-math.sin(a))); upd()
        if lunge:
            tp=_cr1([(0.0,0.0),(0.68,0.0),(0.725,1.0),(0.82,0.6),(0.92,0.0),(1.0,0.0)],t); b_=R(fa*(1-tp)+6*tp) if t>0.66 else a; aim('toeR',(-0.08,-math.cos(b_),-math.sin(b_)))
        sh=PB['upperL'].head.copy(); g=arm('L',1,sh+Vector((0.012,0.0,0.574)),(1.0,0.35,0.0),(0,-1,0),sq=0.03,bar=(1,0,0))
        fr=_cr1(HR,t); h0=Vector((-0.66,YP+0.53,fl)).lerp(Vector((-0.40,YP+0.36,fl)),smooth(max(0.0,min(1.0,(t-0.06)/0.16)))); sr=PB['upperR'].head.copy(); lft=0.07*math.sin(math.pi*max(0.0,min(1.0,(t-0.06)/0.16)))
        if fr<=0: d=(h0-sr); d.z=0; d=d.normalized(); hd=Vector((-0.8,0.45,0)).normalized(); _flat_palm('R',-1,h0+Vector((0,0,0.05+lft)),hd,Vector((0,0,-1)),lambda v:v.z-fl-0.029-lft,(-0.6,1.0,0.35),(-0.3,0.3,-1),bar=(1,0,0) if False else tuple(Vector((0,0,1)).cross(hd)))
        else:
            W=sr+Vector((-0.30,-0.04,-0.36)); P0=h0-Vector((-0.8,0.45,0)).normalized()*0.075+Vector((0,0,0.045)); P=P0.lerp(W,fr); d=P-sr; P=sr+d*min(1.0,0.512/d.length); hd=Vector((-0.8,0.45,0)).normalized().lerp(Vector((-0.45,-0.25,-0.8)),fr); pn=Vector((0,0,-1)).lerp(Vector((0.5,-0.2,-0.5)),fr); arm('R',-1,P,Vector((-0.6,1.0,0.35)),pn,curl=FLAT,grab=False); _orient('R',tuple(hd.normalized()),tuple(pn.normalized()))
        if OPT.get('gdbg'): print('GU %.2f'%t,'arm R %.3f'%(PB['handR'].head-PB['upperR'].head).length,'to hand %.3f'%(h0-sr).length,[(s,round((PB['foot'+s].head-PB['thigh'+s].head).length,3),round(PB['shin'+s].head.z,2)) for s in 'LR'])
        return dict(g={'L':g},q={'L':1.0})
    return dict(F=0.0,pose=pose,update=_kc_upd(kb),cam=tuple(OPT.get('gu_cam',((-2.75,Y0-2.35,1.65),(-0.05,Y0-0.12,0.86),30))))
@ex
def turkish_get_up_lunge():
    # Kettlebell_Turkish_Get-Up_(Lunge_style): on the back with the bell locked out, sit up onto the free hand, lift the hips and sweep the leg back to one knee, stand up; the arm with the bell stays vertical; go back down the same way
    return _get_up('lunge')
@ex
def turkish_get_up_squat():
    # Kettlebell_Turkish_Get-Up_(Squat_style): the same beginning, then both feet under the hips and up from a deep squat
    return _get_up('squat')

def _open_palm(two):
    """clean a kettlebell, let go of the handle at chest height so that it turns over once, catch the ball in the open palm(s), toss it forward, catch the handle and lower it to the floor"""
    OPT.setdefault('pronfix',1); OPT.setdefault('hinge',1); OPT.setdefault('hingemax',45); activate(('long head of biceps femoris','semitendinosus','semimembranosus'),('gluteus maximus','rectus femoris','vastus','clavicular part of&deltoid','longissimus','iliocostalis')+(() if two else ('flexor carpi&left','flexor digitorum superficialis&left')),through=ERECT); BR=0.095; kb=kettlebell(BR); HH=BR*1.6; xs=Vector((1,0,0)); SD=(('L',1),('R',-1)) if two else (('L',1),); TA,TB,TD,TE=0.255,0.365,0.555,0.633
    HK=[(0.0,1.0),(0.05,1.0),(0.21,0.10),(0.265,0.0),(0.36,0.03),(0.42,0.13),(0.51,0.02),(0.60,0.0),(0.66,0.04),(0.75,0.35),(0.90,1.0)]
    def body(t):
        h=max(0.0,_wrapk(HK,t)); reset(); rot('pelvis',R(54*h),'X'); move('pelvis',(0,Y0+0.02+0.27*h,0.808-0.335*h)); rot('neck',R(-30*h),'X')
        for sgn,s in ((1,'L'),(-1,'R')): leg(s,sgn,(sgn*0.27,Y0-0.03,0.073),(sgn*0.50,-1,0.12),(sgn*0.24,-0.90,-0.36))
        upd()
    def grip_at(t):
        """the middle of the handle while the hands hold it"""
        sm=_shmid(); X=0.0 if two else PB['upperL'].head.x-0.06; fl=Vector((0,Y0-0.07,BR+HH)); K=[(0.06,-0.10,-0.55),(0.21,-0.17,-0.53),(TA,-0.31,-0.34),(TE,-0.42,-0.30),(0.75,-0.20,-0.52),(0.88,-0.10,-0.55)]; y=_cr1([(a,b) for a,b,c in K],t); z=_cr1([(a,c) for a,b,c in K],t); q=sm+Vector((0,y,z)); k=smooth(max(0.0,min(1.0,(t-0.055)/0.13)))*(1-smooth(max(0.0,min(1.0,(t-0.77)/0.125)))); P=fl.lerp(q,k); P.x=X*k*k
        d=P-sm; return sm+d*min(1.0,(0.555 if two else 0.570)/d.length)
    def palm_c(t):
        sm=_shmid(); X=0.0 if two else PB['upperL'].head.x-0.035; y=_cr1([(TB,-0.265),(0.42,-0.255),(0.50,-0.26),(TD,-0.35)],t); z=_cr1([(TB,-0.075),(0.42,-0.145),(0.50,-0.135),(TD,-0.095)],t); return Vector((X,sm.y+y,sm.z+z+(0.0 if two else 0.03)))
    def cap(s): _,_,pn=hand_frame(s); return PB['hand'+s].head-PB['upper'+s].head,(PB['hand'+s].tail-PB['hand'+s].head).normalized(),pn.copy(),(PB['fore1'+s].head-(PB['upper'+s].head+PB['hand'+s].head)/2).normalized(),PB['hand'+s].matrix.to_quaternion()
    def handle(H):
        for s,sgn in SD: d=H-PB['upper'+s].head; arm(s,sgn,H+(xs*sgn*0.040 if two else Vector((0,0,0))),(sgn*0.7,0.55,-0.45),(0,0.8,-0.5) if d.z>-0.45 else (0,1,-0.15),bar=(1,0,0),curl=CURL_RING)
        return {s:cap(s) for s,_ in SD}
    def palms(c):
        for s,sgn in SD: _one_ball(s,sgn,c,BR,(sgn*0.55,0.15,-0.82) if two else (0.12,0.22,-0.97),(sgn*0.10,-1.0,-0.25),(sgn*0.35,0.1,-1.0))
        return {s:cap(s) for s,_ in SD}
    def mix(A,B,k,out):
        cu=tuple(a+(b-a)*k for a,b in zip(*((CURL_RING,FLAT) if out>0 else (FLAT,CURL_RING))))
        for s,sgn in SD:
            a,b=A[s],B[s]; w=smooth(k); P=PB['upper'+s].head+a[0].lerp(b[0],w)+Vector((sgn*0.085*math.sin(math.pi*k),0,0)); arm(s,sgn,P,a[3].lerp(b[3],w),(-sgn,0,0),curl=cu,grab=False)
            f_=(PB['hand'+s].head-PB['fore1'+s].head).normalized(); _orient(s,f_,Vector((-sgn,0,0))); q=PB['hand'+s].matrix.to_quaternion(); q=a[4].slerp(q,w).slerp(q.slerp(b[4],w),w); pb=PB['hand'+s]; pb.matrix=Matrix.Translation(pb.head)@q.to_matrix().to_4x4(); upd()      # over the palm-in position: a forearm turns through the thumb-up hand, never the other way round
    C_={}
    def pose(p):
        t=p%1.0
        if not C_: body(TA); C_['A']=grip_at(TA)-Vector((0,0,HH)); body(TB); C_['B']=palm_c(TB); body(TD); C_['D']=palm_c(TD); body(TE); C_['E']=grip_at(TE)-Vector((0,0,HH))
        body(t); rl=0.0
        if t<=TA or t>=TE: H=grip_at(t); handle(H); c=H-Vector((0,0,HH))
        elif t<TB: v=(t-TA)/(TB-TA); c=C_['A'].lerp(C_['B'],v)+Vector((0,0,0.20*4*v*(1-v))); rl=-360*v; A=handle(grip_at(TA)); B=palms(palm_c(TB)); mix(A,B,min(1.0,v/0.85),1)
        elif t<=TD: c=palm_c(t); palms(c)
        else: v=(t-TD)/(TE-TD); c=C_['D'].lerp(C_['E'],v)+Vector((0,0,OPT.get('op_up',0.035)*4*v*(1-v))); A=palms(palm_c(TD)); B=handle(grip_at(TE)); mix(A,B,min(1.0,v/0.90),-1)
        if not two: _free_arm(1-max(0.0,min(1.0,_wrapk(HK,t))))
        if OPT.get('gdbg'): print('OP %.3f'%t,'c',tuple(round(x,2) for x in c),'arm %.3f'%(PB['handL'].head-PB['upperL'].head).length,'leg',round((PB['footL'].head-PB['thighL'].head).length,3))
        return dict(c=c,rl=rl)
    def update(st_,p): kb.location=st_['c']; kb.rotation_euler=(R(st_['rl']),0,0)
    return dict(F=0.0,pose=pose,update=update,cam=tuple(OPT.get('op_cam',((2.35,Y0-2.55,1.40),(0.0,Y0-0.02,0.90),33))))
@ex
def open_palm_kettlebell_clean():
    # Open_Palm_Kettlebell_Clean: both hands on the handle, the ball is caught in both palms
    return _open_palm(True)
@ex
def one_arm_open_palm_kettlebell_clean():
    # One-Arm_Open_Palm_Kettlebell_Clean: the same with one hand
    return _open_palm(False)

@ex
def bosu_cable_crunch_side_bends():
    # Bosu_Ball_Cable_Crunch_With_Side_Bends: the small of the back over a Bosu ball, a handle of two low pulleys in each hand, arms straight along the sides; crunch, then hold the trunk raised and bend to one side and to the other
    OPT.setdefault('pronfix',1); OPT.setdefault('hinge',1); activate(('rectus abdominis',),('external oblique','internal oblique','quadratus lumborum','iliocostalis lumborum','iliacus','psoas')); YB=Y0+0.10; RB2,HB2=0.32,0.215; YT=YB+1.18
    BOS=mat('bosu',(0.05,0.13,0.42),0.45); bpy.ops.mesh.primitive_uv_sphere_add(radius=1.0,segments=64,ring_count=32,location=(0,YB,0.035)); o=bpy.context.object; o.name='bosu'; o.scale=(RB2,RB2,HB2); o.data.materials.append(BOS); bpy.ops.object.shade_smooth()
    bpy.ops.mesh.primitive_cylinder_add(vertices=96,radius=RB2+0.012,depth=0.05,location=(0,YB,0.025)); q_=bpy.context.object; q_.name='bosub'; q_.data.materials.append(GRAPH)
    st,pp=_low_towers(YT,0.62); up_=_two_handles(st,pp); KU=[(0.0,0.0),(0.04,0.0),(0.18,1.0),(0.22,1.0),(0.36,0.0),(0.40,0.0),(0.50,0.80),(0.90,0.80),(1.0,0.0)]; KS=[(0.0,0.0),(0.50,0.0),(0.61,1.0),(0.65,1.0),(0.77,-1.0),(0.81,-1.0),(0.90,0.0),(1.0,0.0)]
    f=MODEL_DIR+'/smr_cal.json'; H=[]
    def body(u,sd,h):
        reset(); rot('pelvis',R(-66+7*u),'X'); move('pelvis',(0,YB-0.235,h))
        for b in ('spine1','spine2','spine3','chest'):
            T3=tf(b).to_3x3(); rot(b,R(-9.5+17.5*u),(T3@Vector((1,0,0))).normalized()); upd(); T3=tf(b).to_3x3(); rot(b,R(-7.5*sd),(T3@Vector((0,1,0))).normalized()); upd()
        T3=tf('neck').to_3x3(); rot('neck',R(8+4*u),(T3@Vector((1,0,0))).normalized()); upd()
    def solve():
        C=_js.load(open(f)) if _os.path.exists(f) else {}
        if 'bosu' in C and not OPT.get('recal'): return C['bosu']
        import numpy as _np; o_=[]
        for u in (0.0,0.33,0.66,1.0):
            h=0.26
            for i in range(8):
                body(u,0.0,h); V=_skin_co(); r=_np.hypot(V[:,0],V[:,1]-YB); m=(r<RB2*0.93)&(V[:,2]>0.03); z=0.035+HB2*_np.sqrt(1-(r[m]/RB2)**2); g=float((z-V[m][:,2]).max())-0.016; h+=g
                if abs(g)<0.001: break
            o_.append(round(h,4))
        C=_js.load(open(f)) if _os.path.exists(f) else {}; C['bosu']=o_; _js.dump(C,open(f,'w')); print('BOSU',o_); return o_
    def pose(p):
        if not H: H.extend(solve())
        t=p%1.0; u=_keys(KU,t); sd=_keys(KS,t); body(u,sd,_cr1(list(zip((0.0,0.33,0.66,1.0),H)),u)); g={}
        for sgn,s in ((1,'L'),(-1,'R')): leg(s,sgn,(sgn*0.29,YB-0.235-0.50,0.071),(sgn*0.45,-0.35,1.0),(sgn*0.22,-0.90,-0.36))
        upd(); T3=tf('chest').to_3x3()
        for sgn,s in ((1,'L'),(-1,'R')): sh=PB['upper'+s].head.copy(); d=(T3@Vector((sgn*0.23,-0.10,-1.0))).normalized(); d.x=sgn*max(0.20,abs(d.x)); d=d.normalized(); W=sh+d*0.572; W.z=max(W.z,0.10); g[s]=arm(s,sgn,W,T3@Vector((sgn*0.8,0.8,0.0)),(-sgn,0,0),bar=tuple(d.cross(Vector((sgn,0,0)))))
        if OPT.get('gdbg'): print('BC %.2f u %.2f s %.2f'%(t,u,sd),'head z %.2f'%PB['head'].tail.z,'hand',tuple(round(x,2) for x in g['L']))
        return dict(g=g)
    return dict(F=-0.005,pose=pose,update=up_,cam=tuple(OPT.get('bo_cam',((2.45,YB-1.95,1.35),(0.0,YB+0.10,0.40),36))))
