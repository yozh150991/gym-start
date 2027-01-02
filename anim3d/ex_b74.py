# batch 75: strongman loads and presses — atlas stones, stone trainer, keg, sandbag, log lift, circus bell; sledgehammer swings, power stairs, lunge sprint in the Smith machine, cable judo flip
STONE=mat('stonem',(0.36,0.35,0.33),0.85); KEGM=mat('kegm',(0.62,0.63,0.65),0.28,0.9); SACK=mat('sackm',(0.17,0.15,0.09),0.95); LOADP=('longissimus','iliocostalis','multifidus'); LOADS=('gluteus maximus','long head of biceps femoris','semitendinosus','semimembranosus','rectus femoris','vastus','adductor magnus','biceps brachii','brachialis','descending part of&trapezius','rhomboid','flexor digitorum')
def _side_hands(c,ax,half,r,k,lo,hi,po,flo,fhi,al=1.0):
    """open hands on a round load: they sit 'half' metres left and right of its middle along ax; lo/hi = outward direction of the contact (for the left hand) at k=0 / k=1, flo/fhi = finger directions"""
    for sgn,s in ((1,'L'),(-1,'R')):
        n=Vector(lo).lerp(Vector(hi),k); f=Vector(flo).lerp(Vector(fhi),k); n=Vector((sgn*n.x,n.y,n.z)); f=Vector((sgn*f.x,f.y,f.z)); _one_ball(s,sgn,c+Vector(ax)*sgn*half,r,n,f,(sgn*po[0],po[1],po[2]))
def _load(obj,r,HP,half=0.0,Y=None,lo=(0.88,-0.10,-0.42),hi=(0.62,-0.74,-0.10),flo=(-0.35,-0.35,-1.0),fhi=(-0.75,-0.35,-0.45),wx=0.30,prim=LOADP,sec=LOADS,z0=None,put=None,cam=None,lapz=0.0,yo=0.0,top=None):
    """the load goes from the floor between the feet to the lap, up the chest and onto the platform (HP) — or, without a platform, as high as possible on the chest; the video plays it back to the floor"""
    OPT.setdefault('pronfix',1); OPT.setdefault('hinge',1); activate(prim,sec,through=ERECT); z0=r if z0 is None else z0
    SF=0.46 if HP else 0.0; WK=[(0.0,0.0),(0.60,0.0),(0.86,1.0),(1.0,1.0)]; FL=[(0.0,0.0),(0.60,0.0),(0.73,1.0),(1.0,1.0)]; FR=[(0.0,0.0),(0.73,0.0),(0.87,1.0),(1.0,1.0)]      # with the load on the chest: two steps up to the platform
    if HP: box('plat',(0,Y0-0.44-SF-0.26,HP/2),(0.80,0.52,HP),BOXM,bev=0.012)
    T=[0.0,0.14,0.30,0.44,0.60,0.76,0.90,1.0]; zt=HP+r if HP else 1.20
    A=dict(py=[0.30,0.28,0.26,0.20,0.05,0.03,0.0,-0.02] if HP else [0.30,0.28,0.26,0.20,0.05,0.04,0.03,0.03],pz=[0.50,0.59,0.43,0.50,0.775,0.785,0.79,0.775] if HP else [0.50,0.59,0.43,0.50,0.775,0.785,0.790,0.790],ln=[76,62,16,9,-3,-9,2,14] if HP else [76,62,16,9,-3,-9,-13,-13],cv=[8,8,6,5,1,-1,1,3] if HP else [8,8,6,5,1,-1,-3,-3],
        oy=[-0.06,-0.20,-0.20,-0.215,-0.265,-0.255,-0.38,-0.60] if HP else [-0.06,-0.20,-0.20,-0.215,-0.265,-0.255,-0.245,-0.245],oz=[z0,0.42+lapz,0.69+lapz,0.80+lapz,1.08,zt+0.12,zt+0.09,zt] if HP else [z0,0.42+lapz,0.69+lapz,0.80+lapz,1.08,1.18,1.23,1.23],k=[0.0,0.10,0.45,0.85,1.0,1.0,0.85,0.55] if HP else [0.0,0.10,0.45,0.85,1.0,1.0,1.0,1.0])
    G=lambda n,t:_keys(list(zip(T,A[n])),t)
    def pose(p):
        t=p; W=SF*_keys(WK,t); reset(); rot('pelvis',R(G('ln',t)),'X'); move('pelvis',(0,Y0+G('py',t)-W,G('pz',t)-0.55*max(0.0,wx-0.30)*(1-(_keys(WK,t) if HP else 0.0))+0.008))
        for b in ('spine1','spine2','spine3','chest'): rot(b,R(G('cv',t)),'X')
        rot('neck',R(-0.35*G('ln',t)),'X'); upd()
        for sgn,s in ((1,'L'),(-1,'R')): q=_keys(FL if sgn>0 else FR,t) if HP else 0.0; n_=1-0.42*q; leg(s,sgn,(sgn*wx*n_,Y0-0.03-SF*q,0.077+0.085*4*q*(1-q)),(sgn*0.55*n_,-1,0.1),(sgn*0.30*n_,-0.88,-0.36))
        upd(); c=Vector((0,Y0+G('oy',t)+(_keys(yo,t) if isinstance(yo,list) else yo)-W,G('oz',t))); k=G('k',t); _side_hands(c,(1,0,0),half,r,k,lo,hi,(1.0,0.35,0.15),flo,fhi)
        if OPT.get('gdbg'): print('LD %.2f'%p,'c',tuple(round(v,2) for v in c),'leg',round((PB['footL'].head-PB['thighL'].head).length,3),'arm %.3f'%(PB['handL'].head-PB['upperL'].head).length,'sh',tuple(round(v,2) for v in _shmid()))
        return dict(c=c,t=t)
    def update(st_,p): (put or (lambda c,t:setattr(obj,'location',c)))(st_['c'],st_['t'])
    return dict(F=0.0,pose=pose,update=update,cam=tuple(OPT.get('ld_cam',cam or ((3.15,Y0-1.75,1.45),(0.0,Y0-0.36,0.84),30))))

@ex
def atlas_stones():
    # Atlas_Stones: wrap the arms round the stone between the feet, pull it past the knees, lap it on the thighs, regrip over it, stand up and extend the hips to put it on the platform
    bpy.ops.mesh.primitive_uv_sphere_add(radius=0.19,segments=48,ring_count=24); o=bpy.context.object; o.name='stone'; o.data.materials.append(STONE); bpy.ops.object.shade_smooth(); return _load(o,0.19,0.88,wx=0.355)
@ex
def atlas_stone_trainer():
    # Atlas_Stone_Trainer: a short thick pipe standing on a stack of plates; hug it, pull it past the knees, lap it, then extend the hips and the knees and take it as high as possible
    e=group('trainer'); attach(cyl('trp',(0,0,-0.22),(0,0,0.085),0.105,GRAPH),e); attach(cyl('trc',(0,0,0.080),(0,0,0.095),0.085,STEEL),e)
    for j in range(4): attach(cyl('trl',(0,0,-0.225+j*0.032),(0,0,-0.197+j*0.032),0.185,IRON),e)
    return _load(e,0.105,0,z0=0.226,lo=(0.88,-0.40,0.0),hi=(0.35,-0.92,0.0),flo=(-0.45,-0.85,-0.45),fhi=(-0.95,-0.15,-0.25),lapz=0.0,yo=[(0.0,-0.06),(0.14,-0.09),(0.30,-0.09),(0.60,0.03),(0.80,0.09),(1.0,0.09)],wx=0.34,put=lambda c,t:(setattr(e,'location',c),setattr(e,'rotation_euler',(-R(OPT.get('tr_t',20))*_keys([(0.0,0.0),(0.40,0.0),(0.75,1.0),(1.0,1.0)],t),0,0))))
def _cyl_y(obj):
    def put(c,t): obj.location=c; obj.rotation_euler=(-0.9*t,0,0)
    return put
def _shape_hand(s,sgn,P,n,f,pole,dist):
    """open hand on any rigid surface: the palm at the surface point P (n = outward normal, f = finger direction), the fingers close until they touch; dist(point) = distance from the surface"""
    n=Vector(n).normalized(); f=Vector(f); f=(f-f.dot(n)*n).normalized(); P=Vector(P); W=P+n*0.03-f*0.06
    for _ in range(7):
        arm(s,sgn,W,pole,-n,curl=FLAT,grab=False,bar=f.cross(n)); _orient(s,f,-n); q=PB['hand'+s].head.lerp(PB['hand'+s].tail,0.75)-n*0.017; e_=P-q
        if e_.length<0.0015: break
        W=W+e_
    cup_shape(s,dist)
def _barrel(e,r,h,HP,rnd=0.0,prim=LOADP,sec=LOADS):
    """a keg or a sandbag lying across: (E) lifted by its two ends to the lap, rested there, raised to the chest and carried with the same grip, leaned on the edge of the platform and pushed on. The hands never change their hold.
    r, h = radius and half length; rnd = how round the ends are"""
    OPT.setdefault('pronfix',1); OPT.setdefault('hinge',1); activate(prim,sec,through=ERECT); SF=0.46; wx=0.335; EDG=-0.44-SF; box('plat',(0,Y0+EDG-0.26,HP/2),(0.80,0.52,HP),BOXM,bev=0.012); zt=HP+r+0.001
    T=[0.0,0.14,0.30,0.42,0.58,0.71,0.78,0.85,0.945,1.0]; FL=[(0.0,0.0),(0.55,0.0),(0.66,1.0),(1.0,1.0)]; FR=[(0.0,0.0),(0.65,0.0),(0.765,1.0),(1.0,1.0)]; WK=[(0.0,0.0),(0.55,0.0),(0.77,1.0),(1.0,1.0)]; d0=0.62*r; ARC=lambda d: HP+math.sqrt(max(0.0,r*r-d*d))+0.001 if abs(d)<r else 0.0
    A=dict(py=[0.30,0.29,0.27,0.24,0.05,0.04,-0.44+d0+0.32,0.0,0.01,0.0],pz=[0.50,0.56,0.45,0.46,0.780,0.785,0.780,0.780,0.785,0.780],ln=[74,60,24,14,-6,-7,-3,10,10,17],cv=[8,8,6,5,-1,-1,0,2,2,3],
        oy=[-0.10,-0.20,-0.185,-0.190,-0.250,-0.262,-0.44+d0,-0.475,-0.475,-0.640],oz=[r+0.001,0.36+r-0.175,0.66,0.665,1.215,zt+0.120,ARC(d0),zt,zt,zt])      # it is leaned on the edge first, then rolled over the edge: the hands never leave it in the air
    G=lambda n,t:_keys(list(zip(T,A[n])),t); XR=lambda y0:None
    def ax_(t): return R(OPT.get('ld_tl',12)*_keys([(0.0,0.0),(0.10,0.0),(0.34,1.0),(0.70,1.0),(0.79,0.0),(1.0,0.0)],t))      # carried a little aslant: one end higher, as on the photo
    def dist(c,q,tl=0.0):      # distance of a point from the barrel (3 mm of air so that the skin does not sink into the rings)
        q=q-c; ux=q.x*math.cos(tl)+q.z*math.sin(tl); uz=-q.x*math.sin(tl)+q.z*math.cos(tl); x=abs(ux)-h; g=math.hypot(q.y,uz)-r-0.003
        if rnd: x+=rnd; g+=rnd; return math.hypot(max(x,0),max(g,0))+min(max(x,g),0)-rnd
        return max(x,g) if x<=0 or g<=0 else math.hypot(x,g)
    def grip(s,sgn,c,t):      # one grip from the floor to the platform: the palms hold the two ends a little from below, the fingers point forward and down round the edge; over the platform they turn forward so as not to touch it
        tl=ax_(t); M=Matrix.Rotation(-tl,3,'Y'); fw=_keys([(0.0,0.0),(0.68,0.0),(0.79,1.0),(1.0,1.0)],t); a=(0.62 if rnd else 0.0)*(1-0.6*fw); n=M@Vector((sgn,0,-a)).normalized(); P=c+M@Vector((sgn*(h-(0.05 if rnd else 0.0)),0.03*fw-0.01,-r*((0.62 if rnd else 0.42)*(1-fw)+0.10*fw))); f=M@Vector((-sgn*0.12,-0.62-0.38*fw,-0.78*(1-fw)-0.05*fw)); up=_keys([(0.0,0.0),(0.30,1.0),(1.0,1.0)],t)
        for _ in range(6): P=P-n*dist(c,P,tl)      # onto the surface of the bag
        _shape_hand(s,sgn,P,n,f,tuple(Vector((sgn*1.0,0.5,0.2)).lerp(Vector((sgn*0.75,0.75,-0.65)),up)),lambda q:dist(c,q,tl))
    def pose(p):
        t=p; W=SF*_keys(WK,t); reset(); rot('pelvis',R(G('ln',t)),'X'); move('pelvis',(0,Y0+G('py',t)-W,G('pz',t)+0.008))
        for b in ('spine1','spine2','spine3','chest'): rot(b,R(G('cv',t)),'X')
        rot('neck',R(-0.35*G('ln',t)),'X'); upd()
        for sgn,s in ((1,'L'),(-1,'R')): q=_keys(FL if sgn>0 else FR,t); n_=1-0.42*q; leg(s,sgn,(sgn*wx*n_,Y0-0.03-SF*q,0.077+0.085*4*q*(1-q)),(sgn*0.50*n_,-1,0.1),(sgn*0.28*n_,-0.88,-0.36))
        upd(); c=Vector((0,Y0+G('oy',t)-W,G('oz',t))); c.z=max(c.z,ARC(c.y-(Y0+EDG))) if t>0.6 else c.z
        for sgn,s in ((1,'L'),(-1,'R')): grip(s,sgn,c,t)
        if OPT.get('gdbg'): print('LD %.2f'%p,'c',tuple(round(v,2) for v in c),'leg',round((PB['footL'].head-PB['thighL'].head).length,3),'arm %.3f'%(PB['handL'].head-PB['upperL'].head).length,'sh',tuple(round(v,2) for v in _shmid()),'min finger %.3f'%min(dist(c,PB['%s2L'%f].tail,ax_(t)) for f in FING))
        roll=max(0.0,(-0.475-G('oy',t)))/r if t>0.9 else 0.0; return dict(c=c,roll=-roll,tl=ax_(t))
    def update(st_,p): e.location=st_['c']; e.rotation_euler=(-st_['roll'],-st_['tl'],0)
    return dict(F=0.0,pose=pose,update=update,cam=tuple(OPT.get('ld_cam',((3.15,Y0-1.75,1.45),(0.0,Y0-0.36,0.84),30))))
@ex
def keg_load():
    # Keg_Load: tip the keg onto its side, lift it by the ends to the lap, take it on the forearms, stand up and carry it at the chest, roll it onto the platform
    e=group('keg'); r=0.165; h=0.25
    attach(cyl('kgb',(-h+0.05,0,0),(h-0.05,0,0),r-0.006,KEGM),e)
    for x in (-h+0.05,-0.085,0.085,h-0.05): attach(cyl('kgr',(x-0.012,0,0),(x+0.012,0,0),r,KEGM),e)
    for sx in (1,-1): attach(cyl('kgt',(sx*(h-0.05),0,0),(sx*h,0,0),r-0.008,KEGM),e); attach(cyl('kgi',(sx*(h-0.001),0,0),(sx*(h+0.001),0,0),r-0.030,GRAPH),e); attach(cyl('kgv',(sx*(h-0.02),0,0),(sx*(h+0.006),0,0),0.028,STEEL),e)
    return _barrel(e,r,h,0.90)
@ex
def sandbag_load():
    # Sandbag_Load: reach round the bag as far as possible, pull it high onto the chest, load it onto the platform
    bpy.ops.mesh.primitive_uv_sphere_add(radius=1.0,segments=48,ring_count=24); o=bpy.context.object; o.name='sack'; o.data.materials.append(SACK); r=0.165
    for v in o.data.vertices: x,y,z=v.co.x,v.co.y,v.co.z; q=(abs(x)**5+(math.hypot(y,z))**5)**(-1/5); a=math.atan2(z,y); w=1+0.028*math.sin(5*x+3*a)+0.018*math.sin(9*x-2*a); v.co=(x*q*0.265,y*q*r*w,z*q*r*w)
    bpy.ops.object.shade_smooth(); e=group('sackg'); attach(o,e)
    return _barrel(e,r+0.004,0.265,0.88,rnd=0.10,prim=('rectus femoris','vastus'),sec=LOADP+tuple(m for m in LOADS if m not in ('rectus femoris','vastus')))

def _press_body(t,PY,PZ,LN,CV,wx=0.19,NK=None,kx=0.45):
    reset(); ln=_keys(LN,t); rot('pelvis',R(ln),'X'); move('pelvis',(0,Y0+_keys(PY,t),_keys(PZ,t)))
    for b in ('spine1','spine2','spine3','chest'): rot(b,R(_keys(CV,t)),'X')
    rot('neck',R(_keys(NK,t) if NK else -0.35*ln),'X'); upd()
    for sgn,s in ((1,'L'),(-1,'R')): leg(s,sgn,(sgn*wx,Y0-0.03,0.068),(sgn*kx,-1,0.1),(sgn*0.24,-0.90,-0.36))
    upd()
@ex
def log_lift():
    # Log_Lift: log in front of the shins, neutral grip on the handles inside it; pull it to the lap, roll it up the chest, stand; dip and push press it overhead, the head comes through
    OPT.setdefault('pronfix',1); OPT.setdefault('hinge',1); activate(('clavicular part of&deltoid','acromial part of&deltoid'),('triceps brachii','pectoralis major','gluteus maximus','long head of biceps femoris','semitendinosus','rectus femoris','vastus','longissimus','iliocostalis','descending part of&trapezius','rectus abdominis'),through=ERECT)
    e=group('log'); r=0.125; LG=mat('logm',(0.42,0.27,0.13),0.75); LE=mat('loge',(0.60,0.45,0.27),0.8); GX=0.215
    attach(cyl('lgc',(-0.13,0,0),(0.13,0,0),r,LG),e)
    for sx in (1,-1):
        attach(cyl('lgo',(sx*0.30,0,0),(sx*0.62,0,0),r,LG),e); attach(cyl('lge',(sx*0.62,0,0),(sx*0.621,0,0),r-0.004,LE),e); attach(cyl('lgb',(sx*0.30,0,0),(sx*0.302,0,0),r-0.004,LE),e)
        for sz in (1,-1): attach(box('lgp',(sx*GX,0,sz*(r-0.012)),(0.19,0.10,0.020),LG),e)
        attach(cyl('lgh',(sx*GX,-0.085,0),(sx*GX,0.085,0),0.0155,STEEL),e); attach(cyl('lgs',(sx*0.62,0,0),(sx*0.76,0,0),0.024,STEEL),e)
        for j in range(2): attach(cyl('lgw',(sx*(0.632+j*0.032),0,0),(sx*(0.660+j*0.032),0,0),0.17,IRON),e)
    PY=[(0.0,0.24),(0.12,0.24),(0.26,0.25),(0.40,0.17),(0.54,0.045),(0.66,0.045),(0.74,0.05),(0.84,0.02),(1.0,0.015)]; PZ=[(0.0,0.50),(0.12,0.60),(0.26,0.44),(0.40,0.56),(0.54,0.795),(0.66,0.795),(0.74,0.700),(0.84,0.812),(1.0,0.810)]; LN=[(0.0,70),(0.12,56),(0.26,14),(0.40,2),(0.54,-7),(0.66,-8),(0.74,-5),(0.84,2),(1.0,4)]; CV=[(0.0,4),(0.12,4),(0.26,4),(0.40,0),(0.54,-3),(0.66,-3),(0.74,-2),(0.84,-0.5),(1.0,0)]
    OY=[(0.0,-0.25),(0.12,-0.275),(0.26,-0.235),(0.40,-0.235),(0.54,-0.215),(0.66,-0.215),(0.74,-0.215),(0.84,-0.18),(1.0,-0.02)]; OZ=[(0.0,0.172),(0.12,0.42),(0.26,0.66),(0.40,0.97),(0.54,1.275),(0.66,1.275),(0.74,1.182),(0.84,1.50),(1.0,1.872)]; NK=[(0.0,-24),(0.26,-10),(0.40,-14),(0.54,-16),(0.74,-16),(0.84,-12),(1.0,4)]; EL=[(0.0,0.0),(0.26,0.15),(0.42,1.0),(0.80,1.0),(1.0,0.4)]
    def pose(p):
        _press_body(p,PY,PZ,LN,CV,NK=NK,wx=0.135,kx=0.22); c=Vector((0,Y0+_keys(OY,p),_keys(OZ,p))); k=_keys(EL,p); g={}; A=[]
        for sgn,s in ((1,'L'),(-1,'R')):      # the log rolls with the forearms: its handles stay square to them, so the wrists never twist
            G=c+Vector((sgn*GX,0,0)); po=Vector((sgn*0.45,0.9,-0.3)).lerp(Vector((sgn*0.35,-0.55,-1.0)),k); arm(s,sgn,G,po,(-sgn,0,0),bar=(0,1,0),sq=0.02); fd=PB['hand'+s].head-PB['fore1'+s].head; a_=math.atan2(fd.y,-fd.z); A.append(a_ if a_<0.6 else a_-2*math.pi)
        th=(A[0]+A[1])/2; ax=Vector((0,math.cos(th),math.sin(th)))
        for sgn,s in ((1,'L'),(-1,'R')): G=c+Vector((sgn*GX,0,0)); g[s]=arm(s,sgn,G,Vector((sgn*0.45,0.9,-0.3)).lerp(Vector((sgn*0.35,-0.55,-1.0)),k),(-sgn,0,0),bar=tuple(ax),sq=0.02)
        c=(g['L']+g['R'])/2
        if OPT.get('gdbg'): print('LG %.2f'%p,'c',tuple(round(v,2) for v in c),'roll %.0f'%math.degrees(th),'leg',round((PB['footL'].head-PB['thighL'].head).length,3),'arm %.3f'%(PB['handL'].head-PB['upperL'].head).length,'sh',tuple(round(v,2) for v in _shmid()))
        return dict(c=c,th=th)
    def update(st_,p): e.location=st_['c']; e.rotation_euler=(st_['th'],0,0)
    return dict(F=0.0,pose=pose,update=update,cam=tuple(OPT.get('lg_cam',((2.45,Y0-2.55,1.50),(0.0,Y0-0.05,1.02),30))))

@ex
def circus_bell():
    # Circus_Bell: an oversized dumbbell with a thick handle between the feet; clean it with both hands to one shoulder, let go with the other hand, dip, drive and press it overhead leaning a little away
    OPT.setdefault('pronfix',1); OPT.setdefault('hinge',1); activate(('clavicular part of&deltoid&left','acromial part of&deltoid&left'),('triceps brachii left','gluteus maximus','long head of biceps femoris','semitendinosus','rectus femoris','vastus','longissimus','iliocostalis','descending part of&trapezius','flexor digitorum superficialis left','flexor digitorum profundus left'),through=ERECT)
    e=group('cbell'); hw=0.098; r=0.105; attach(cyl('cbh',(-hw,0,0),(hw,0,0),0.021,GRAPH),e)
    for sx in (1,-1): bpy.ops.mesh.primitive_uv_sphere_add(radius=r,segments=40,ring_count=20,location=(sx*(hw+r*0.82),0,0)); o=bpy.context.object; o.name='cbb'; o.data.materials.append(DBH); bpy.ops.object.shade_smooth(); attach(o,e); attach(cyl('cbc',(sx*hw,0,0),(sx*(hw+0.03),0,0),0.045,DBH),e)
    PY=[(0.0,0.22),(0.10,0.22),(0.26,0.06),(0.40,0.045),(0.56,0.03),(0.66,0.045),(0.77,0.01),(1.0,0.015)]; PZ=[(0.0,0.50),(0.10,0.54),(0.26,0.80),(0.40,0.765),(0.56,0.795),(0.66,0.705),(0.77,0.812),(1.0,0.805)]; LN=[(0.0,64),(0.10,60),(0.26,10),(0.40,4),(0.56,1),(0.66,3),(0.77,2),(1.0,3)]; CV=[(0.0,4),(0.10,4),(0.26,0),(0.56,-1),(1.0,0)]
    OX=[(0.0,0.0),(0.26,0.06),(0.42,0.215),(0.66,0.215),(0.77,0.235),(1.0,0.255)]; OY=[(0.0,-0.31),(0.10,-0.31),(0.26,-0.30),(0.34,-0.30),(0.44,-0.24),(0.55,-0.10),(0.66,-0.10),(0.77,-0.09),(1.0,-0.01)]; OZ=[(0.0,0.118),(0.10,0.25),(0.26,0.98),(0.34,1.24),(0.44,1.425),(0.56,1.455),(0.66,1.365),(0.77,1.62),(1.0,1.895)]; TW=[(0.0,0.0),(0.36,0.0),(0.54,1.0),(1.0,1.0)]; SD=[(0.0,0),(0.56,0),(0.77,4),(1.0,9)]
    def pose(p):
        _press_body(p,PY,PZ,LN,CV,wx=0.21); a=R(_keys(SD,p))
        for b,k in (('spine1',0.3),('spine2',0.35),('spine3',0.35)): rot(b,-a*k,'Y')
        upd(); w=_keys(TW,p); c=Vector((_keys(OX,p),Y0+_keys(OY,p),_keys(OZ,p))); th=w*math.pi/2; a0=Vector((math.cos(th),-math.sin(th),0.0)); up=smooth(max(0.0,min(1.0,(p-0.22)/0.20))); hs=0.046*(1-smooth(max(0.0,min(1.0,(p-0.24)/0.16))))
        po=Vector((0.5,0.7,-0.3)).lerp(Vector((0.55,-0.45,-1.0)),up).lerp(Vector((1.0,-0.25,-0.3)),smooth(max(0.0,(p-0.72)/0.28))); ax=a0
        for _ in range(2): gL=arm('L',1,c+ax*hs,po,tuple(-fd.cross(ax)) if _ else (0,1,-0.1),bar=tuple(ax),sq=0.02); fd=(PB['hand'+'L'].head-PB['fore1L'].head).normalized(); ax=(a0-fd*a0.dot(fd)).normalized()      # the palm turns with the forearm: back at the floor, forward at the shoulder, then the bell turns front to back
        gL=arm('L',1,c+ax*hs,po,tuple(-fd.cross(ax)),bar=tuple(ax),sq=0.02); rel=_keys([(0.0,0.0),(0.31,0.0),(0.50,1.0),(1.0,1.0)],p); sR=PB['upperR'].head.copy(); idle=sR+Vector((-0.24,-0.06,-0.43))
        def hold():
            pn=(0,1,-0.1)
            for _ in range(3): arm('R',-1,c-ax*0.046,(-0.8,0.5,-0.3),pn,bar=tuple(ax),sq=0.02); f_=(PB['handR'].head-PB['fore1R'].head).normalized(); pn=tuple(-f_.cross(ax))      # the palm turns with its own forearm
        def off(): arm('R',-1,idle,(-0.8,0.6,-0.3),(0.9,0.2,-0.2),curl=(0.25,0.25,0.25),grab=False)
        _mixarm('R',-1,hold,off,rel,(-0.10,-0.12,-0.04))
        if OPT.get('gdbg'): print('CB %.2f'%p,'c',tuple(round(v,2) for v in c),'missL %.3f'%(gL-c-ax*hs).length,'leg',round((PB['footL'].head-PB['thighL'].head).length,3),'armL %.3f R %.3f'%((PB['handL'].head-PB['upperL'].head).length,(PB['handR'].head-sR).length),'shL',tuple(round(v,2) for v in PB['upperL'].head))
        return dict(c=gL-ax*hs,ax=ax)
    def update(st_,p): _place_axes(e,st_['c'],st_['ax'],Vector((0,0,1)) if abs(st_['ax'].z)<0.9 else Vector((0,1,0)))
    return dict(F=0.0,pose=pose,update=update,cam=tuple(OPT.get('cb_cam',((1.85,Y0-2.85,1.50),(0.05,Y0-0.05,1.02),31))))

@ex
def sledgehammer_swings():
    # Sledgehammer_Swings: staggered stance in front of a tyre lying on the floor; raise the sledge, the upper hand slides to its head, swing it down, the hand slides back to the other one, strike the tyre, control the bounce
    OPT.setdefault('supmax',90); OPT.setdefault('pronfix',1); OPT.setdefault('hinge',1); activate(('rectus abdominis','external oblique','internal oblique'),('latissimus dorsi','clavicular part of&deltoid','acromial part of&deltoid','transverse part of&trapezius','rhomboid','flexor digitorum superficialis','gastrocnemius')); TY=Y0-1.12; TYR=mat('tyre',(0.022,0.022,0.024),0.85); LH=0.80
    for z in (0.075,0.185): bpy.ops.mesh.primitive_torus_add(major_radius=0.34,minor_radius=0.105,major_segments=64,minor_segments=20,location=(0,TY,z+0.02)); o=bpy.context.object; o.name='tyre'; o.data.materials.append(TYR); bpy.ops.object.shade_smooth()
    for i in range(28): a=2*math.pi*i/28; box('lug%d'%i,(0.432*math.cos(a),TY+0.432*math.sin(a),0.15),(0.035,0.050,0.20),TYR,rot_=(0,0,a+0.25),bev=0.008)
    e=group('sledge'); attach(cyl('slh',(0,0,-0.02),(0,0,LH),0.0155,mat('hick',(0.50,0.33,0.15),0.6)),e); attach(box('slk',(0,0,LH+0.005),(0.062,0.165,0.062),IRON,bev=0.010),e)
    PH=[(0.0,-19),(0.06,-12),(0.12,-19),(0.30,42),(0.46,118),(0.56,150),(0.66,120),(0.76,44),(0.845,-19),(0.90,-10),(0.95,-19)]; LX=[(0.0,0.0),(0.12,0.0),(0.30,-0.42),(0.46,-0.22),(0.58,0.0),(0.95,0.0)]; HY=[(0.0,-0.46),(0.12,-0.46),(0.30,-0.34),(0.46,-0.26),(0.56,-0.20),(0.66,-0.26),(0.76,-0.44),(0.845,-0.46),(0.95,-0.46)]; HZ=[(0.0,0.62),(0.12,0.62),(0.30,1.02),(0.46,1.50),(0.56,1.66),(0.66,1.70),(0.76,1.26),(0.845,0.62),(0.95,0.62)]; SL=[(0.0,0.105),(0.12,0.12),(0.30,0.40),(0.46,0.36),(0.60,0.17),(0.76,0.105),(0.95,0.105)]
    SQ=[(0.0,0.55),(0.12,0.52),(0.30,0.18),(0.46,0.04),(0.58,0.0),(0.70,0.10),(0.845,0.60),(0.95,0.58)]; HG=[(0.0,0.62),(0.12,0.58),(0.30,0.18),(0.46,-0.05),(0.58,-0.12),(0.70,0.12),(0.845,0.70),(0.95,0.66)]; base=_stand_body(SQ,HG,[(0.0,-10),(0.12,-10),(0.30,0),(0.46,8),(0.58,14),(0.70,2),(0.845,-14),(0.95,-12)],stag=0.40,wx=0.17,HL=[(0.0,0.6),(0.30,0.3),(0.58,0.7),(0.845,0.9),(0.95,0.7)]); TWZ=[(0.0,0),(0.12,0),(0.30,-14),(0.46,-8),(0.58,0),(0.95,0)]
    def pose(p):
        t=p%1.0; base(t); a=R(_per(TWZ,t)); rot('spine2',a*0.5,'Z'); rot('spine3',a*0.5,'Z'); upd(); ph=R(_per(PH,t)); lx=_per(LX,t); d=Vector((lx,-math.cos(ph),math.sin(ph))).normalized(); P=Vector((0.03+0.10*lx,Y0+_per(HY,t),_per(HZ,t))); up=smooth(max(0.0,min(1.0,(P.z-0.9)/0.6))); g={}
        n=Vector((1,0,0)).cross(d).normalized(); g['L']=arm('L',1,P,Vector((0.7,0.5,-0.4)).lerp(Vector((0.8,-0.5,0.1)),up),-n if n.z>0 else n,bar=tuple(-d),sq=0.02) if False else arm('L',1,P,tuple(Vector((0.7,0.5,-0.4)).lerp(Vector((0.8,-0.5,0.1)),up)),(-1,0.15,0),bar=tuple(d),sq=0.02)
        Q=P+d*_per(SL,t)
        for sgn,s,X_ in ((1,'L',P),(-1,'R',Q)):
            pn=(-sgn,0.15,0)
            for _ in range(3): g[s]=arm(s,sgn,X_,tuple(Vector((sgn*0.7,0.5,-0.4)).lerp(Vector((sgn*0.8,-0.5,0.1)),up)),pn,bar=tuple(d),sq=0.02); fd=(PB['hand'+s].head-PB['fore1'+s].head).normalized(); pn=tuple(fd.cross(d)*sgn)      # thumbs toward the hammer head in every frame
        if OPT.get('gdbg'): print('SH %.3f'%t,'P',tuple(round(v,2) for v in P),'head',tuple(round(v,2) for v in P+d*LH),'miss %.3f %.3f'%((g['L']-P).length,(g['R']-Q).length),'sh',tuple(round(v,2) for v in _shmid()),[(s,round((PB['foot'+s].head-PB['thigh'+s].head).length,3)) for s in 'LR'])
        return dict(P=P,d=d)
    def update(st_,p): _place_axes(e,st_['P']-st_['d']*0.045,(1,0,0),st_['d'])
    return dict(F=0.0,pose=pose,update=update,cam=tuple(OPT.get('sl_cam',((2.95,Y0-1.95,1.65),(0.0,Y0-0.42,1.10),26.5))))

@ex
def lunge_sprint():
    # Lunge_Sprint: Smith bar across the back of the shoulders; from a deep split lunge explode up, change the legs in the air, land in the lunge with the other leg in front
    OPT.setdefault('devmax',50); OPT.setdefault('hinge',1); activate(('rectus femoris','vastus'),('gluteus maximus','long head of biceps femoris','semitendinosus','semimembranosus','gastrocnemius','soleus','adductor magnus'),through=ERECT)
    bb=barbell(0.17,1.02,1); sl={sx:box('slide',(0,0,0),(0.07,0.09,0.12),STEEL) for sx in (1,-1)}; st0={}; FYF=-0.36; FYR=0.44
    HZ=[(0.0,0.475),(0.05,0.462),(0.15,0.66),(0.20,0.80),(0.28,0.865),(0.36,0.79),(0.43,0.60)]; SW=[(0.0,0.0),(0.175,0.0),(0.385,1.0),(0.50,1.0)]
    def pose(p):
        t=p%1.0; half=0 if t<0.5 else 1; u=t-0.5*half; pz=_per([(a+k,b) for k in (0,0.5) for a,b in HZ],t); q=smooth(max(0.0,min(1.0,(u-0.175)/0.21))); air=math.sin(math.pi*max(0.0,min(1.0,(u-0.175)/0.21)))
        def body(py):
            reset(); move('pelvis',(0,py,pz)); rot('pelvis',R(5+6*(1-min(1.0,(pz-0.46)/0.34))),'X'); rot('neck',R(-6),'X'); upd(); return (tf('chest')@Vector((0,0.045,1.395))).y
        if 'y' not in st0: st0['y']=body(Y0+0.04); _smith_frame(st0['y'])
        _bis(body,Y0-0.15,Y0+0.25,st0['y'],n=12); upd()
        for sgn,s in ((1,'L'),(-1,'R')):
            f0=(s=='L')==(half==0); y0,y1=(FYF,FYR) if f0 else (FYR,FYF); w=q; y=Y0+y0+(y1-y0)*w; fr=(1-w) if f0 else w; pit=-52*(1-fr)-26*air*0.6; lift=0.115*air+(0.05*air if not f0 else 0.0); _ball_leg(s,sgn,(sgn*0.115,y-0.13*fr+0.03*(1-fr),BZ0+0.003+lift),pit,x_out=0.06,pole=(0.12,-1,0.2*fr-0.35*(1-fr)),toe=(sgn*0.05,-1,0.0 if air<0.02 else -0.4))
        upd(); Tc=tf('chest'); c=Tc@Vector((0,0.045,1.395)); ax=(Tc.to_3x3()@Vector((1,0,0))).normalized()
        if OPT.get('gdbg'): print('LS %.3f'%t,'pz %.2f'%pz,'c',tuple(round(v,3) for v in c),[(s,round((PB['foot'+s].head-PB['thigh'+s].head).length,3),'kn %.2f'%PB['shin'+s].head.z) for s in 'LR'])
        return dict(g=_bar_back_arms(Tc,c,ax),c=c,ax=ax)
    def update(st_,p):
        place(bb,st_['c'],st_['ax'])
        for sx in (1,-1): sl[sx].location=(sx*0.66,st0['y'],st_['c'].z)
    return dict(F=0.0,pose=pose,update=update,cam=tuple(OPT.get('ls_cam',((3.05,Y0-1.85,1.35),(0.0,Y0+0.02,0.92),31))))

@ex
def cable_judo_flip():
    # Cable_Judo_Flip: side to a low pulley, wide stance, the rope over the near shoulder, both fists hold it at the collarbone; turn away from the pulley like in a judo throw, shift the weight and crunch forward, pulling the cable down
    OPT.setdefault('pronfix',1); OPT.setdefault('hinge',1); activate(('rectus abdominis','external oblique','internal oblique'),('latissimus dorsi','gluteus medius','gluteus maximus','clavicular part of&deltoid','pectoralis major','adductor magnus')); st,pp=_side_tower(1,Y0+0.10,0.16,X=1.42); cb=_tube('jcab',0.0045,CAB); rp=_tube('jrope',0.0135,mat('ropem',(0.05,0.05,0.055),0.8)); L0=[None]
    TW=[(0.0,-34),(0.30,-52),(0.62,-88),(1.0,-104)]; HX=[(0.0,0.09),(0.35,0.03),(0.7,-0.08),(1.0,-0.10)]; HY=[(0.0,0.03),(0.5,0.03),(1.0,0.06)]; HZ=[(0.0,0.755),(0.35,0.755),(0.62,0.745),(1.0,0.70)]; LN=[(0.0,2),(0.30,8),(0.55,18),(0.75,32),(1.0,46)]; CV=[(0.0,0),(0.5,3),(0.75,7),(1.0,10)]
    def pose(p):
        a=R(_keys(TW,p)); l=R(_keys(LN,p)); reset(); move('pelvis',(_keys(HX,p),Y0+_keys(HY,p),_keys(HZ,p))); rot('pelvis',a*0.62,'Z'); fw=Matrix.Rotation(a*0.62,3,'Z')@Vector((1,0,0)); rot('pelvis',l*0.6,fw); upd()
        for b in ('spine1','spine2','spine3','chest'): d=(PB[b].tail-PB[b].head).normalized(); rot(b,a*0.38/4,d); upd(); T3=tf(b).to_3x3(); rot(b,R(_keys(CV,p))+l*0.1,(T3@Vector((1,0,0))).normalized())
        upd(); 
        for sgn,s in ((1,'L'),(-1,'R')): h=max(0.0,(p-0.35)/0.65) if s=='L' else 0.0; yw=(-a*0.72)*(smooth(min(1.0,p/0.75))); px=Matrix.Rotation(-yw,3,'Z')@Vector((0,-1,0)); b=Vector((sgn*0.36,Y0-0.03,0))+px*0.115; f=-38*smooth(h); fd=Matrix.Rotation(-yw,3,'Z')@Vector((sgn*0.16,-math.cos(-R(f)),-math.sin(-R(f))-0.38*(1-smooth(h)))); fd=fd.normalized(); leg(s,sgn,Vector((b.x,b.y,BZ0+0.002))-fd*PB['foot'+s].bone.length,tuple(px+Vector((sgn*0.3,0,0.15))),tuple(fd)); aim('toe'+s,tuple(px))
        upd(); T=tf('chest'); T3=T.to_3x3(); top=T@Vector((0.092,-0.030,1.462)); bk=T@Vector((0.120,0.075,1.330)); M=T@Vector((0.058,-0.235,1.365)); N=T@Vector((0.036,-0.262,1.275)); dr=(M-N).normalized(); X=(T3@Vector((1,0,0))); X=(X-dr*X.dot(dr)).normalized(); g={}      # the rope lies over the left shoulder all the time, both fists hold it in front of the collarbone: the trunk does the work
        for sgn,s,q in ((1,'L',M),(-1,'R',N)): g[s]=arm(s,sgn,q,T3@Vector((sgn*0.45,-0.25,-1.0)),tuple(-X*sgn),bar=tuple(dr),sq=0.02)
        if OPT.get('gdbg'): print('JF %.2f'%p,'miss',[round((g[s]-q).length,3) for s,q in (('L',M),('R',N))],[(s,round((PB['foot'+s].head-PB['thigh'+s].head).length,3)) for s in 'LR'])
        return dict(M=M,N=N,dr=dr,top=top,bk=bk)
    def update(st_,p):
        v=(pp-st_['bk']).normalized(); J=st_['bk']+v*0.20; _set_tube(rp,[st_['N']-st_['dr']*0.09,st_['N'],st_['M']+st_['dr']*0.03,st_['top'],st_['bk'],J],rnd=0.05); _set_tube(cb,[J-v*0.01,pp],rnd=0.02); L=(pp-J).length
        if L0[0] is None: L0[0]=L
        st.set(max(0.0,(L-L0[0])*1.0))
    return dict(F=0.0,pose=pose,update=update,cam=tuple(OPT.get('jf_cam',((-0.95,Y0-3.55,1.45),(0.22,Y0+0.0,0.92),30))))

@ex
def power_stairs():
    # Power_Stairs: feet wide, both hands on the handle of the weight, head and chest up; drive through the heels, extend the hips, lean back and swing the weight up onto the stair, the legs help to push it on
    OPT.setdefault('pronfix',1); OPT.setdefault('hinge',1); activate(('long head of biceps femoris','semitendinosus','semimembranosus'),('gluteus maximus','longissimus','iliocostalis','rectus femoris','vastus','adductor magnus','descending part of&trapezius','gastrocnemius','clavicular part of&deltoid'),through=ERECT); HS=0.42; ys=Y0-0.40
    for i in range(2): box('stp%d'%i,(0,ys-0.27-0.54*i,HS*(i+1)/2),(1.15,0.54,HS*(i+1)),BOXM,bev=0.012)
    e=group('pwt'); attach(cyl('pwb',(0,0,0.0),(0,0,0.045),0.150,IRON),e); [attach(cyl('pwp%d'%j,(0,0,0.045+0.045*j),(0,0,0.085+0.045*j),0.140,IRON),e) for j in range(3)]; attach(cyl('pws',(0,0,0.17),(0,0,0.36),0.022,STEEL),e); attach(cyl('pwh',(-0.105,0,0.375),(0.105,0,0.375),0.0165,STEEL),e)
    PY=[(0.0,0.21),(0.10,0.21),(0.34,0.07),(0.52,-0.03),(0.70,-0.01),(0.82,-0.01),(1.0,0.02)]; PZ=[(0.0,0.560),(0.10,0.575),(0.34,0.765),(0.52,0.785),(0.70,0.770),(1.0,0.745)]; LN=[(0.0,48),(0.10,46),(0.34,8),(0.52,-13),(0.70,6),(0.82,22),(1.0,27)]; CV=[(0.0,1),(0.34,0),(0.52,-2.5),(0.70,1),(1.0,3)]
    WYK=[(0.0,-0.10),(0.10,-0.10),(0.34,-0.135),(0.52,-0.36),(0.62,-0.50),(0.74,-0.57),(1.0,-0.585)]; WZ=[(0.0,0.0),(0.10,0.02),(0.34,0.335),(0.52,0.525),(0.62,0.550),(0.74,0.455),(0.82,HS),(1.0,HS)]; TL=[(0.0,0),(0.34,4),(0.52,26),(0.64,20),(0.78,0),(1.0,0)]
    def pose(p):
        _press_body(p,PY,PZ,LN,CV,wx=0.31); a=R(_keys(TL,p)); c=Vector((0,Y0+_keys(WYK,p),_keys(WZ,p)+0.002)); u=Vector((0,math.sin(a),math.cos(a))); H=c+u*0.375; g={}
        for sgn,s in ((1,'L'),(-1,'R')): g[s]=arm(s,sgn,H+Vector((sgn*0.050,0,0)),(sgn*0.95,0.25,-0.15),tuple(Vector((0,math.cos(a),-math.sin(a)))),bar=(1,0,0),sq=0.02)
        m=(g['L']+g['R'])/2-H
        if OPT.get('gdbg'): print('PW %.2f'%p,'H',tuple(round(v,2) for v in H),'miss %.3f'%m.length,'leg',round((PB['footL'].head-PB['thighL'].head).length,3),'sh',tuple(round(v,2) for v in _shmid()))
        return dict(c=c+m,u=u)
    def update(st_,p): _place_axes(e,st_['c'],(1,0,0),st_['u'])
    return dict(F=0.0,pose=pose,update=update,cam=tuple(OPT.get('pw_cam',((2.95,Y0-2.05,1.50),(0.0,Y0-0.38,0.86),29))))
