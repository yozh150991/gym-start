# batch 76: explosive push-ups (clock, drop, incline depth jump, over a kettlebell), muscle-ups on rings (strict, kipping), rope climb, London bridges.
STEPM=mat('stepm',(0.10,0.11,0.12),0.6); ROPEM=mat('ropem',(0.50,0.38,0.22),0.9); PUP=(('pectoralis major','triceps brachii'),('clavicular part of&deltoid','anconeus','serratus anterior','rectus abdominis'))

def _pu_pose(z,yaw=0.0,piv=None,toe=0.046,TY=None,lo=38,hi=102,lift=0.0):
    """straight body on the toes with the shoulders at height z (pitch is solved), then turned by yaw degrees about the vertical through piv (default: between the toes); lift > 0 raises the left shoulder by turning the trunk (deg)"""
    TY=Y0+0.62 if TY is None else TY; o=OPT.get('toe_z'); OPT['toe_z']=toe; _bisect(_pu_body(TY),R(lo),R(hi),z)
    if o is None: OPT.pop('toe_z')
    else: OPT['toe_z']=o
    if lift: [rot(b,R(-lift/4),'Y') for b in ('spine1','spine2','spine3','chest')]
    if yaw:
        pv=Vector(piv or (0,TY,0)); P=PB['pelvis'].head.copy(); rot('pelvis',R(yaw),'Z'); move('pelvis',pv+Matrix.Rotation(R(yaw),3,'Z')@(P-pv))
    upd()
def _pu_palm(s,sgn,q,yaw=0.0,z0=0.012,hd=0.05,pole=(0.55,1.0,0.35)):
    """flat palm on a surface of height z0 at the point q (x, y), the hand turned with the body"""
    M=Matrix.Rotation(R(yaw),3,'Z'); _flat_palm(s,sgn,Vector((q[0],q[1],z0+0.05)),(M@Vector((sgn*hd,-1,0))).normalized(),Vector((0,0,-1)),lambda v:v.z-z0-0.029,tuple(M@Vector((sgn*pole[0],pole[1],pole[2]))),tuple(M@Vector((0,0.6,-0.8))),bar=tuple(M@Vector((1,0,0))))
PUZ=[(0.0,0.0),(0.29,-1.0),(0.42,0.0),(0.50,0.40),(0.58,0.02),(0.66,-0.22),(0.84,0.0)]

@ex
def clock_push_up():
    # Clock_Push-Up: every rep ends with an explosive push that throws the body off the floor and about 30 degrees round the clock; here one hop forward and one back, so the loop closes
    OPT.setdefault('pronfix',1); bpy.ops.mesh.primitive_cylinder_add(vertices=128,radius=1.12,depth=0.012,location=(0,Y0-0.10,0.006)); o_=bpy.context.object; o_.name='mat'; o_.data.materials.append(MATM); activate(*PUP); PV=Vector((0,Y0-0.10,0))
    for i in range(12): a=2*math.pi*i/12; box('tick%d'%i,(math.sin(a)*1.02,Y0-0.10+math.cos(a)*1.02,0.0128),(0.018,0.12,0.0016),TLINE,rot_=(0,0,-a),bev=0.0005)
    C_={}
    def pose(p):
        t=p%1.0; h=0 if t<0.5 else 1; u=(t%0.5)/0.5; v=_wrapk(PUZ,u); z=0.53+(v*0.29 if v<0 else v*0.30); k=smooth(max(0.0,min(1.0,(u-0.42)/0.16))); yw=(-15+30*k)*(1 if h==0 else -1); a=max(0.0,v)*0.30
        if 'HY' not in C_: _pu_pose(0.53); C_['HY']=_shmid().y-0.01
        _pu_pose(z-0.10*a,yw,PV,toe=0.046+0.30*a); M=Matrix.Rotation(R(yw),3,'Z')
        for sgn,s in ((1,'L'),(-1,'R')): q=PV+M@(Vector((sgn*0.25,C_['HY'],0))-PV); _pu_palm(s,sgn,q,yw,0.012+0.85*a)
        if OPT.get('gdbg'): print('CP %.3f yaw %.1f z %.3f a %.3f'%(t,yw,z,a))
        return {}
    return dict(F=0.0,pose=pose,update=lambda st_,p:None,cam=tuple(OPT.get('ck_cam',((2.35,Y0-2.25,1.75),(0.0,Y0-0.06,0.20),39))))

@ex
def drop_push():
    # Drop_Push: hands on two low boxes; press off, drop between them to shoulder width, absorb the landing with bent arms, push up, put the hands back on the boxes one by one
    OPT.setdefault('pronfix',1); activate(*PUP); H=0.22; C_={}
    def pose(p):
        if 'YB' not in C_: _pu_pose(0.690,toe=0.046); C_['YB']=_shmid().y-0.01; _pu_pose(0.52,toe=0.046); C_['YF']=_shmid().y-0.01
        if 'bx' not in C_:
            C_['bx']=1
            for sx in (1,-1): b=_pbox(H,0.36,0.42); b.location=(sx*0.575,C_['YB']+0.0,0)
        t=p%1.0; z=_wrapk([(0.0,0.690),(0.08,0.690),(0.15,0.655),(0.205,0.712),(0.235,0.698),(0.262,0.635),(0.285,0.540),(0.37,0.275),(0.42,0.285),(0.53,0.525),(0.58,0.530),(0.69,0.598),(0.77,0.606),(0.88,0.680),(0.94,0.690)],t); lf=_keys([(0.0,0.0),(0.54,0.0),(0.70,23.0),(0.775,23.0),(0.90,0.0),(1.0,0.0)],t); _pu_pose(z,toe=0.046,lift=lf)
        for sgn,s,b0 in ((1,'L',0.58),(-1,'R',0.775)):
            A=Vector((sgn*0.47,C_['YB'],H)); B=Vector((sgn*0.21,C_['YF'],0.0))
            if t<0.42: v=max(0.0,min(1.0,(t-0.205)/0.080)); q=A.lerp(B,1-(1-v)**1.6); hz=H*(1-smooth(max(0.0,(v-0.25)/0.75)))+0.10*math.sin(math.pi*v)**0.8*(1-v)
            else: v=max(0.0,min(1.0,(t-b0)/0.115)); w=smooth(v); q=B.lerp(A,smooth(max(0.0,(v-0.12)/0.88))); hz=H*smooth(min(1.0,v/0.60))+0.07*math.sin(math.pi*v)
            _pu_palm(s,sgn,q,0.0,hz,pole=(0.30,1.0,0.35))
        if OPT.get('gdbg'): print('DP %.3f z %.3f'%(t,z))
        return {}
    pose(0.0); return dict(F=0.0,pose=pose,update=lambda st_,p:None,cam=tuple(OPT.get('dp_cam',((2.35,Y0-2.25,1.30),(0.0,Y0+0.02,0.36),42))))

@ex
def incline_push_up_depth_jump():
    # Incline_Push-Up_Depth_Jump: feet on a box, hands on the floor just inside two steps; lower, push off, land with the hands on the steps and absorb, push off again and land on the floor
    OPT.setdefault('pronfix',1); activate(*PUP); H=0.12; FB=0.30; TY=Y0+0.62; b=_pbox(FB,0.56,0.40); b.location=(0,TY+0.06,0); C_={}
    def pose(p):
        if 'HY' not in C_:
            _pu_pose(0.53,toe=FB+0.046); C_['HY']=_shmid().y-0.01
            for sx in (1,-1): box('stp',(sx*0.470,C_['HY']-0.02,H/2),(0.36,0.98,H),STEPM,bev=0.02); box('stt',(sx*0.470,C_['HY']-0.02,H+0.001),(0.31,0.92,0.004),RUB,bev=0.001)
        t=p%1.0; z=_wrapk([(0.0,0.530),(0.05,0.525),(0.15,0.265),(0.235,0.545),(0.262,0.625),(0.290,0.660),(0.312,0.640),(0.335,0.590),(0.41,0.445),(0.50,0.605),(0.56,0.605),(0.645,0.380),(0.725,0.630),(0.748,0.668),(0.768,0.680),(0.790,0.650),(0.818,0.535),(0.88,0.375),(0.96,0.525)],t); _pu_pose(z,toe=FB+0.046)
        for sgn,s in ((1,'L'),(-1,'R')):
            A=Vector((sgn*0.215,C_['HY'],0)); B=Vector((sgn*0.375,C_['HY'],0))
            if t<0.5: v=max(0.0,min(1.0,(t-0.235)/0.100)); q=A.lerp(B,smooth(max(0.0,(v-0.08)/0.92))); hz=H*smooth(min(1.0,v/0.50))+0.10*math.sin(math.pi*v)
            else: v=max(0.0,min(1.0,(t-0.725)/0.093)); q=B.lerp(A,smooth(min(1.0,v/0.90))); hz=H*(1-smooth(max(0.0,(v-0.45)/0.55)))+0.09*math.sin(math.pi*v)
            _pu_palm(s,sgn,q,0.0,hz,pole=(0.35,1.0,0.35))
        if OPT.get('gdbg'): print('IP %.3f z %.3f'%(t,z))
        return {}
    pose(0.0); return dict(F=0.0,pose=pose,update=lambda st_,p:None,cam=tuple(OPT.get('id_cam',((2.35,Y0-2.25,1.30),(0.0,Y0+0.02,0.34),42))))

@ex
def plyo_kettlebell_pushups():
    # Plyo_Kettlebell_Pushups: one hand on the handle of a kettlebell, the other one on the floor; lower, push off so hard that the body flies over to the other side of the bell and the hands change
    OPT.setdefault('pronfix',1); floor_mat(Y0-0.08,2.05,1.35); activate(*PUP); kb=kettlebell(0.085); C_={}; YW=13.0; HZ=0.012+0.085+0.135
    def pose(p):
        if 'HY' not in C_: _pu_pose(0.53); C_['HY']=_shmid().y-0.01; kb.location=(0,C_['HY'],0)
        t=p%1.0; h=0 if t<0.5 else 1; u=(t%0.5)/0.5; v=_wrapk(PUZ,u); z=0.535+(v*0.145 if v<0 else v*0.30); k=smooth(max(0.0,min(1.0,(u-0.42)/0.16))); yw=YW*(1-2*k)*(1 if h==0 else -1); a=max(0.0,v)*0.30; _pu_pose(z,yw); g={}
        for sgn,s in ((1,'L'),(-1,'R')):
            FL=Vector((sgn*0.53,C_['HY']+0.03,0)); KB_=Vector((0,C_['HY'],HZ)); onf0=(sgn>0)==(h==0); w=1-k if onf0 else k      # w = 1: this hand is on the floor side
            if (onf0 and k<=0.0) or ((not onf0) and k>=1.0): _pu_palm(s,sgn,FL,yw,0.012)
            elif (onf0 and k>=1.0) or ((not onf0) and k<=0.0): g[s]=arm(s,sgn,KB_,(sgn*0.9,0.9,0.25),(0,0.35,-1),bar=(1,0,0),curl=CURL_RING)
            else:
                q=KB_.lerp(FL,w); q.z=0.0; hz=(HZ+0.02)*(1-w)+0.012*w+0.14*math.sin(math.pi*k)**0.8
                _mixarm(s,sgn,lambda: _pu_palm(s,sgn,q,yw,hz),lambda: arm(s,sgn,KB_,(sgn*0.9,0.9,0.25),(0,0.35,-1),bar=(1,0,0),curl=CURL_RING),max(0.0,min(1.0,(0.45-w)/0.45)))      # the hand closes on the handle and opens from it over several frames
        if OPT.get('gdbg'): print('PK %.3f yaw %.1f z %.3f k %.2f'%(t,yw,z,k),{s_:tuple(round(x,3) for x in q_) for s_,q_ in g.items()})
        return {}
    def update(st_,p): _place_axes(kb,Vector((0,C_['HY'],0.012+0.085)),(1,0,0),(0,0,1))
    pose(0.0); return dict(F=0.0,pose=pose,update=update,cam=tuple(OPT.get('pk_cam',((1.35,Y0-3.05,1.25),(0.0,Y0-0.05,0.26),40))))

def _rbar(sx,ba):
    """direction of the ring's grip: along y in the hang, turned across (ba degrees) while the forearm lies level in the transition"""
    b=R(ba); return Vector((OPT.get('mu_s',-1)*sx*math.sin(b),math.cos(b),0))
def _rings(HB,YB,GX,top=4.6):
    """two gymnastic rings on straps; put(tilt, shift) sets the outward tilt in degrees"""
    RR=0.09; ob={}
    for sx in (1,-1): ob[sx]=(_torus('ring',(0,0,0),(0,1,0),RR,0.014,WOOD),beam('rgs',(0,0,0),(0,0,1),0.010,CAB),box('rgb',(0,0,0),(0.014,0.045,0.03),STEEL,None,0.002))
    def put(tl,ba=0.0,gx=None):
        a=R(tl)
        for sx,(rg,st,bk) in ob.items():
            b=_rbar(sx,ba); o=Vector((sx,0,0)); o=(o-b*o.dot(b)); o=o.normalized() if o.length>0.05 else Vector((0,1,0)); u=(o*math.sin(a)+Vector((0,0,1))*math.cos(a)).normalized(); G=Vector((sx*(gx or GX),YB,HB)); rg.location=G+u*RR; rg.rotation_euler=b.cross(u).to_track_quat('Z','Y').to_euler(); T=G+u*(2*RR+0.008); E=Vector((sx*0.285,YB,top)); setbeam(st,T,E,up=(1,0,0)); bk.location=T.lerp(E,0.10/(E-T).length)
    return put
def _ring_up(K,LG,cyc,HB,cam,TI,BA,wide=0.085):
    """K = keys (t, shoulders behind the grip, above the grip, trunk lean, elbow pole x y z); LG = keys (t, thigh angle forward, knee bend); TI = keys of the ring tilt"""
    OPT.setdefault('pronfix',1); OPT.setdefault('hinge',1); GX=0.252; YB=Y0-0.05; put=_rings(HB,YB,GX)
    f=lambda i,t:(_wrapk([(k[0],k[i]) for k in K],t) if cyc else _cr1([(k[0],k[i]) for k in K],t)); fl=lambda i,t:(_wrapk([(k[0],k[i]) for k in LG],t) if cyc else _cr1([(k[0],k[i]) for k in LG],t)); ft=lambda t:(_wrapk(TI,t) if cyc else _cr1(TI,t)); fb=lambda t:(_wrapk(BA,t) if cyc else _cr1(BA,t))
    def pose(p):
        t=p%1.0 if cyc else p; dy,dz,ln=(f(i,t) for i in (1,2,3)); pl=[f(i,t) for i in (4,5,6)]; ta,kb_=fl(1,t),fl(2,t); reset(); rot('pelvis',R(ln),'X'); rot('neck',R(-0.55*ln),'X'); el=smooth(max(0.0,min(1.0,(-dz-0.10)/0.40)))
        for sgn,s in ((1,'L'),(-1,'R')): rot('clav'+s,R(-sgn*(4+16*el)),'Y')
        upd(); m=_shmid(); P=PB['pelvis'].head.copy(); move('pelvis',P+Vector((0,YB+dy-m.y,HB+dz-m.z)))
        for sgn,s in ((1,'L'),(-1,'R')): a=R(ta-ln); aim('thigh'+s,(sgn*0.05,-math.sin(a),-math.cos(a))); b=a-R(kb_); aim('shin'+s,(-sgn*0.01,-math.sin(b),-math.cos(b))); aim('foot'+s,(0,-math.sin(b+0.75),-math.cos(b+0.75)))
        upd(); g={}
        ba=fb(t); gx=GX+wide*max(0.0,math.sin(R(ba)))**1.2      # the rings are pushed apart while the shoulders pass between them
        for sgn,s in ((1,'L'),(-1,'R')):
            H=(sgn*gx,YB,HB); b0=_rbar(sgn,ba); ax=b0; pn=Vector((-sgn,0,0))
            for _ in range(3): g[s]=arm(s,sgn,H,(sgn*pl[0],pl[1],pl[2]),tuple(pn),bar=tuple(ax)); fd=(PB['hand'+s].head-PB['fore1'+s].head).normalized(); ax=b0-fd*b0.dot(fd); ax=(ax.normalized() if ax.length>0.2 else b0); pn=fd.cross(ax)*sgn
        if OPT.get('gdbg'): print('RU %.3f'%t,'d',round((PB['upperL'].head-Vector((GX,YB,HB))).length,3),'el',tuple(round(x,3) for x in PB['fore1L'].head),'foot z',round(PB['footL'].tail.z,3))
        return dict(g=g,t=t,gx=gx)
    return dict(F=0.0,pose=pose,update=lambda st_,p:put(ft(st_['t']),fb(st_['t']),st_['gx']),cam=cam)
def _cr1(K,t):
    """monotone smooth keys on 0..1, flat at both ends"""
    t=max(K[0][0],min(K[-1][0],t)); i=max(j for j in range(len(K)-1) if K[j][0]<=t+1e-9); s=lambda j:(K[j+1][1]-K[j][1])/(K[j+1][0]-K[j][0])
    def m(j):
        if j==0 or j==len(K)-1: return 0.0
        a,b=s(j-1),s(j); return 0.0 if a*b<=0 else 2*a*b/(a+b)
    h=K[i+1][0]-K[i][0]; u=(t-K[i][0])/h; return (2*u**3-3*u*u+1)*K[i][1]+(u**3-2*u*u+u)*h*m(i)+(-2*u**3+3*u*u)*K[i+1][1]+(u**3-u*u)*h*m(i+1)
MUP=(('latissimus dorsi','teres major'),('biceps brachii','brachialis','rectus abdominis','rhomboid','transverse part of&trapezius','triceps brachii','sternocostal head of pectoralis major','brachioradialis','flexor carpi'))
@ex
def muscle_up():
    # Muscle_Up: false grip on the rings; pull to the chest with the elbows down, roll the shoulders forward over the rings with the elbows going back, press out of the dip; lower the same way
    activate(*MUP)
    return _ring_up([(0.0,0.01,-0.575,2,0.35,-1.0,-0.5),(0.20,0.07,-0.42,-6,0.55,-0.75,-0.9),(0.38,0.20,-0.14,-12,0.65,0.1,-1.0),(0.49,0.235,0.03,-4,0.55,0.6,-0.8),(0.57,0.17,0.18,12,0.42,1.0,-0.45),(0.65,0.04,0.258,23,0.32,1.0,-0.20),(0.74,-0.08,0.275,27,0.25,1.0,-0.05),(0.87,-0.05,0.45,14,0.18,1.0,-0.10),(1.0,-0.01,0.560,5,0.15,1.0,-0.15)],[(0.0,6,28),(0.40,16,30),(0.63,38,52),(0.80,20,38),(1.0,6,24)],False,2.09,tuple(OPT.get('mu_cam',((3.45,Y0-2.55,2.10),(0.0,Y0+0.0,1.76),30))),[(0.0,4),(0.42,6),(0.65,20),(0.77,37),(1.0,39)],[(0.0,0),(0.25,14),(0.42,55),(0.56,85),(0.70,128),(0.84,162),(1.0,176)])
@ex
def kipping_muscle_up():
    # Kipping_Muscle_Up: swing the legs back into an arch, swing them forward and up, pull the chest to the rings with the hips high, sit up over the rings and press out; drop back into the next swing
    activate(*MUP)
    return _ring_up([(0.0,0.02,-0.575,0,0.35,-1.0,-0.5),(0.10,-0.13,-0.560,9,0.35,-1.0,-0.5),(0.20,-0.08,-0.565,6,0.35,-1.0,-0.5),(0.29,0.16,-0.500,-22,0.45,-0.85,-0.8),(0.37,0.26,-0.240,-38,0.65,-0.1,-1.0),(0.425,0.24,0.02,-20,0.55,0.6,-0.8),(0.465,0.17,0.18,4,0.42,1.0,-0.45),(0.505,0.03,0.258,20,0.32,1.0,-0.20),(0.55,-0.07,0.275,26,0.25,1.0,-0.05),(0.63,-0.03,0.50,9,0.17,1.0,-0.12),(0.67,-0.01,0.560,5,0.15,1.0,-0.15),(0.73,-0.01,0.560,5,0.15,1.0,-0.15),(0.785,-0.07,0.27,24,0.25,1.0,-0.05),(0.820,0.04,0.258,18,0.32,1.0,-0.20),(0.852,0.17,0.18,4,0.42,1.0,-0.45),(0.884,0.24,0.01,-10,0.55,0.6,-0.8),(0.915,0.22,-0.19,-14,0.65,-0.1,-1.0),(0.955,0.07,-0.49,-5,0.40,-0.9,-0.6)],[(0.0,4,30),(0.10,-20,48),(0.18,-12,44),(0.28,52,26),(0.36,78,34),(0.44,66,50),(0.52,42,56),(0.63,14,34),(0.75,8,26),(0.84,22,36),(0.94,8,30)],True,2.09,tuple(OPT.get('mu_cam',((3.45,Y0-2.55,2.10),(0.0,Y0+0.05,1.76),29))),[(0.0,4),(0.42,6),(0.515,20),(0.58,37),(0.66,39),(0.74,39),(0.79,36),(0.83,20),(0.88,6)],[(0.0,0),(0.28,8),(0.39,45),(0.46,85),(0.52,125),(0.60,165),(0.67,176),(0.73,176),(0.78,150),(0.83,115),(0.87,80),(0.92,40),(0.97,3)])

def _rope3(name,P,r=0.0185,pitch=0.085):
    """three-strand twisted rope along the polyline P (list of Vectors, dense); returns the objects and a function that sets a new line"""
    ST=[_tube(name+str(k),r*0.56,ROPEM) for k in range(3)]
    def put(P,s0=0.0):
        Q=[Vector(P[0])]
        for a,b in zip(P,P[1:]):
            a,b=Vector(a),Vector(b); n=max(1,int((b-a).length/0.012)); Q+=[a.lerp(b,(i+1)/n) for i in range(n)]
        s=s0; L=[[] for _ in range(3)]; up=Vector((1,0,0))
        for i,q in enumerate(Q):
            d=(Q[min(i+1,len(Q)-1)]-Q[max(i-1,0)]).normalized(); up=(up-d*up.dot(d)).normalized(); v=d.cross(up); s+=(q-Q[i-1]).length if i else 0.0
            for k in range(3): a=2*math.pi*(s/pitch+k/3); L[k].append(q+(up*math.cos(a)+v*math.sin(a))*r*0.52)
        for k in range(3):
            cu=ST[k].data; cu.splines.clear(); sp=cu.splines.new('POLY'); sp.points.add(len(L[k])-1)
            for pt,c in zip(sp.points,L[k]): pt.co=(c.x,c.y,c.z,1.0)
    put(P); return put

@ex
def rope_climb():
    # Rope_Climb: hands high on the rope; draw the knees up and slide the feet along the rope, pinch it between the feet, stand up on the pinch while the arms pull, reach up hand over hand; the way back is the controlled descent
    OPT.setdefault('pronfix',1); OPT.setdefault('hinge',1); activate(('latissimus dorsi',),('biceps brachii','brachialis','brachioradialis','rhomboid','transverse part of&trapezius','teres major','scapular spinal part of deltoid','flexor carpi','flexor digitorum superficialis')); YR=Y0-0.235; D=0.42; F0=0.17; H0=F0+OPT.get('rc_h',1.70)
    _rope3('rcl',[Vector((0,YR,0.02)),Vector((0,YR,4.6))]); cyl('rcf',(0,YR,0.0),(0,YR,0.03),0.055,CAB)
    KP=[(0.0,0.0),(0.20,0.05),(0.34,0.10),(0.44,0.13),(0.70,D-0.02),(0.80,D),(1.0,D)]; KF=[(0.0,0.0),(0.06,0.0),(0.34,D),(1.0,D)]; OP=[(0.0,0.0),(0.05,0.0),(0.10,1.0),(0.30,1.0),(0.37,0.0),(1.0,0.0)]; KR=[(0.0,0.0),(0.68,0.0),(0.83,D),(1.0,D)]; KL=[(0.0,0.0),(0.84,0.0),(0.99,D),(1.0,D)]
    def pose(p):
        t=p; pz=_cr1(KP,t); fz=_cr1(KF,t); op=_cr1(OP,t); hr=_cr1(KR,t); hl=_cr1(KL,t); bend=(fz-pz)/D; reset(); ln=2+16*max(0.0,bend); rot('pelvis',R(ln),'X'); rot('neck',R(-12-0.6*ln),'X'); move('pelvis',(0,Y0+0.02+0.06*max(0.0,bend),F0+0.790+pz))
        for sgn,s in ((1,'L'),(-1,'R')): rot('clav'+s,R(-sgn*14),'Y')
        upd()
        for sgn,s in ((1,'L'),(-1,'R')): leg(s,sgn,(sgn*(0.060+0.055*op),YR+0.085,F0+fz+0.075),(sgn*(0.30+0.55*max(0.0,bend)),-1,0.35),(-sgn*0.10,-0.86,-0.50)); aim('toe'+s,(-sgn*0.10,-0.93,-0.30))
        upd(); g={}
        for sgn,s,h,off in ((1,'L',hl,OPT.get('rc_g',0.095)),(-1,'R',hr,0.0)):
            mv=_cr1([(0.0,0.0),(0.68,0.0),(0.755,1.0),(0.83,0.0),(1.0,0.0)],t) if s=='R' else _cr1([(0.0,0.0),(0.84,0.0),(0.915,1.0),(0.99,0.0),(1.0,0.0)],t)
            g[s]=arm(s,sgn,(sgn*(0.004+0.055*mv),YR+0.02*mv,H0+off+h),(sgn*0.75,0.25,-0.9),(-sgn,OPT.get('rc_p',-1.0),OPT.get('rc_q',0.0)),bar=(0,0,1),curl=CURL_RING,roll=OPT.get('rc_r',0.0))
        if OPT.get('gdbg'): print('RC %.3f'%t,[(s,round((PB['handL' if s=='L' else 'handR'].head-PB['upper'+s].head).length,3),round((PB['foot'+s].head-PB['thigh'+s].head).length,3)) for s in 'LR'])
        return dict(g=g)
    return dict(F=0.0,pose=pose,update=lambda st_,p:None,cam=tuple(OPT.get('rc_cam',((3.35,Y0-2.05,1.80),(0.0,Y0-0.06,1.32),29))))

@ex
def london_bridges():
    # London_Bridges: standing on a fixed bar with a climbing rope in the hands; keep the body straight, lean back and go down hand over hand until it is level with the floor, then climb back the same way
    OPT.setdefault('supmax',60); OPT.setdefault('pronfix',1); OPT.setdefault('hinge',1); activate(('latissimus dorsi',),('biceps brachii','brachialis','brachioradialis','rhomboid','transverse part of&trapezius','teres major','scapular spinal part of deltoid','flexor carpi','gluteus maximus'),through=ERECT); HB=0.92; YB=Y0-0.05
    cyl('lbar',(-1.02,YB,HB),(1.02,YB,HB),0.014,STEEL)
    for sx in (1,-1): box('lup',(sx*0.86,YB+0.052,0.50),(0.07,0.07,1.00),GRAPH); box('lft',(sx*0.86,YB,0.03),(0.09,1.05,0.06),GRAPH); cyl('lsl',(sx*0.95,YB,HB),(sx*1.10,YB,HB),0.026,STEEL); cyl('lpl',(sx*0.97,YB,HB),(sx*1.01,YB,HB),0.17,IRON); box('lst',(sx*0.86,YB-0.05,HB-0.035),(0.09,0.06,0.03),SLED)
    A=Vector((0,YB-OPT.get('lb_a',0.30),3.55)); put=_rope3('lbr',[A,A-Vector((0,0,1))]); N=6; PHM=OPT.get('lb_ph',74.0); C_={}
    def body(ph):
        reset(); rot('pelvis',R(-ph),'X'); rot('neck',R(0.20*ph),'X'); rot('head',R(0.10*ph),'X'); upd()
        for sgn,s in ((1,'L'),(-1,'R')): aim('thigh'+s,PB['thigh'+s].tail-PB['thigh'+s].head+Vector((sgn*0.035,0,0)))
        a=R(ph); f=Vector((0,-math.cos(a),math.sin(a))); d=Vector((0,-math.sin(a),-math.cos(a)))      # f = toward the toes, d = down the body
        for sgn,s in ((1,'L'),(-1,'R')): aim('foot'+s,Vector((sgn*0.05,0,0))+f*0.93+d*0.36); aim('toe'+s,Vector((sgn*0.05,0,0))+f)
        upd(); an=(PB['footL'].head+PB['footR'].head)/2; T=Vector((0,YB,HB))-d*(0.014+0.068)-f*0.075; P=PB['pelvis'].head.copy(); move('pelvis',P+Vector((0,T.y-an.y,T.z-an.z))); upd(); m=_shmid(); up=-d; return m,f,up
    def hold(ph): m,f,up=body(ph); return m+f*(0.36-0.05*ph/PHM)-up*OPT.get('lb_u',0.35)*(ph/PHM)
    def pose(p):
        if 'S' not in C_: C_['S']=[(i*PHM/16,(hold(i*PHM/16)-A).length) for i in range(17)]
        S_=C_['S']; s0,s1=S_[0][1],S_[-1][1]; d=(s1-s0)/N; v=smooth(p)*N; m=s0+d*v; i=max(j for j in range(16) if S_[j][1]<=m+1e-6) if m>S_[0][1] else 0; ph=S_[i][0]+(S_[i+1][0]-S_[i][0])*max(0.0,min(1.0,(m-S_[i][1])/(S_[i+1][1]-S_[i][1]))); C=hold(ph); u=(C-A).normalized(); g={}; hs={}
        for sgn,s,o in ((1,'L',0),(-1,'R',1)):
            k=0.0; lift=0.0
            for j in range(N):
                if j%2==o: w=max(0.0,min(1.0,(v-j-0.10)/0.80)); k+=2*smooth(w) if w<1 else 2; lift=max(lift,math.sin(math.pi*w)) if 0<w<1 else lift
            hs[s]=s0+d*(k+(-0.5 if o==0 else 0.5)); T3=tf('chest').to_3x3(); w_=A+u*hs[s]+Vector((sgn*(0.004+0.05*lift),0,0)); pl_=T3@Vector((sgn*OPT.get('lb_x',0.6),-0.35,-0.45-OPT.get('lb_z',0.4)*ph/PHM)); pn=T3@Vector((-sgn*0.35,0.85,0.1))
            for _ in range(2): g[s]=arm(s,sgn,w_,pl_,pn,bar=u,curl=CURL_RING); fd=(PB['hand'+s].head-PB['fore1'+s].head).normalized(); pn=(fd.cross(-u)*sgn).normalized()      # thumb side toward the anchor in every frame
        if OPT.get('gdbg'): print('LB %.3f ph %.1f'%(p,ph),{s:round(hs[s],2) for s in hs},[(s,round((PB['hand'+s].head-PB['upper'+s].head).length,3)) for s in 'LR'],'head z',round(PB['head'].tail.z,2))
        return dict(g=g,u=u,e=max(hs.values()),ph=ph)
    def update(st_,p):
        E=A+st_['u']*(st_['e']+0.06); q=smooth(max(0.0,min(1.0,(st_['ph']-3.0)/34.0))); r=0.0185; top=Vector((0.0,YB+0.004,HB+0.014+r)); V=Vector((E.x,E.y-0.004,top.z)); B=V.lerp(top,q); sag=0.10*q      # standing: the tail hangs in front of the bar; leaning back: it runs along the body and over the bar between the feet
        L=[A,E]+[E.lerp(B,k/8)+Vector((0,0,-sag*4*(k/8)*(1-k/8)*(0.35+0.65*q))) for k in range(1,9)]; F0=Vector((B.x,min(B.y,YB-0.014-r-0.004) if q>0.05 else B.y,B.z)); K=B.lerp(Vector((B.x,YB-0.014-r,HB)),q); L+=[K,Vector((K.x,K.y-0.01,HB-0.25)),Vector((K.x,K.y-0.02,0.10)),Vector((K.x+0.01,K.y-0.05,0.03)),Vector((K.x+0.05,K.y-0.10,0.02))]; use=sum((b-a).length for a,b in zip(L,L[1:])); lf=max(0.05,4.25-use); a0=L[-1]
        for k in range(1,15): g=k/14*lf; w=g/0.16; L.append(a0+Vector((0.16*math.sin(w)+0.05*g,-0.16*(1-math.cos(w))*0.9,0.0)) if False else a0+Vector((min(g,0.55),-0.05*math.sin(g*9.0),0.0)) if g<0.55 else a0+Vector((0.55+0.10*math.sin((g-0.55)/0.10),-0.10*(1-math.cos((g-0.55)/0.10)),0.0)))
        put(L)
    return dict(F=0.0,pose=pose,update=update,cam=tuple(OPT.get('lb_cam',((3.65,Y0-1.55,1.95),(0.0,Y0+0.42,1.52),27))))

@ex
def heavy_bag_thrust():
    # Heavy_Bag_Thrust: staggered stance beside a hanging bag, palm on it at chest height; turn the trunk and push the bag away as hard as possible, meet it on the way back and brake it with the same turn
    OPT.setdefault('pronfix',1); OPT.setdefault('hinge',1); activate(('pectoralis major&left','sternocostal head of pectoralis major left','clavicular head of pectoralis major left'),('triceps brachii&left','clavicular part of deltoid&left','serratus anterior&left','external oblique','internal oblique','rectus abdominis','gastrocnemius&left')); YP=Y0-0.42; ZP=2.90; RB_=0.175; BAGM=mat('bagm',(0.10,0.10,0.11),0.55); BGR=mat('bagr',(0.45,0.03,0.025),0.5)
    e=group('bag'); attach(cyl('bgb',(0,0,-2.10),(0,0,-1.10),RB_,BAGM),e); attach(cyl('bgt',(0,0,-1.24),(0,0,-1.16),RB_+0.002,BGR),e); attach(cyl('bgl',(0,0,-2.04),(0,0,-1.96),RB_+0.002,BGR),e); attach(cyl('bgq',(0,0,-0.90),(0,0,0),0.008,STEEL),e)
    for i in range(4): a=math.pi*(0.25+0.5*i); attach(cyl('bgc',(RB_*0.92*math.cos(a),RB_*0.92*math.sin(a),-1.10),(0,0,-0.88),0.007,STEEL),e)
    cyl('bgm',(0,YP,ZP),(0,YP,ZP+0.12),0.05,GRAPH); e.location=(0,YP,ZP)
    TH=[(0.0,0.0),(0.13,-2.0),(0.19,2.5),(0.26,16.5),(0.33,30.0),(0.41,36.0),(0.49,30.0),(0.56,16.5),(0.63,4.0),(0.72,-1.8),(0.84,0.0)]; TW=[(0.0,-14),(0.13,-24),(0.27,26),(0.41,20),(0.54,22),(0.72,-20),(0.86,-14)]; SHF=[(0.0,0.0),(0.13,0.055),(0.27,-0.165),(0.42,-0.115),(0.54,-0.155),(0.72,0.045),(0.86,0.0)]; LC=1.58
    def pt(th,l=LC): a=R(th); return Vector((0.055,YP+RB_*0.94*math.cos(a)-l*math.sin(a),ZP-l*math.cos(a)-RB_*0.94*math.sin(a))),Vector((0,math.cos(a),-math.sin(a)))
    def pose(p):
        t=p%1.0; th=_wrapk(TH,t); tw=_wrapk(TW,t); sy=_wrapk(SHF,t); dr=max(0.0,-sy/0.165); reset(); rot('pelvis',R(8+6*dr),'X'); move('pelvis',(0,Y0+0.16+sy,0.752)); rot('pelvis',R(-0.35*tw),'Z')
        for b in ('spine1','spine2','spine3','chest'): rot(b,R(-0.65*tw/4),(PB[b].tail-PB[b].head).normalized())
        rot('neck',R(0.8*tw),'Z'); rot('neck',R(-6),'X'); upd(); hl=dr*24
        leg('R',-1,(-0.15,Y0-0.15,0.071),(-0.25,-1,0.1),(-0.10,-0.93,-0.36)); _ball_leg('L',1,(0.17,Y0+0.36,BZ0+0.002),-10-hl,x_out=0.30,pole=(0.4,-1,0.1),toe=(0.30,-1,0))
        upd(); air=smooth(max(0.0,min(1.0,(th-10)/26.0))); ct=th if th<10 else 10+7.0*(1-math.exp(-(th-10)/7.0)); C,n=pt(ct); C=C+Vector((0,0.05*air,0.0)); W=C+n*0.05+Vector((0,0,-0.07)); _flat_palm('L',1,W,Vector((0.12,-0.10,1)).normalized(),-n,lambda v:(v-C).dot(n)-0.004,(0.75,0.6,-0.75),(0,-1,0.35),bar=(1,0,0))
        sh=PB['upperR'].head.copy(); k=(tw+24)/50; arm('R',-1,sh+Vector((-0.05-0.05*k,-0.30+0.20*k,-0.20-0.06*k)),(-0.55,0.9,-0.8),(1,0,0),grab=False)
        if OPT.get('gdbg'): print('HB %.3f th %.1f'%(t,th),'arm',round((PB['handL'].head-PB['upperL'].head).length,3),[(s,round((PB['foot'+s].head-PB['thigh'+s].head).length,3)) for s in 'LR'])
        return dict(th=th)
    return dict(F=0.0,pose=pose,update=lambda st_,p:setattr(e,'rotation_euler',(-R(st_['th']),0,0)),cam=tuple(OPT.get('hb_cam',((3.45,Y0-1.75,1.55),(0.0,Y0-0.38,1.14),33))))

@ex
def single_cone_sprint_drill():
    # Single-Cone_Sprint_Drill: circle one cone with the quickest possible steps, knees up, arms blocking as in a sprint; one trip round the cone per loop
    OPT.setdefault('hinge',1); activate(('rectus femoris','vastus'),('gluteus maximus','long head of biceps femoris','semitendinosus','semimembranosus','gastrocnemius','soleus','iliacus','psoas')); RC_=0.52; N=6; cn=_cone(0.20); CP=Vector((0,Y0,0)); cn.location=CP; W=2*math.pi; ST_=0.46; X=0.085
    cy=Vector((RC_,Y0,0))      # the cone seen from the runner's own frame: on the left
    def pose(p):
        rig.matrix_world=Matrix.Identity(4); t=p%1.0; bt=t*N; reset(); c2=math.cos(4*math.pi*bt); w=math.cos(2*math.pi*bt); rot('pelvis',R(9),'X'); rot('pelvis',R(5),'Y'); move('pelvis',(0.0,Y0+0.01,0.805-0.012*c2)); rot('pelvis',R(-5*w),'Z'); rot('spine2',R(6*w),'Z'); rot('neck',R(-7),'X'); rot('neck',R(10),'Z'); upd()
        for sgn,s,ph in ((1,'L',0.0),(-1,'R',0.5)):
            u=(bt+ph)%1.0; half=W/N*ST_/2; q0=Vector((sgn*X+0.01,Y0-0.145,0))
            def st(v): return cy+Matrix.Rotation(-half*(2*v-1),3,'Z')@(q0-cy)
            if u<ST_: v=u/ST_; q=st(v); z=0.0; f=-6-30*smooth(max(0.0,(v-0.62)/0.38)); yw=-half*(2*v-1)
            else: v=(u-ST_)/(1-ST_); a,b=st(1.0),st(0.0); q=a.lerp(b,smooth(v))+Vector((0,-0.10*math.sin(math.pi*v)**1.5,0)); z=0.30*math.sin(math.pi*v)**1.15; f=-36*(1-smooth(min(1.0,v/0.45)))-6-14*math.sin(math.pi*v); yw=half*(2*smooth(v)-1)
            an=-R(f); own=Matrix.Rotation(yw,3,'Z')@Vector((sgn*0.05,-math.cos(an),-math.sin(an))); _ball_leg(s,sgn,(q.x,q.y,BZ0+0.003+z),f,x_out=0.06,pole=(0.12,-1,0.3),toe=tuple(own.lerp(Matrix.Rotation(yw,3,'Z')@Vector((sgn*0.05,-1,0)),0.9 if u<ST_ else 0.35)))
        upd()
        for sgn,s in ((1,'L'),(-1,'R')): _swing_arm(s,sgn,8-sgn*42*math.cos(2*math.pi*(bt-0.23)),86,inw=0.02,out=0.24)
        if OPT.get('gdbg'): print('SC %.3f'%t,[(s,round((PB['foot'+s].head-PB['thigh'+s].head).length,3),round(PB['shin'+s].head.z,2)) for s in 'LR'])
        rig.matrix_world=Matrix.Translation(CP)@Matrix.Rotation(W*t,4,'Z')@Matrix.Translation(-cy); return {}
    return dict(F=0.0,pose=pose,update=lambda st_,p:None,cam=tuple(OPT.get('sc_cam',((2.55,Y0-2.75,1.65),(0.0,Y0,0.90),32))))
