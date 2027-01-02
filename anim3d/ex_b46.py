# ======================= batch 47 (2026-12-21)
def _neck_path(off=0.012):
    """rest-pose points of a band lying on the skin: from the front of the left shoulder over the trapezius close to the neck, across the
    base of the neck behind, and down the right side. On the shoulders it rests on the highest skin point, behind the neck on the rearmost"""
    import numpy as np
    o=bpy.data.objects['Body']; V=np.empty(len(o.data.vertices)*3,dtype=np.float32); o.data.vertices.foreach_get('co',V); V=V.reshape(-1,3); V=V[(np.abs(V[:,0])<0.16)&(V[:,2]>1.25)&(V[:,2]<1.60)]
    def top(x,y): q=V[(np.abs(V[:,0]-x)<0.009)&(np.abs(V[:,1]-y)<0.009)&(V[:,2]<OPT.get('nb_cap',1.452))]; return float(q[:,2].max())
    zb=OPT.get('nb_zb',1.432)
    def back(x): q=V[(np.abs(V[:,0]-x)<0.010)&(np.abs(V[:,2]-zb)<0.010)]; return float(q[:,1].max())
    H=[]
    for x,y in ((0.118,-0.150),(0.112,-0.125),(0.106,-0.100),(0.100,-0.075),(0.094,-0.050),(0.086,-0.028)): H.append(Vector((x,y,(top(x,y)+top(-x,y))/2+off)))
    B=[Vector((x,(back(x)+back(-x))/2+off,zb+0.004)) for x in (0.050,0.025)]; mid=Vector((0,back(0.0)+off,zb+0.004)); L=H+B
    L=[L[0]]+[(L[i-1]+L[i]*2+L[i+1])/4 for i in range(1,len(L)-1)]+[L[-1]]
    if OPT.get('nbdbg'): print('NB',[tuple(round(v,3) for v in q) for q in L+[mid]])
    return L+[mid]+[Vector((-q.x,q.y,q.z)) for q in reversed(L)]

def _set_tube(o,P,closed=False,rnd=0.03):
    """polyline P with its corners rounded over rnd metres"""
    P=[Vector(q) for q in P]; n=len(P); Q=[]
    for i,q in enumerate(P):
        if not closed and i in (0,n-1): Q.append(q); continue
        a,b=P[i-1]-q,P[(i+1)%n]-q; ra=min(rnd,a.length*0.45); rb=min(rnd,b.length*0.45); A=q+a.normalized()*ra; B=q+b.normalized()*rb
        for k in range(5): t=k/4; Q.append(A*(1-t)**2+q*2*t*(1-t)+B*t*t)
    cu=o.data
    if len(cu.splines)!=1 or len(cu.splines[0].points)!=len(Q): cu.splines.clear(); sp=cu.splines.new('POLY'); sp.points.add(len(Q)-1); sp.use_cyclic_u=closed
    for pt,q in zip(cu.splines[0].points,Q): pt.co=(q.x,q.y,q.z,1.0)
    cu.update_tag()

def _tube(name,r,m):
    """soft tube along a smooth line; the points are set every frame with _set_tube"""
    cu=bpy.data.curves.new(name,'CURVE'); cu.dimensions='3D'; cu.bevel_depth=r; cu.bevel_resolution=4; cu.use_fill_caps=True; o=bpy.data.objects.new(name,cu); bpy.context.scene.collection.objects.link(o); cu.materials.append(m); return o

def _head_strap(name,c,n,m,width=0.026,arc=None,off=0.004):
    """strap fitted to the head: the outline of the head (skin and hair, rest pose) in the plane through c with normal n, swept to a flat
    band; arc = (from, to) degrees keeps a part of the loop (0 = forward, 90 = up or left). The mesh is in rest coordinates: set matrix_world = tf('head')"""
    n=Vector(n).normalized(); a0=Vector((0,-1,0)); a0=(a0-a0.dot(n)*n).normalized() if abs(n.y)<0.9 else Vector((1,0,0)); a1=n.cross(a0)
    NB=48; rb=[0.0]*NB; import numpy as np
    o=bpy.data.objects['Body']; V_=np.empty(len(o.data.vertices)*3,dtype=np.float32); o.data.vertices.foreach_get('co',V_); V_=V_.reshape(-1,3)@np.array(o.matrix_world.to_3x3()).T.astype(np.float32)+np.array(o.matrix_world.translation,dtype=np.float32)      # skin and hair of the rest pose
    V_=V_[(V_[:,2]>1.57)&(np.abs(V_[:,0])<0.12)]; D_=V_-np.array(c,dtype=np.float32); D_=D_[np.abs(D_@np.array(n))<0.012]
    for x,y in zip(D_@np.array(a0),D_@np.array(a1)): k=int((math.degrees(math.atan2(y,x))%360)/360*NB)%NB; rb[k]=max(rb[k],math.hypot(x,y))
    if OPT.get('hsdbg'): print('HS',name,len(D_),tuple(round(v,3) for v in c),[round(r,3) for r in rb[::4]])
    P2=[(rb[k]*math.cos(2*math.pi*(k+0.5)/NB),rb[k]*math.sin(2*math.pi*(k+0.5)/NB)) for k in range(NB) if rb[k]>0]
    P2=sorted(set(P2)); cr=lambda o,a,b:(a[0]-o[0])*(b[1]-o[1])-(a[1]-o[1])*(b[0]-o[0])      # convex outline: a taut strap bridges the hollows
    lo=[];up=[]
    for q in P2:
        while len(lo)>1 and cr(lo[-2],lo[-1],q)<=0: lo.pop()
        lo.append(q)
    for q in reversed(P2):
        while len(up)>1 and cr(up[-2],up[-1],q)<=0: up.pop()
        up.append(q)
    H_=lo[:-1]+up[:-1]
    def rad(t):
        dx,dy=math.cos(t),math.sin(t)
        for i in range(len(H_)):
            (x1,y1),(x2,y2)=H_[i],H_[(i+1)%len(H_)]; ex,ey=x2-x1,y2-y1; dt=dx*ey-dy*ex
            if abs(dt)<1e-9: continue
            r=(x1*ey-y1*ex)/dt; w=(x1*dy-y1*dx)/dt
            if r>0 and -1e-6<=w<=1+1e-6: return r
        return 0.1
    t0,t1=arc or (0,360); M=72; ring=[]
    for i in range(M+(1 if arc else 0)):
        t=math.radians(t0+(t1-t0)*i/M); e=a0*math.cos(t)+a1*math.sin(t); r=rad(t); ring.append((c+e*(r+off),e))
    vs=[];fs=[]
    for q,e in ring: vs+=[q-n*width/2,q+n*width/2,q+n*width/2+e*0.004,q-n*width/2+e*0.004]
    L=len(ring)
    for i in range(L-1 if arc else L):
        j=(i+1)%L
        for k in range(4): fs.append((4*i+k,4*i+(k+1)%4,4*j+(k+1)%4,4*j+k))
    me=bpy.data.meshes.new(name); me.from_pydata([tuple(v) for v in vs],[],fs); me.update(); ob=bpy.data.objects.new(name,me); bpy.context.scene.collection.objects.link(ob); me.materials.append(m)
    ob['pts']=[c_ for q,e in ring for c_ in q]; return ob

def _collar_grip(sgn,s,Tc,R3,sp):
    """fist holding a band like a rucksack strap in front of the shoulder: everything is fixed to the chest, so the arm never moves on the body"""
    w=Tc@Vector((sgn*OPT.get('cg_x',0.155),-OPT.get('cg_y',0.235),OPT.get('cg_z',1.32)))
    return w,arm(s,sgn,w,R3@Vector((sgn*1.0,0.15,-0.75)),R3@Vector((0,1,0)),bar=tuple(R3@Vector((0,0.25,1.0))),sq=0.03,tw=R(OPT['cg_tw']) if 'cg_tw' in OPT else None)

def _heel_leg(s,sgn,ank0,pole,foot,a):
    """standing leg with the heel lifted by the angle a: the foot turns about its ball, which never leaves its place on the floor"""
    leg(s,sgn,ank0,pole,foot); upd()
    if a<1e-4: return
    td=(PB['toe'+s].tail-PB['toe'+s].head).normalized(); fd=Vector(foot).normalized(); lf=PB['foot'+s].bone.length; ball=Vector(ank0)+fd*lf
    ax=fd.cross(Vector((0,0,1))).normalized(); f2=Matrix.Rotation(-a,3,ax)@fd; leg(s,sgn,ball-f2*lf,pole,f2); aim('toe'+s,td)

def _ball_hands(c,BR,N,F,pole,tw=None):
    """both open palms on a ball at c: N[s] = outward direction of the contact point, F[s] = where the fingers point, pole[s] = elbow side"""
    for sgn,s in ((1,'L'),(-1,'R')):
        n=N[s].normalized(); f=(F[s]-F[s].dot(n)*n).normalized(); W=c+n*(BR+0.03)-f*0.06
        for _ in range(7):
            arm(s,sgn,W,pole[s],-n,curl=FLAT,grab=False,bar=f.cross(n),tw=tw); _orient(s,f,-n)
            q=PB['hand'+s].head.lerp(PB['hand'+s].tail,0.75)-n*0.016; e_=c+n*BR-q
            if e_.length<0.0015: break
            W=W+e_
        cup_ball(s,c,BR)

def _orient(s,hd,pn):
    """hand along hd, palm facing pn"""
    aim('hand'+s,hd); upd(); ka_,u_,w_=hand_frame(s); bd=(PB['hand'+s].tail-PB['hand'+s].head).normalized(); pn=Vector(pn)
    w2=(w_-w_.dot(bd)*bd).normalized(); wp=(pn-pn.dot(bd)*bd).normalized(); rot('hand'+s,math.atan2(bd.dot(w2.cross(wp)),w2.dot(wp)),bd); upd()

@ex
def physioball_hip_bridge():
    # Physioball_Hip_Bridge: upper back on an exercise ball, hips unsupported, feet flat on the floor about hip width; drive the hips up with the
    # glutes and hamstrings into a bridge (torso level), pause, lower back down
    activate(('gluteus maximus',),('long head of biceps femoris','semitendinosus','semimembranosus','gluteus medius','longissimus'),through=ERECT)
    RB_=0.275; bl=_fitball(RB_); YH=Y0+0.25; S=Vector((0,YH+0.30,2*RB_+OPT.get('pb_sz',0.13))); C_={}
    def pose(p):
        e=smooth(p); t_=OPT.get('pb_t0',34)+(OPT.get('pb_t1',2)-OPT.get('pb_t0',34))*e      # torso up from the hips to the shoulders (deg): hips low -> level bridge
        supine(0.5,YH,t_); upd(); P=PB['pelvis'].head.copy(); move('pelvis',P+(S-_shmid())); upd(); rot('neck',R(10-6*e),'X')
        for sgn,s in ((1,'L'),(-1,'R')): leg(s,sgn,(sgn*0.17,S.y-OPT.get('pb_fy',0.93),0.081),(sgn*0.25,-0.3,1.0),(sgn*0.08,-0.93,-0.36))      # feet flat, shins vertical at the top
        _cross_arms()
        if 'B' not in C_: C_['B']=Vector((0,S.y-OPT.get('pb_by',-0.03),RB_))      # ball under the shoulder blades
        return {}
    def update(st_,p): bl.location=C_['B']
    return dict(F=0.0,pose=pose,update=update,cam=tuple(OPT.get('pb_cam',((2.45,Y0-1.20,1.30),(0.0,Y0+0.20,0.50),42))))

@ex
def weighted_ball_hyperextension():
    # Weighted_Ball_Hyperextension: lying face down over an exercise ball, torso on the ball and level with the floor, balls of the feet on the
    # floor, a plate held under the chin; lower the torso over the ball, then raise it by extending at the waist and lower back, hold, lower
    OPT.setdefault('pronfix',1)
    activate(('longissimus thoracis','iliocostalis lumborum','multifidus lumborum'),('gluteus maximus','long head of biceps femoris','semitendinosus','spinalis thoracis'))
    RB_=0.275; bl=_fitball(RB_); YH=Y0+0.05; HP=Vector((0,YH,2*RB_+OPT.get('wh_hz',0.15))); PR=0.14
    pl=cyl('whpl',(0,0,0),(0,0,0.03),PR,IRON); hb=cyl('whhb',(0,0,0),(0,0,0.034),0.04,BOLT); C_={}
    def pose(p):
        e=smooth(p); a=R(OPT.get('wh_lo',-16)+(OPT.get('wh_hi',12)-OPT.get('wh_lo',-16))*e)      # torso angle to the horizontal (negative: head down over the ball)
        reset(); rot('pelvis',R(90)-a,'X'); upd(); Hm=(PB['thighL'].head+PB['thighR'].head)/2; P=PB['pelvis'].head.copy(); move('pelvis',P+(HP-Hm)); upd()
        rot('neck',R(-10-10*e),'X')
        for sgn,s in ((1,'L'),(-1,'R')):
            hip=PB['thigh'+s].head.copy(); leg(s,sgn,(sgn*0.13,hip.y+OPT.get('wh_ay',0.55),0.178),(sgn*0.05,0.1,-1.0),(sgn*0.03,0.35,-0.94)); aim('toe'+s,(0,1,0.12))      # legs straight back, on the balls of the feet
        Tc=tf('chest'); R3=Tc.to_3x3(); fw=(R3@Vector((0,-1,0))).normalized(); up=(R3@Vector((0,0,1))).normalized(); xs=(R3@Vector((1,0,0))).normalized()
        c=Tc@Vector((0,-OPT.get('wh_pf',0.26),OPT.get('wh_pz',1.30))); g={}      # plate held flat against the upper chest under the chin
        for sgn,s in ((1,'L'),(-1,'R')): g[s]=arm(s,sgn,c+xs*sgn*(PR+0.004),R3@Vector((sgn*0.8,0.3,-0.6)),-xs*sgn,bar=tuple(up),sq=0.03)      # fists on the rim at the sides
        if 'B' not in C_: C_['B']=Vector((0,HP.y-OPT.get('wh_by',0.11),RB_))      # ball under the hips and stomach
        return dict(c=c,fw=fw,g=g)
    def update(st_,p):
        bl.location=C_['B']; c,fw=st_['c'],st_['fw']; setcyl(pl,c-fw*0.015,c+fw*0.015); setcyl(hb,c-fw*0.017,c+fw*0.017)
    return dict(F=0.0,pose=pose,update=update,cam=tuple(OPT.get('wh_cam',((2.45,Y0-1.45,1.25),(0.0,Y0+0.10,0.55),42))))

@ex
def floor_glute_ham_raise():
    # Floor_Glute-Ham_Raise: kneeling upright on a pad with the ankles held down (a roller here instead of a partner), thighs and torso in a
    # line; lower forward by straightening the knees without bending at the hips, catch yourself with the hands as you reach the floor, push
    # back up and pull with the hamstrings to the start
    OPT.setdefault('pronfix',1)
    activate(('long head of biceps femoris','semitendinosus','semimembranosus'),('gluteus maximus','medial head of gastrocnemius','lateral head of gastrocnemius'))
    YK=Y0+0.15; box('gpad',(0,YK+0.25,0.025),(0.50,0.80,0.05),PAD); C_={}; TH=OPT.get('gh_th',70)
    rol=cyl('ghroll',(0,0,0),(0,0,0.1),0.045,PAD); posts=[beam('ghpost',(0,0,0),(0,0,1),0.04,STEEL) for _ in (0,1)]
    def body(e):
        th=R(TH*e); reset(); rot('pelvis',th,'X'); rot('neck',R(-6-14*e),'X'); d=Vector((0,math.sin(th),-math.cos(th)))
        for sgn,s in ((1,'L'),(-1,'R')): aim('thigh'+s,d); aim('shin'+s,(0,1,-0.03)); aim('foot'+s,(0,0.97,-0.22)); aim('toe'+s,(0,1,-0.03))
        upd(); km=(PB['shinL'].head+PB['shinR'].head)/2; P=PB['pelvis'].head.copy(); move('pelvis',P+(Vector((0,YK,0.105))-km)); upd()
    def pose(p):
        e=smooth(p)
        if 'FY' not in C_: body(1.0); C_['FY']=PB['upperL'].head.y+OPT.get('gh_fy',0.03)      # one fixed spot on the floor for the palms
        body(e); Tc=tf('chest'); KT=OPT.get('gh_kt',0.80); k=smooth(max(0.0,min(1.0,(e-0.15)/(KT-0.15))))      # palms already face down and reach the floor at KT; from there they stay put and the elbows bend
        for sgn,s in ((1,'L'),(-1,'R')):
            rdy=Tc@Vector((sgn*0.22,-0.36,1.22)); fl=Vector((sgn*0.26,C_['FY'],0.06)); w=rdy.lerp(fl,k)
            arm(s,sgn,w,(sgn*1.0,0.6,0.1),Vector((0,-0.6,-0.8)).lerp(Vector((0,-0.1,-1)),k).normalized(),grab=False,curl=FLAT,tw=R(OPT.get('gh_tw',165)))
            _orient(s,Vector((sgn*0.05,-0.75,0.65)).lerp(Vector((sgn*0.05,-1,-0.05)),k).normalized(),Vector((0,-0.65,-0.75)).lerp(Vector((0,-0.05,-1)),k).normalized())
        if 'R' not in C_: an=(PB['shinL'].tail+PB['shinR'].tail)/2; C_['R']=Vector((0,an.y-0.02,an.z+0.075))      # roller over the backs of the ankles
        return {}
    def update(st_,p):
        c=C_['R']; setcyl(rol,c+Vector((-0.24,0,0)),c+Vector((0.24,0,0)))
        for sx,b in zip((1,-1),posts): setbeam(b,c+Vector((sx*0.285,0,0)),Vector((sx*0.285,c.y,0.0)))
    return dict(F=0.0,pose=pose,update=update,cam=tuple(OPT.get('gh_cam',((2.55,Y0-1.35,1.25),(0.0,Y0-0.12,0.60),38))))

def _plate_neck(face_up):
    """lying on a flat bench with the head and neck off its end, a plate pressed to the forehead (face up) or the back of the head (face down)
    by both open palms on its outer face, elbows out; the neck lowers the head and raises it back, the hands only follow"""
    OPT.setdefault('pronfix',1)
    if face_up: activate(('sternocleidomastoid',),('longus colli','scalene','rectus abdominis'))
    else: activate(('splenius capitis','semispinalis capitis'),('descending part of&trapezius','splenius cervicis','levator scapulae'))
    BT=0.44; YH=Y0+0.10; flat_bench(YH-0.58 if face_up else YH+0.58,BT,L=1.10); PR=OPT.get('np_r',0.135)
    pl=cyl('npl',(0,0,0),(0,0,0.025),PR,IRON); hb=cyl('nphb',(0,0,0),(0,0,0.027),0.028,BOLT)
    def pose(p):
        e=smooth(p)
        if face_up:
            supine(BT+0.122,None); P=PB['pelvis'].head.copy(); sm=_shmid(); move('pelvis',P+Vector((0,YH-0.02-sm.y,0)))
            for sgn,s in ((1,'L'),(-1,'R')): hip=PB['thigh'+s].head.copy(); leg(s,sgn,(sgn*0.12,hip.y-0.82,BT+0.075),(0,0,1),(sgn*0.03,-0.30,0.95))
            nk=R(OPT.get('nu_lo',-30)+(OPT.get('nu_hi',30)-OPT.get('nu_lo',-30))*e)
        else:
            reset(); rot('pelvis',R(90),'X'); move('pelvis',(0,YH+0.55,BT+0.115)); upd(); sm=_shmid(); P=PB['pelvis'].head.copy(); move('pelvis',P+Vector((0,YH+0.02-sm.y,0)))
            for sgn,s in ((1,'L'),(-1,'R')): hip=PB['thigh'+s].head.copy(); leg(s,sgn,(sgn*0.10,hip.y+0.80,BT+0.06),(0,0,-1),(0,0.95,-0.30))
            nk=R(OPT.get('nd_lo',36)+(OPT.get('nd_hi',-26)-OPT.get('nd_lo',36))*e)
        rot('neck',nk*0.55,'X'); rot('head',nk*0.45,'X')
        Th=tf('head'); R3=Th.to_3x3(); H0=_rest('head'); H1=_rest('head','tail'); M=(H0+H1)/2
        nrm=(R3@(Vector((0,-1,0.15)) if face_up else Vector((0,1,-0.1)))).normalized()
        c=Th@(M+(Vector((0,-OPT.get('np_f',0.135),0.035)) if face_up else Vector((0,OPT.get('np_b',0.148),-0.01))))
        xs=(R3@Vector((1,0,0))).normalized(); zc=(R3@Vector((0,0,1))).normalized(); zc=(zc-zc.dot(nrm)*nrm).normalized()
        for sgn,s in ((1,'L'),(-1,'R')):
            hd=(zc*OPT.get('np_u',0.55)-xs*sgn*0.85).normalized(); cp=c+xs*sgn*0.062-zc*0.01      # palm centre on the plate, fingers across it toward the crown
            _flat_palm(s,sgn,cp-hd*0.06+nrm*0.035,hd,-nrm,lambda q:(q-c).dot(nrm)-0.0125-0.018,tuple(R3@(Vector((sgn*1.0,-0.2,-0.5)) if face_up else Vector((sgn*1.0,0.1,-0.3)))),tuple(-nrm),bar=tuple(hd.cross(nrm)))
        return dict(c=c,n=nrm)
    def update(st_,p):
        c,n=st_['c'],st_['n']; setcyl(pl,c-n*0.0125,c+n*0.0125); setcyl(hb,c-n*0.0135,c+n*0.0135)
    return dict(F=0.0,pose=pose,update=update,cam=tuple(OPT.get('np_cam',((1.85,Y0-1.10,1.35),(0.0,Y0+0.10,0.58),42))))

@ex
def lying_face_up_plate_neck():
    # Lying_Face_Up_Plate_Neck_Resistance: face up on a flat bench with the shoulders just past its end so the head and neck are free, a plate
    # held on the forehead; lower the head back in a half circle, then raise it until the chin nears the chest
    return _plate_neck(True)

@ex
def lying_face_down_plate_neck():
    # Lying_Face_Down_Plate_Neck_Resistance: face down on a flat bench with the shoulders just past its end, a plate held on the back of the
    # head; lower the head (as if nodding yes), then raise it back up as high as is comfortable
    return _plate_neck(False)

@ex
def side_to_side_chins():
    # Side_To_Side_Chins: wide overhand grip on a pull-up bar, torso leaning back about 30 deg with the chest out; pull up toward the left hand
    # until the bar nearly touches the upper chest, lower, then pull up toward the right hand (cycle: left 0..0.5, right 0.5..1)
    OPT.setdefault('pronfix',1)
    BZ=2.30; _pullbar(BZ); GX=OPT.get('sc_gx',0.36)
    activate(('latissimus dorsi','teres major','rhomboid'),('biceps brachii','brachialis','ascending part of&trapezius','scapular spinal part of deltoid','brachioradialis'))
    def legs():
        for sgn,s in ((1,'L'),(-1,'R')): aim('thigh'+s,(sgn*0.03,-0.30,-1)); aim('shin'+s,(0,0.30,-1)); aim('foot'+s,(0,-0.45,-0.9))
    def pose(p):
        t=p%1.0; side=1 if t<0.5 else -1; q=(t%0.5)/0.5; k=(1-math.cos(2*math.pi*q))/2; HG_=OPT.get('sc_hang',0.50)
        def at(pz):
            reset(); move('pelvis',(side*OPT.get('sc_dx',0.10)*k,Y0+0.0,pz)); rot('pelvis',R(-OPT.get('sc_lean',22)),'X')
            rot('pelvis',R(side*OPT.get('sc_roll',9)*k),(0,1,0)); rot('spine3',R(-6),'X'); rot('neck',R(14),'X'); legs(); return _shmid().z
        _bisect(at,0.6,2.0,BZ-HG_+(HG_-OPT.get('sc_top',0.15))*k); upd(); sm=_shmid(); P=PB['pelvis'].head.copy()
        move('pelvis',P+Vector((side*OPT.get('sc_dx',0.10)*k-sm.x,Y0-0.02+OPT.get('sc_y',0.10)+0.03*k-sm.y,0))); legs(); g={}      # shoulders placed under the bar: both hands always reach it
        for sgn,s in ((1,'L'),(-1,'R')):
            rot('clav'+s,R(-sgn*(16-12*k)),'Y')
            g[s]=arm(s,sgn,(sgn*GX,Y0-0.02,BZ),(sgn*1.0,0.3,-0.5),(0,-1,0),bar=(1,0,0))
        return dict(g=g)
    return dict(F=0.0,pose=pose,update=lambda st_,p:None,cam=tuple(OPT.get('sc_cam',((2.75,Y0-2.55,1.60),(0.0,Y0,1.45),36))))

@ex
def band_good_morning():
    # Band_Good_Morning: standing on one end of a long band with the feet a little apart, hinge forward and loop the other end behind the
    # neck; keeping the legs nearly straight and the back flat, extend the hips to stand almost upright, then hinge back down
    OPT.setdefault('pronfix',1)
    activate(('long head of biceps femoris','semitendinosus','semimembranosus','gluteus maximus'),('adductor magnus','longissimus','iliocostalis','multifidus'),through=ERECT)
    tb=_tube('bgm',OPT.get('nb_r',0.009),BANDM); NP=_neck_path()
    def pose(p):
        e=1.0-smooth(p); reset(); pz=0.83-0.05*e; py=Y0+0.02+0.17*e
        rot('pelvis',R(4+66*e),'X'); move('pelvis',(0,py,pz)); rot('neck',R(-8-6*e),'X')
        for sgn,s in ((1,'L'),(-1,'R')): leg(s,sgn,(sgn*0.13,Y0-0.03,0.074),(sgn*0.2,-1,0.05),(sgn*0.12,-0.93,-0.36))
        Tc=tf('chest'); R3=Tc.to_3x3(); g={}; fi={}
        nk={sgn:Tc@Vector((sgn*0.075,0.065,1.47)) for sgn in (1,-1)}; sp={sgn:Tc@Vector((sgn*0.13,-0.03,1.515)) for sgn in (1,-1)}
        ft={sgn:Vector((sgn*0.07,Y0-0.13,0.012)) for sgn in (1,-1)}
        for sgn,s in ((1,'L'),(-1,'R')): fi[sgn],g[s]=_collar_grip(sgn,s,Tc,R3,sp[sgn])
        return dict(g=g,ft=ft,fi=fi,Tc=Tc.copy())
    def update(st_,p):
        en,fi,Tc=st_['ft'],st_['fi'],st_['Tc']; nk=[Tc@q for q in NP]      # one continuous band: anchor -> left fist -> over the shoulder, round the back of the neck -> right fist -> anchor
        _set_tube(tb,[en[1],fi[1]]+nk+[fi[-1],en[-1]],closed=True)
    return dict(F=0.0,pose=pose,update=update,cam=tuple(OPT.get('bg_cam',((2.75,Y0-1.65,1.40),(0.0,Y0+0.10,0.90),38))))

@ex
def suspended_reverse_crunch():
    # Suspended_Reverse_Crunch: suspension straps with the handles about a foot off the floor; push-up plank facing away from the anchor with the
    # feet in the handles, body straight; draw the knees in to the torso, tilting the pelvis and rounding the spine, return to the plank
    OPT.setdefault('pronfix',1); floor_mat(Y0+0.10)
    activate(('rectus abdominis','iliacus','psoas'),('external oblique','rectus femoris','serratus anterior','triceps brachii'))
    S=Vector((0,Y0-OPT.get('sr_sy',0.30),OPT.get('sr_sz',0.535))); AZ=OPT.get('sr_az',0.36); C_={}; H={s:_trx_handle('srh'+s) for s in 'LR'}
    def pose(p):
        e=smooth(p); ph=R(OPT.get('sr_p0',-2)+(OPT.get('sr_p1',-36)-OPT.get('sr_p0',-2))*e)
        u=Vector((0,-math.cos(ph),math.sin(ph)))      # hips -> shoulders (ph < 0: hips higher)
        reset(); rot('pelvis',math.atan2(-u.y,u.z),'X'); rot('spine2',R(8*e),'X'); rot('spine3',R(6*e),'X'); rot('neck',R(-14),'X'); rot('head',R(-6),'X'); upd(); P=PB['pelvis'].head.copy(); move('pelvis',P+(S-_shmid())); upd()
        hip=(PB['thighL'].head+PB['thighR'].head)/2
        if 'a0' not in C_: Ll=(PB['thighL'].bone.length+PB['shinL'].bone.length)*0.985; C_['a0']=hip.y+math.sqrt(max(0.0,Ll**2-(hip.z-AZ)**2))
        ay=C_['a0']+(S.y+OPT.get('sr_a1',0.50)-C_['a0'])*e
        if 'A' not in C_: C_['A']=Vector((0,(C_['a0']+S.y+OPT.get('sr_a1',0.50))/2+0.10,2.45))      # anchor above the middle of the stroke
        az=C_.get('z',AZ)
        for it in range(8):      # straps of constant length: the feet swing on a circle round the anchor
            for sgn,s in ((1,'L'),(-1,'R')): leg(s,sgn,(sgn*0.09,ay,az),(sgn*0.05,0.1,-1.0),(sgn*0.02,0.55,-0.83))
            upd(); q=PB['footL'].head.lerp(PB['toeL'].head,0.55)+Vector((0,0,-0.035)); D=(q-C_['A']-Vector((0.08,0,0))).length
            if 'L' not in C_: C_['L']=D
            if abs(D-C_['L'])<0.0005: break
            az+=D-C_['L']
        C_['z']=az
        if OPT.get('strap'): print('STRAP',round(p,3),round(az,3),round(D,4))
        for sgn,s in ((1,'L'),(-1,'R')): _palm(s,sgn,sgn*0.22,S.y-0.01,0.05,(0.5,1.0,0.35),pd=(0,0.6,-0.8))
        hd={}
        for s in 'LR':
            a=PB['foot'+s].head; b=PB['toe'+s].head; hd[s]=a.lerp(b,0.55)+Vector((0,0,-0.035))      # handle cradles the front of the foot
        return dict(hd=hd)
    def update(st_,p):
        for sgn,s in ((1,'L'),(-1,'R')): _trx_set(H[s],st_['hd'][s],(1,0,0),C_['A']+Vector((sgn*0.08,0,0)),0.36,0.078)
    return dict(F=0.0,pose=pose,update=update,cam=tuple(OPT.get('sr_cam',((2.45,Y0-1.65,1.35),(0.0,Y0+0.30,0.55),44))))

@ex
def suspended_fallout():
    # Suspended_Fallout: suspension handles below waist height, leaning into the straps in an incline push-up position on straight arms; keeping
    # the arms straight and the body rigid, lean further forward lowering the body while the arms rise up and overhead, then pull back.
    # The straps are webbing: their length never changes, so the hands travel on a circle round the anchor
    OPT.setdefault('pronfix',1); floor_mat(Y0+0.30)
    activate(('rectus abdominis','external oblique'),('latissimus dorsi','clavicular part of&deltoid','serratus anterior','long head of triceps brachii','pectoralis major'))
    body=_pu_body(Y0+0.78); C_={}; H={s:_trx_handle('sfh'+s) for s in 'LR'}
    def frame(e):
        body(R(OPT.get('sf_b0',38)+(OPT.get('sf_b1',58)-OPT.get('sf_b0',38))*e)); upd(); R3=tf('chest').to_3x3()
        return (R3@Vector((0,0,1))).normalized(),(R3@Vector((0,-1,0))).normalized()
    def hand(a,up,nf,sh,sgn): d=(up*math.cos(math.pi-a)+nf*math.sin(math.pi-a)).normalized(); return d,sh+d*OPT.get('sf_L',0.56)+Vector((sgn*0.02,0,0))
    def pose(p):
        e=smooth(p)
        if 'A' not in C_:
            w=[]
            for e_,a_ in ((0.0,OPT.get('sf_a0',95)),(1.0,OPT.get('sf_a1',168))): up,nf=frame(e_); w.append(hand(R(a_),up,nf,PB['upperL'].head.copy(),1)[1])
            z=2.50; f=lambda y:(w[0]-Vector((w[0].x,y,z))).length-(w[1]-Vector((w[1].x,y,z))).length
            lo,hi=Y0-6.0,Y0+1.0
            for _ in range(50):
                m=(lo+hi)/2
                if (f(m)>0)==(f(lo)>0): lo=m
                else: hi=m
            C_['A']=Vector((0,lo,z)); C_['L']=(w[0]-Vector((w[0].x,lo,z))).length; print('FALLOUT anchor y %.3f L %.3f'%(lo-Y0,C_['L']))
        up,nf=frame(e); sh=PB['upperL'].head.copy(); A=Vector((sh.x+0.02,C_['A'].y,C_['A'].z)); a0,a1=R(80),R(178); best=None      # arm angle that keeps the hand one strap length from the anchor
        ref=R(OPT.get('sf_a0',95)+(OPT.get('sf_a1',168)-OPT.get('sf_a0',95))*e)
        N=400; v=[(hand(a0+(a1-a0)*i/N,up,nf,sh,1)[1]-A).length-C_['L'] for i in range(N+1)]
        rs=[a0+(a1-a0)*(i+v[i]/(v[i]-v[i+1]))/N for i in range(N) if v[i]*v[i+1]<=0 and v[i]!=v[i+1]]
        a=min(rs,key=lambda x:abs(x-ref)) if rs else ref; g={}
        for sgn,s in ((1,'L'),(-1,'R')):
            d,w=hand(a,up,nf,PB['upper'+s].head.copy(),sgn); g[s]=arm(s,sgn,w,(sgn*1.0,0.3,0.0),-d.cross(Vector((1,0,0))).normalized(),bar=(1,0,0),sq=0.03,via=tuple(nf))
        if OPT.get('strap'): print('STRAP',round(p,3),round(math.degrees(a),1),round((g['L']-Vector((g['L'].x,A.y,A.z))).length,4),bool(rs))
        return dict(g=g)
    def update(st_,p):
        for sgn,s in ((1,'L'),(-1,'R')): gp=st_['g'][s]; _trx_set(H[s],gp,KA[s],Vector((gp.x,C_['A'].y,C_['A'].z)),0.14)
    return dict(F=0.0,pose=pose,update=update,cam=tuple(OPT.get('sf_cam',((2.55,Y0-1.75,1.35),(0.0,Y0+0.05,0.75),42))))

@ex
def suspended_split_squat():
    # Suspended_Split_Squat: suspension handles about 50-75 cm off the floor, facing away from the anchor with the rear foot in a handle behind,
    # chest up, front knee slightly bent; lower by bending the front knee and hip, weight on the front heel, drive back up. The strap keeps its
    # length: as the hips drop the rear foot only swings back on a circle round the anchor
    activate(('rectus femoris','vastus','gluteus maximus'),('adductor magnus','gluteus medius','long head of biceps femoris','semitendinosus','soleus'),through=ERECT)
    H={'R':_trx_handle('sshR')}; C_={}
    def pose(p):
        e=smooth(p); ry=Y0+OPT.get('ss2_ry',0.60)+OPT.get('ss2_sw',0.10)*e; rz=C_.get('z',OPT.get('ss2_rz',0.44))
        for it in range(8):
            reset(); pz=OPT.get('ss2_z0',0.74)-OPT.get('ss2_dz',0.26)*e; move('pelvis',(0,Y0+0.08+0.04*e,pz)); spine(4+8*e); rot('neck',R(-5-5*e),'X')
            leg('L',1,(0.11,Y0-OPT.get('ss2_fy',0.36),0.075),(0.1,-1,0.2),(0.06,-0.93,-0.36))
            leg('R',-1,(-0.11,ry,rz),(0,-0.5,-1),(0,0.93,-0.36)); aim('toeR',(0,1,-0.05)); upd()
            a=PB['footR'].head; b=PB['toeR'].head; n=(b-a).cross(Vector((1,0,0))).normalized()
            if n.z>0: n=-n
            hd=a.lerp(b,OPT.get('ss2_h',0.55))+n*OPT.get('ss2_n',0.052)
            if 'A' not in C_: C_['A']=Vector((-0.11,hd.y+OPT.get('ss2_ay',0.12),2.40)); C_['L']=(hd-C_['A']).length
            er=(hd-C_['A']).length-C_['L']
            if abs(er)<0.0005: break
            rz+=er
        C_['z']=rz
        if OPT.get('strap'): print('STRAP',round(p,3),round(rz,3),round((hd-C_['A']).length,4))
        for sgn,s in ((1,'L'),(-1,'R')): _waist_hand(s,sgn)
        return dict(hd=hd)
    def update(st_,p): _trx_set(H['R'],st_['hd'],(1,0,0),C_['A'],0.36,0.078)
    return dict(F=0.0,pose=pose,update=update,cam=tuple(OPT.get('ss2_cam',((2.85,Y0-1.25,1.30),(0.0,Y0+0.15,0.80),36))))

