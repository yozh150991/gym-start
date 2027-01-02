# ex_b11.py — batch 11 (exec'd by ex_an.py after ex_b10.py; shares its globals)
# World: body faces -Y in rest; Y0/ZH = hip-root y/z. Rules: RULES.md.

def _chord(lu,lf,deg):
    """shoulder-to-wrist distance for an elbow flexion of deg"""
    th=R(deg); return math.sqrt(lu*lu+lf*lf+2*lu*lf*math.cos(th))
def _bis(f,lo,hi,target,n=22):
    """like _bisect, but returns x (and leaves the pose at x)"""
    flo=f(lo); inc=f(hi)>flo
    for _ in range(n):
        m=(lo+hi)/2; v=f(m)
        if (v<target)==inc: lo=m
        else: hi=m
    x=(lo+hi)/2; f(x); return x
def _bar_gap(c,half,skip=('hand','finger','thumb','index','middle','ring','little','pollicis','digit')):
    """smallest distance (m) from the bar surface (axis along X through c, |x-c.x|<half) to the skin, ignoring the hands; negative = inside"""
    import numpy as _np
    hv=body.hide_viewport; body.hide_viewport=False      # posing hides the body (OPT hb): unhidden, the skinned mesh is evaluated; hidden, it is the rest pose
    bpy.context.view_layer.update(); dg=bpy.context.evaluated_depsgraph_get(); be=body.evaluated_get(dg); me=bpy.data.meshes.new_from_object(be,depsgraph=dg); body.hide_viewport=hv
    n=len(me.vertices); co=_np.empty(n*3,_np.float32); me.vertices.foreach_get('co',co); co=co.reshape(-1,3)
    bpy.data.meshes.remove(me)      # mesh coordinates are already world (as in collide.py)
    m=_np.abs(co[:,0]-c.x)<half; d=_np.hypot(co[m,1]-c.y,co[m,2]-c.z)-RB
    return round(float(d.min()),4) if d.size else None
def _skin_co():
    """world coordinates of the posed skin (evaluated from a standalone copy; the body is unhidden for the evaluation)"""
    import numpy as _np
    hv=body.hide_viewport; body.hide_viewport=False      # posing hides the body (OPT hb): unhidden, the skinned mesh is evaluated; hidden, it is the rest pose
    bpy.context.view_layer.update(); dg=bpy.context.evaluated_depsgraph_get(); be=body.evaluated_get(dg); me=bpy.data.meshes.new_from_object(be,depsgraph=dg); body.hide_viewport=hv      # to_mesh()/to_mesh_clear() on the evaluated body broke the grip solver
    n=len(me.vertices); co=_np.empty(n*3,_np.float32); me.vertices.foreach_get('co',co); bpy.data.meshes.remove(me)
    return co.reshape(-1,3)
def _rest_z(co,c,half,wy):
    """centre height at which a cylinder of radius wy along X through (c.x,c.y) (|x-c.x|<half) rests on the skin below it"""
    import numpy as _np
    m=(_np.abs(co[:,0]-c.x)<half)&(_np.abs(co[:,1]-c.y)<wy)
    if not m.any(): return None
    dy=co[m,1]-c.y; return float((co[m,2]+_np.sqrt(_np.maximum(wy*wy-dy*dy,0.0))).max())
def _surf_top(c,half,wy=0.02): return _rest_z(_skin_co(),c,half,wy)
def _belly_hand(s,sgn,x=0.02,z=1.09,pole=None,hd=None,bone='spine1'):
    """relaxed hand lying ON the abdomen (never through it): the palm stops at the skin, the forearm runs in front of the belly, elbow bent"""
    T=tf(bone); R3=T.to_3x3(); n=(R3@Vector((0,-1,0))).normalized(); P=T@Vector((x,-0.222,z)); hd=(R3@Vector(hd or (-sgn*0.97,0.0,-0.20))).normalized(); hd=(hd-n*hd.dot(n)).normalized()
    _flat_palm(s,sgn,P-hd*0.075+n*0.05,hd,-n,lambda q:(q-P).dot(n)-0.024,tuple(R3@Vector(pole or (sgn*0.75,-0.75,-0.75))),tuple(-n),bar=tuple(hd.cross(n)))

def _hook(s,curl):
    """fingers bent toward the palm by curl (radians per joint), the hand itself staying where it is"""
    upd(); sg=1 if s=='L' else -1; ka=(PB['index0'+s].head-PB['little0'+s].head).normalized()
    for f in FING:
        for k in range(3): rot('%s%d%s'%(f,k,s),-sg*curl[k],ka)
    upd()

def _tuck_shorts(z0,k,xw=0.03):
    """pull the cloth between the legs up (rest pose): the hem in the middle hung 5 cm below the crotch, right where a bar between the legs runs"""
    me=body.data; n=len(me.vertices); co=np.empty(n*3,np.float32); me.vertices.foreach_get('co',co); co=co.reshape(-1,3); pid=np.zeros(n,np.int32); me.attributes['pid'].data.foreach_get('value',pid)
    sh=np.array([p=='shorts' for p in meta['parts']])[pid]; w=np.clip((OPT.get('js_xw',xw)-np.abs(co[:,0]))/(OPT.get('js_xw',xw)*0.6),0,1); w=w*w*(3-2*w); d=np.maximum(0,z0-co[:,2]); m=sh&(d>0); co[m,2]=z0-d[m]*(1-w[m]*(1-k)); me.vertices.foreach_set('co',co.ravel()); me.update()

def _foot_level(s,up=(0,0,1)):
    """roll the foot about its own axis so the sole is square to `up`: with a wide stance the shin leans and one edge of the sole left the floor"""
    b=PB['foot'+s]; upd(); loc=b.bone.matrix_local.to_3x3().inverted()@Vector((0,0,1)); ax=(b.tail-b.head).normalized(); c=(b.matrix.to_3x3()@loc); c=(c-ax*c.dot(ax)).normalized(); t=Vector(up); t=(t-ax*t.dot(ax)).normalized(); rot('foot'+s,math.atan2(ax.dot(c.cross(t)),c.dot(t)),ax); upd()

def _arm_len(s='L'):
    return PB['upper'+s].bone.length,(PB['fore3'+s].bone.tail_local-PB['fore1'+s].bone.head_local).length
def _thumb_round(s,A,ZU,rh=0.015,phi=75.0,zlo=0.012):
    """thumb wrapped round a vertical handle (axis through A along ZU, radius rh): the tip goes part way round the far side"""
    upd(); ka=(PB['index0'+s].head-PB['little0'+s].head).normalized(); t0=PB['thumb0'+s]
    aim('thumb0'+s,((t0.tail-t0.head).normalized()+(A-t0.head).normalized()*OPT.get('thw0',0.6)).normalized()); upd()
    t1=PB['thumb1'+s]; S1=t1.head.copy(); Az=A+ZU*min((S1-A).dot(ZU)-zlo,-zlo)      # never above the plate's bottom face
    r=S1-Az; r=r-r.dot(ZU)*ZU
    if r.length<1e-4: return
    r.normalize(); t=ZU.cross(r)
    if t.dot(ka)<0: t=-t
    ph=math.radians(phi); T=Az+(r*math.cos(ph)+t*math.sin(ph))*(rh+0.011)
    e=ik2(S1,T,t1.bone.length,PB['thumb2'+s].bone.length,r); aim('thumb1'+s,e-S1); aim('thumb2'+s,T-PB['thumb2'+s].head); upd()
def _flat_palm(s,sgn,W,hd,pn,dist,pole,pdir,iters=6,bar=None,roll=0.0,via=None):
    """palm flat on a surface: wrist at W (moved along -pn until the palm touches), hand aimed along hd, palm normal = pn"""
    for _ in range(iters):
        arm(s,sgn,W,pole,pdir,curl=FLAT,grab=False,bar=bar,roll=roll,via=via)      # bar = the final knuckle line: the forearm turns so the wrist only extends (no twist hidden in the wrist)
        aim('hand'+s,hd); upd()
        ka_,u_,w_=hand_frame(s); bd=(PB['hand'+s].tail-PB['hand'+s].head).normalized()
        w2=(w_-w_.dot(bd)*bd).normalized(); wp=(pn-pn.dot(bd)*bd).normalized(); rot('hand'+s,math.atan2(bd.dot(w2.cross(wp)),w2.dot(wp)),bd); upd()
        g_=palm_dist(s,dist)
        if OPT.get('fpdbg'): print('FP',s,'gap %.4f wrist %s'%(g_,tuple(round(x,3) for x in PB['hand'+s].head)))
        if abs(g_)<0.0015: break
        W=W+pn*g_
    return W

@ex
def standing_db_tri_ext():
    # Standing_Dumbbell_Triceps_Extension: one dumbbell overhead in both hands, palms up under the top head, thumbs around the handle;
    # upper arms stay by the head, elbows in; lower the bell in a half circle behind the head until the forearms near the biceps.
    # The bell hangs vertical the whole time (gravity, palms always under the top head); a hold rigid to the forearms turned it up
    # between the forearms at the bottom and drove it through the head
    OPT.setdefault('pronfix',1)
    activate(('long head of triceps brachii','lateral head of triceps brachii','medial head of triceps brachii'),('anconeus',))
    HR=OPT.get('te_hr',0.075); HH=0.05; HL=OPT.get('te_hl',0.065); db=dumbbell(HR,HL,HH); ZU=Vector((0,0,1)); YB=Vector((0,1,0))      # a short bell: a longer one reached the head with this model's arm length
    def pose(p):
        e=smooth(p); reset(); spine(OPT.get('te_sp',8)); stand_legs(); rot('neck',R(OPT.get('te_neck',10)),'X')      # chin a little down: room for the forearms and the bell behind the head
        Rc=tf('chest').to_3x3(); up=(Rc@Vector((0,0,1))).normalized(); fw=(Rc@Vector((0,-1,0))).normalized(); xs=Vector((1,0,0))
        u=(ZU+YB*OPT.get('te_ub',0.06)).normalized(); bk=(u.cross(xs)).normalized()      # upper arms vertical in the world, a touch behind (the torso leans slightly forward)
        if bk.dot(fw)>0: bk=-bk
        th=R(OPT.get('te_t0',6)+OPT.get('te_rng',110)*e); f=(u*math.cos(th)+bk*math.sin(th)).normalized()      # forearm direction, swinging back behind the head
        lu,lf=_arm_len()
        E={s:PB['upper'+s].head+(u+xs*(-sgn)*OPT.get('te_in',0.05)).normalized()*lu for sgn,s in ((1,'L'),(-1,'R'))}      # elbows in, close to the head
        Em=(E['L']+E['R'])/2; HC=Em+f*(lf+OPT.get('te_hc',-0.028))+YB*OPT.get('te_yb',0.05)+ZU*(HH/2+0.024)      # top head sits on the palms, just above and behind the wrists
        def dcyl(q):
            v=q-HC; a=v.dot(ZU); r=(v-ZU*a).length; aa=abs(a)-HH/2; rr=r-HR
            return max(aa,rr) if (aa<=0 and rr<=0) else math.hypot(max(aa,0.0),max(rr,0.0))
        g={}
        for sgn,s in ((1,'L'),(-1,'R')):      # palms up flat under the top head, fingers out and back, thumbs toward the handle
            hd_=(xs*sgn*OPT.get('te_hx',0.55)+YB*0.83).normalized()
            P=HC-ZU*(HH/2+0.024)+xs*sgn*OPT.get('te_px',0.062); W=P-hd_*0.045
            pd=-hd_; pd=(pd-pd.dot(f)*f)
            pd=pd.normalized() if pd.length>1e-3 else xs*(-sgn)
            for _ in range(5):
                arm(s,sgn,W,u+xs*sgn*0.25+fw*0.1,pd,grab=False,via=(tf('chest').to_3x3()@Vector((0,-1,0))),roll=OPT.get('te_roll',0)*e)
                aim('hand'+s,hd_); upd()
                ka_,u_,w_=hand_frame(s); bd=(PB['hand'+s].tail-PB['hand'+s].head).normalized()
                w2=(w_-w_.dot(bd)*bd).normalized(); wp=(ZU-ZU.dot(bd)*bd).normalized(); rot('hand'+s,math.atan2(bd.dot(w2.cross(wp)),w2.dot(wp)),bd); upd()
                g_=palm_dist(s,dcyl,pt=0.024)
                if OPT.get('tedbg'): print('TE',s,'p=%.2f gap %.4f reach %.3f'%(p,g_,(W-PB['upper'+s].head).length))
                if abs(g_)<0.0015: break
                W=W+ZU*g_
            close_fingers(s,0.75); cup_shape(s,dcyl,ft=0.012); _thumb_round(s,HC-ZU*(HH/2),ZU)      # palms under the top plate, thumbs round the handle (library: the weight rests in the palms, thumbs around it)
            KA[s]=(PB['index0'+s].head-PB['little0'+s].head).normalized()
        return dict(c=HC-ZU*(HH/2+HL),f=ZU)
    return dict(F=0.0,pose=pose,update=lambda st_,p:place(db,st_['c'],st_['f']),cam=((1.9,Y0+2.05,1.65),(0.0,Y0-0.05,1.08),33))      # behind at three-quarter: the bell behind the head is hidden from the front and the side

def _ez_parts(bb,half=0.62):
    for o in list(bb.children):
        if o.name.startswith('bar'): bpy.data.objects.remove(o,do_unlink=True)
    return {k:cyl('ez'+k,(0,0,0),(0,0,0.1),RB,KNURL) for k in ('gL','gR','mid','oL','oR')}
def _ez_update(bb,ez,half=0.62):
    def update(st_,p):
        g=st_['g']; c=(g['L']+g['R'])/2; ax=(g['L']-g['R']).normalized(); place(bb,c,ax); ends={}
        for sgn,s in ((1,'L'),(-1,'R')):
            k=KA[s] if KA[s].dot(ax*sgn)>0 else -KA[s]; a=g[s]-k*0.095; b=g[s]+k*0.075
            setcyl(ez['g'+s],a,b); setcyl(ez['o'+s],b,c+ax*sgn*half*0.86); ends[s]=a
        setcyl(ez['mid'],ends['L'],ends['R'])
    return update

@ex
def ez_curl():
    # EZ-Bar_Curl: standing, hands on the inner angled grips (semi-supinated), elbows pinned to the sides, curl to the shoulders
    activate(('biceps brachii','brachialis'),('brachioradialis','flexor carpi','pronator teres','clavicular part of&deltoid'))
    bb=barbell(0.15,0.62,1); ez=_ez_parts(bb); EZD=math.radians(OPT.get('ec_ezd',28))
    def pose(p):
        e=smooth(p); reset(); spine(4); stand_legs(); g={}
        lu,lf=_arm_len()
        for sgn,s in ((1,'L'),(-1,'R')):
            sh=PB['upper'+s].head.copy(); E_=sh+Vector((sgn*0.03,-0.025,-lu)); th=R(OPT.get('ec_t0',24)+OPT.get('ec_rng',112)*e)
            f=Vector((-sgn*OPT.get('ec_in',0.06),-math.sin(th),-math.cos(th))).normalized()      # forearm direction from the elbow (never a lateral offset on the target: RULES 6)
            bx=Matrix.Rotation(sgn*EZD,3,f)@Vector((1,0,0))
            g[s]=arm(s,sgn,E_+f*(lf+OPT.get('ec_fist',0.062)),(sgn*0.1,1,-0.6),(0,-math.cos(th),math.sin(th)),bar=bx,curl=CURL_RING)      # fist within reach at the bottom (lf+0.075 at 18 deg was beyond it: the elbow locked at 2 deg and the arms jerked)
        return dict(g=g)
    return dict(F=0.0,pose=pose,update=_ez_update(bb,ez),cam=((-2.45,Y0-2.55,1.45),(0.0,Y0-0.10,0.98),42))

@ex
def incline_push_up():
    # Incline_Push-Up: hands on the bench edge a bit wider than the shoulders, body straight from heels to head, arms square to the
    # body at the top; lower the chest to the bench edge and press back up
    OPT.setdefault('pronfix',1)
    activate(('pectoralis major','triceps brachii'),('clavicular part of&deltoid','anconeus','serratus anterior','rectus abdominis'))
    BT=0.45; HB=Y0-0.20      # bench top, near (foot-side) edge y: the bench lies toward -Y, in front of the head
    bench_x(0,HB-0.15,BT); C_={}
    lu,lf=_arm_len()
    def body(beta,TY):
        reset(); rot('pelvis',beta,'X'); move('pelvis',(0,Y0,ZH)); rot('neck',R(-10),'X')
        for sgn,s in ((1,'L'),(-1,'R')): aim('thigh'+s,PB['thigh'+s].tail-PB['thigh'+s].head); aim('foot'+s,(0,-0.30,-0.95)); aim('toe'+s,(0,-1,0.15))
        upd(); toe=(PB['toeL'].tail+PB['toeR'].tail)/2; P=PB['pelvis'].head.copy(); move('pelvis',P+Vector((0,TY-toe.y,OPT.get('toe_z',0.046)-toe.z)))      # toe-tip bone 4.6 cm up: at 1.2 cm the toes sank 3.4 cm into the floor (FLOOR check)
        return PB['upperL'].head.copy()
    W0=lambda: Vector((OPT.get('ip_hx',0.27),HB-0.075,C_.get('wz',BT+0.03)))
    def solve(e_,TY):
        c=_chord(lu,lf,OPT.get('ip_f0',8)+(OPT.get('ip_f1',92)-OPT.get('ip_f0',8))*e_)
        _bisect(lambda b: (body(b,TY)-W0()).length,R(10),R(80),c)
    def hands():
        W=None
        for sgn,s in ((1,'L'),(-1,'R')):
            W=_flat_palm(s,sgn,Vector((sgn*OPT.get('ip_hx',0.27),HB-0.075,BT+0.03)),Vector((sgn*0.10,-1,0)).normalized(),Vector((0,0,-1)),lambda q: q.z-BT,(sgn*0.55,1.0,0.35),(0,1,0),bar=(1,0,0))
        return W.z
    def pose(p):
        e=smooth(p)
        if 'TY' not in C_:      # feet placed so the arms are square to the body at the top (library text)
            C_['TY']=Y0+0.95
            solve(0.5,C_['TY']); C_['wz']=hands()
            def perp(TY):
                solve(0.0,TY); sh=PB['upperL'].head; toe=(PB['toeL'].tail+PB['toeR'].tail)/2; return (sh-W0()).normalized().dot((sh-toe).normalized())
            C_['TY']=_bis(perp,Y0+0.4,Y0+1.6,0.0,n=16)
        solve(e,C_['TY']); hands()
        return {}
    return dict(F=0.0,pose=pose,update=lambda st_,p:None,cam=((2.60,Y0-1.20,1.25),(0.0,Y0+0.45,0.45),40))

@ex
def air_bike():
    # Air_Bike (bicycle crunch): lying, hands by the head, shoulders curled up; legs pedal (one knee to the chest while the other leg
    # straightens forward) and the torso twists to bring each elbow toward the opposite knee
    OPT.setdefault('pronfix',1); OPT.setdefault('supmax',12)      # hands by the head: the twist sat at the -27/+172 boundary and flipped between frames
    YH=Y0; PZ=0.142; floor_mat(YH+0.20)
    activate(('rectus abdominis','external oblique','internal oblique'),('iliacus','psoas','rectus femoris'))
    def pose(p):
        ph=2*math.pi*p; sw=math.sin(ph)      # sw>0: left knee in, right leg out; torso turns the right elbow toward the left knee
        supine(PZ,YH)
        for b,k in (('spine2',8),('spine3',11),('chest',10)): rot(b,R(k+OPT.get('ab_cx',3)*abs(sw)),'X')
        tw=R(OPT.get('ab_tw',22))*sw
        for b,k in (('spine3',0.4),('chest',0.6)): rot(b,-tw*k,'Y')
        rot('neck',R(14),'X')
        lt,ls=PB['thighL'].bone.length,PB['shinL'].bone.length
        for sgn,s in ((1,'L'),(-1,'R')):
            k=(1+sgn*sw)/2      # 1 = knee pulled in, 0 = leg straight out
            at=R(OPT.get('ab_a1',38)+(OPT.get('ab_a0',100)-OPT.get('ab_a1',38))*k); as_=R(OPT.get('ab_a1',38)*(1-k)+OPT.get('ab_s0',-4)*k)
            dt=Vector((0,-math.cos(at),math.sin(at))); ds=Vector((0,-math.cos(as_),math.sin(as_)))
            hip=PB['thigh'+s].head.copy(); A=hip+Vector((sgn*0.04,0,0))+dt*lt+ds*ls*0.99
            ft=(ds+Vector((0,-0.15,0.35))*k+Vector((0,0,0.0))).normalized()
            leg(s,sgn,A,(sgn*0.15,0.3,1.0),(sgn*0.05,ft.y,ft.z))
        Th=tf('head'); g={}
        for sgn,s in ((1,'L'),(-1,'R')):
            w=Th@Vector((sgn*0.075,OPT.get('ab_hy',0.07),OPT.get('ab_hz',1.545)))      # fingertips by the ears, elbows out
            g[s]=arm(s,sgn,w,(Th.to_3x3()@Vector((sgn*1.0,-0.45,0.1))),Th.to_3x3()@Vector((-sgn*0.3,-1.0,0.0)),grab=False)
        return dict(g=g)
    return dict(F=0.0,pose=pose,update=lambda st_,p:None,cam=((2.35,YH-1.65,1.30),(0.0,YH+0.10,0.32),40))

@ex
def db_step_up():
    # Dumbbell_Step_Ups: a dumbbell in each hand at the sides, step up onto the box with the lead leg and bring the other foot up
    OPT.setdefault('pronfix',1)
    H=0.38; box('box',(0.0,Y0-0.36,H/2),(0.60,0.42,H),GREY,None,0.012)      # wide enough for both feet: the trailing foot now finishes on the box
    activate(('rectus femoris','vastus','gluteus maximus'),('iliacus','psoas','long head of biceps femoris','semitendinosus','gastrocnemius','descending part of&trapezius'))
    dbs={s:dumbbell(0.05,0.06,0.07) for s in 'LR'}
    def pose(p):
        e=smooth(p); reset()
        pz=OPT.get('su_z0',0.82)+(H+OPT.get('su_top',0.825)-OPT.get('su_z0',0.82))*e; py=(Y0-0.04)+(-0.33)*e; lean=R(14*(1-e)+3*e)      # start low enough that the trailing foot is on the floor (0.89 left it 6 cm up)
        rot('pelvis',lean,'X'); move('pelvis',(0,py,pz)); rot('neck',R(-lean*0.6),'X')
        leg('L',1,(0.13,Y0-0.38,H+0.068),(0.15,-1,0.2),(0.06,-0.93,-0.36))
        # trailing foot: lifts off behind the box, clears its edge and lands flat beside the lead foot (v1 ended in a knee drive
        # with the foot hanging in the air)
        k=max(0.0,min(1.0,(e-0.15)/0.85)); ky=smooth(max(0.0,min(1.0,(k-0.25)/0.75))); kz=smooth(min(1.0,k/0.55))
        A=Vector((-0.13,(Y0+0.06)+(-0.44)*ky,0.068+(H+0.07)*kz-0.07*smooth(max(0.0,(k-0.75)/0.25))))
        sw=math.sin(math.pi*k); leg('R',-1,A,(0,-1,0.35),(Vector((-0.06,-0.93,-0.36))*(1-sw)+Vector((-0.02,-0.55,-0.83))*sw).normalized())
        g={}
        for sgn,s in ((1,'L'),(-1,'R')):      # arms hang straight down (the bells stay vertical under the shoulders)
            sh=PB['upper'+s].head.copy(); g[s]=arm(s,sgn,(sh.x+sgn*OPT.get('su_dx',0.095),sh.y,sh.z-0.585),(sgn*0.6,1.0,0.0),(-sgn,0,0),sq=0.05)
        return dict(g=g)
    return dict(F=0.0,pose=pose,update=upd_db(dbs),cam=((3.05,Y0-0.95,1.30),(0.0,Y0-0.20,0.98),31))

@ex
def barbell_upright_row():
    # Upright_Barbell_Row: narrow overhand grip, bar close to the body from the thighs to the chin, elbows lead out and up to shoulder level
    OPT.setdefault('pronfix',1)
    activate(('acromial part of&deltoid','descending part of&trapezius'),('clavicular part of&deltoid','biceps brachii','brachialis','supraspinatus'))
    bb=barbell(0.16,0.85,1)
    def pose(p):
        e=smooth(p); reset(); stand_legs(); spine(3); g={}
        for sgn,s in ((1,'L'),(-1,'R')):
            sh=PB['upper'+s].head.copy(); lo=Vector((sgn*OPT.get('bu_x',0.14),sh.y-OPT.get('bu_ly',0.17),sh.z-0.56)); hi=Vector((sgn*OPT.get('bu_hx',0.17),sh.y-OPT.get('bu_hy',0.20),sh.z-OPT.get('bu_hz',0.14)))
            g[s]=arm(s,sgn,lo.lerp(hi,e)+Vector((0,-OPT.get('bu_bow',0.05)*math.sin(math.pi*e),0)),(sgn*1.0,0.20,0.15),(0,1,0),bar=(1,0,0))      # palms toward the body all the way: a pdir lerp flipped the bar-side sign test near the top (twist 122 -> 91 -> 172, the bar jerked)
        return dict(g=g)
    return dict(F=0.0,pose=pose,update=upd_bar(bb),cam=((2.25,Y0-2.65,1.45),(0.0,Y0,0.95),38))

@ex
def barbell_glute_bridge():
    # Barbell_Glute_Bridge: lying on the floor, loaded bar over the hip crease held by both hands; drive through the heels and lift
    # the hips to a straight line from knees to shoulders
    OPT.setdefault('pronfix',1)
    YS=Y0+0.40; floor_mat(YS-0.25); D_=0.45; PM=R(OPT.get('bg_pm',21))
    activate(('gluteus maximus',),('long head of biceps femoris','semitendinosus','semimembranosus','gluteus medius','longissimus','iliocostalis','multifidus'),through=ERECT)
    bb=barbell(0.225,1.05,1); BPR=0.042; bpad=cyl('bpad',(0,0,0),(0,0,0.1),BPR,PAD)      # foam pad on the bar (the library text recommends one)
    def hipz(ph): return D_*math.sin(ph)+0.142*math.cos(ph)
    def pose(p):
        ph=PM*smooth(p); h=hipz(ph); yh=YS-D_*math.cos(ph)+0.122*math.sin(ph)
        reset(); rot('pelvis',R(-90)-ph,'X'); move('pelvis',(0,yh,h)); aim('neck',Vector((0,1,OPT.get('gb_n0',0.25))).lerp(Vector((0,1,OPT.get('gb_n1',0.60))),p)); aim('head',(0,1,OPT.get('gb_h',0.25)))      # head lifted a little: aimed flat it sank 2-3.6 cm into the floor (FLOOR check)
        yk=YS-D_*math.cos(PM)+0.122*math.sin(PM)-0.41*math.cos(PM)
        for sgn,s in ((1,'L'),(-1,'R')): leg(s,sgn,(sgn*0.17,yk,0.07),(sgn*0.2,-0.4,1.0))
        TP=tf('pelvis'); c=TP@Vector((0,-OPT.get('bg_cy',0.274),OPT.get('bg_cz',0.815))); ax=Vector((1,0,0)); g={}
        # the padded bar sits in the hip crease, a fixed 2 cm above the hip joints toward the head, and rides with the hips: a
        # pelvis-fixed point drifted 6 cm onto the belly, and 'lowest resting spot' rolled it onto the belly too. Its height is
        # solved from the posed skin (a fixed height floated 16 mm at the bottom and sank 15 mm mid-lift)
        upd(); Hm=(PB['thighL'].head+PB['thighR'].head)/2; cy=Hm.y+OPT.get('bg_dy',0.02); best=(_rest_z(_skin_co(),Vector((0,cy,0)),0.20,BPR),cy)
        if best[0] is not None: c=Vector((c.x,cy,best[0]+0.002))
        if OPT.get('bgdbg'): print('BGZ p=%.2f rest %s c %s hip %s knee %s'%(p,best,tuple(round(x,3) for x in c),tuple(round(x,3) for x in (PB['thighL'].head+PB['thighR'].head)/2),tuple(round(x,3) for x in PB['shinL'].head)))
        for sgn,s in ((1,'L'),(-1,'R')): g[s]=arm(s,sgn,c+ax*sgn*OPT.get('bg_hx',0.29),(sgn*1,0.3,-0.3),(0,0,-1),sq=0.05,bar=(1,0,0))
        return dict(c=c,g=g)
    def update(st_,p):
        place(bb,st_['c'],Vector((1,0,0))); setcyl(bpad,st_['c']-Vector((0.20,0,0)),st_['c']+Vector((0.20,0,0)))
        if OPT.get('bgdbg'): print('BG p=%.2f pad-to-body gap %s'%(p,_bar_gap(st_['c'],0.20)-(BPR-RB)))
    return dict(F=0.0,pose=pose,update=update,cam=((1.9,Y0-1.9,2.0),(0.0,Y0+0.15,0.30),38))

@ex
def ab_roller():
    # Ab_Roller: kneeling, hands on the wheel handles under the shoulders; roll straight forward until the body is nearly a straight
    # line from the knees, then roll back. Arms stay straight; the wheel stays on the floor
    OPT.setdefault('pronfix',1)
    YK=Y0+0.45; WR=0.09; floor_mat(Y0-0.15,L=2.2)
    activate(('rectus abdominis','external oblique'),('internal oblique','latissimus dorsi','long head of triceps brachii','serratus anterior','iliacus','psoas'))
    wheel=cyl('wheel',(0,0,0),(0,0,0.06),WR,RUB); hub=cyl('whub',(0,0,0),(0,0,0.07),0.03,STEEL); hnd=cyl('whandle',(0,0,0),(0,0,0.1),RB,PAD)
    C_={}; lu,lf=_arm_len(); ch=_chord(lu,lf,OPT.get('ar_flex',6))
    lt,ls=PB['thighL'].bone.length,PB['shinL'].bone.length
    def body(a,b):
        """a: thigh angle above the floor, b: torso angle above the floor (both toward -Y)"""
        reset(); rot('pelvis',R(90)-b,'X'); move('pelvis',(0,Y0,ZH)); rot('spine3',R(OPT.get('ar_round',4)),'X'); rot('neck',R(-OPT.get('ar_neck',18)),'X')
        upd(); Hm=(PB['thighL'].head+PB['thighR'].head)/2; Ht=Vector((0,YK,0.055))+Vector((0,-math.cos(a),math.sin(a)))*lt
        P=PB['pelvis'].head.copy(); move('pelvis',P+(Ht-Hm)); upd()
        for sgn,s in ((1,'L'),(-1,'R')): leg(s,sgn,(sgn*0.11,YK+ls*0.985,0.068),(sgn*0.05,-1.0,-1.0),(sgn*0.03,0.96,-0.28))      # shins flat on the mat, tops of the feet down
        return _shmid()
    def pose(p):
        e=smooth(p); a0=R(OPT.get('ar_a0',80)); a1=R(OPT.get('ar_a1',24))
        if 'b0' not in C_:      # start: arms vertical under the shoulders
            C_['b0']=_bis(lambda b: body(a0,b).z,R(-10),R(70),WR+ch*math.cos(R(OPT.get('ar_g0',4))))
        a=a0+(a1-a0)*e; b=C_['b0']+(a1+R(OPT.get('ar_pike',3))-C_['b0'])*e
        sh=body(a,b); cg=max(-1.0,min(1.0,(sh.z-WR)/ch)); gm=math.acos(cg); yw=sh.y-ch*math.sin(gm)
        g={}
        for sgn,s in ((1,'L'),(-1,'R')):
            g[s]=arm(s,sgn,(sgn*0.105,yw,WR),(sgn*0.3,0.6,0.3),Vector((0,1,0)).lerp(Vector((0,0.25,-1)),e).normalized(),sq=0.04,bar=(1,0,0),via=(tf('chest').to_3x3()@Vector((0,-1,0))),roll=OPT.get('ar_roll',35))      # humeral internal rotation: palms down on the handle needed more than full forearm pronation (172, clamped)
        return dict(g=g,yw=yw)
    def update(st_,p):
        yw=st_['yw']; setcyl(wheel,(-0.03,yw,WR),(0.03,yw,WR)); setcyl(hub,(-0.045,yw,WR),(0.045,yw,WR)); setcyl(hnd,(-0.17,yw,WR),(0.17,yw,WR))
    return dict(F=0.0,pose=pose,update=update,cam=((2.95,Y0-0.85,1.10),(0.0,Y0-0.15,0.32),36))

@ex
def kb_sl_deadlift():
    # Kettlebell_One-Legged_Deadlift: bell in the hand on the standing-leg side, standing knee slightly bent; hinge at the hips while
    # the free leg goes back in line with the torso, lower the bell until the torso is near parallel, then stand up
    OPT.setdefault('pronfix',1); OPT.setdefault('hingemax',40)
    activate(('long head of biceps femoris','semitendinosus','semimembranosus','gluteus maximus'),('gluteus medius','short head of biceps femoris','adductor magnus','longissimus','iliocostalis','multifidus'),through=ERECT)
    kb=kettlebell(0.075)
    def pose(p):
        e=smooth(p); th=R(OPT.get('kd_hinge',74)*e); reset(); rot('pelvis',th,'X'); move('pelvis',(0,Y0,ZH)); rot('neck',R(-30*e),'X'); rot('head',R(-6*e),'X')
        L=PB['thighL'].bone.length+PB['shinL'].bone.length; FL=Vector((0.11,Y0-0.03,0.068))
        upd(); HL=PB['thighL'].head.copy(); kz=0.985-OPT.get('kd_kb',0.03)*e      # standing knee a little bent, a little more at the bottom
        tgt=Vector((FL.x,FL.y+OPT.get('kd_back',0.20)*math.sin(th),FL.z+math.sqrt(max(0.0,(L*kz)**2-(0.20*math.sin(th))**2))))      # hips drift back over the heel
        P=PB['pelvis'].head.copy(); move('pelvis',P+(tgt-HL)); upd()
        leg('L',1,FL,(0.15,-1,0.1),(0.08,-0.93,-0.36))
        tb=th+R(OPT.get('kd_ext',12)); dR=Vector((0,math.sin(tb),-math.cos(tb))); perp=Vector((0,-math.cos(tb),-math.sin(tb)))      # free leg a little behind the torso line: at the top the foot just clears the floor
        HR_=PB['thighR'].head.copy(); A=HR_+dR*L*0.98+Vector((-0.02,0,0)); A.z=max(A.z,0.085)      # free leg in line with the torso; never below the floor
        leg('R',-1,A,(-0.1,-1.0,0.0),(perp+dR*0.25).normalized())
        g={}; sh=PB['upperL'].head.copy()
        kx=sh.x+OPT.get('kd_hx',0.10)*(1-e)+0.04*e; ky=sh.y-OPT.get('kd_hy',0.11)*(1-e); g['L']=arm('L',1,(kx,ky,_hang_z(sh,kx,ky)),(0.6,1.0,0.0),(0,1,0),sq=0.04,bar=(1,0,0),roll=OPT.get('kd_roll',35))      # the bell hangs straight down under the shoulder; standing it sits just in front of the thigh (under the shoulder it sank 36 mm into it)
        shR=PB['upperR'].head.copy(); arm('R',-1,(shR.x-0.06,shR.y-0.05,shR.z-0.56),(-0.4,1.0,0.0),(1,0,0),curl=(0.25,0.35,0.25),grab=False)      # free arm relaxed, palm in
        return dict(g=g)
    def update(st_,p):
        gp=st_['g']['L']; _place_axes(kb,gp-Vector((0,0,0.128)),KA['L'],(0,0,1))
        if OPT.get('kddbg'): print('KD p=%.2f handle z %.3f'%(p,gp.z))
    return dict(F=0.0,pose=pose,update=update,cam=((2.65,Y0-1.75,1.30),(0.0,Y0+0.12,0.68),34))

@ex
def db_side_bend():
    # Dumbbell_Side_Bend: dumbbell in the left hand, palm to the body, right hand on the waist; bend sideways at the waist only,
    # one way and then the other, hips and legs still
    activate(('external oblique','internal oblique'),('quadratus lumborum','rectus abdominis','longissimus','iliocostalis'))
    db=dumbbell(0.05,0.06,0.07)
    def pose(p):
        a=R(OPT.get('sb_a',24))*math.sin(2*math.pi*p)      # >0 away from the dumbbell (to the right, as in the library text), <0 toward it
        reset(); stand_legs(); fwd=Vector((0,1,0))
        for b,k in (('spine2',0.30),('spine3',0.35),('chest',0.35)): rot(b,-a*k,fwd)
        rot('neck',a*0.35,fwd)
        sh=PB['upperL'].head.copy(); g={}
        bx=max(sh.x+OPT.get('sb_dx',0.075),OPT.get('sb_xmin',0.25)); g['L']=arm('L',1,(bx,sh.y-0.01,_hang_z(sh,bx,sh.y-0.01)),(0.6,1.0,0.0),(-1,0,0),sq=0.05)      # arm hangs straight down, the bell slides along the thigh
        TP=tf('pelvis'); w=TP@Vector((-OPT.get('sb_hx',0.175),Y0-0.035,OPT.get('sb_hz',0.985)))      # right hand on the waist above the hip bone, elbow out
        arm('R',-1,w,(-1.0,0.35,0.0),(1,0,0),grab=False); flat_hand('R',(0.15,-0.85,-0.5))
        return dict(g=g)
    return dict(F=0.0,pose=pose,update=lambda st_,p:place(db,st_['g']['L'],KA['L']),cam=((0.45,Y0-3.05,1.30),(0.0,Y0,0.95),36))
