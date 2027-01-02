# batch 66: travelling exercises on a scrolling track: walking lunge, monster walk, trail run, bicycle, inchworm, wind sprints (hanging), frog hops, yoke walk, rickshaw carry, fast skipping.  Cyclic
TRACK=mat('track',(0.115,0.17,0.20),0.9); TLINE=mat('tkline',(0.62,0.66,0.68),0.8); DIRT=mat('dirt',(0.30,0.215,0.14),0.95); ROCK=mat('rock',(0.33,0.32,0.30),0.9); GRASS=mat('grass',(0.14,0.22,0.07),0.95); TZ=0.012

def _track(SP,gap=0.45,w=1.10,y0=-1.75,y1=1.35):
    """a strip of turf with cross lines that move back by SP per cycle; returns set(u), u = distance covered / SP"""
    box('trk',(0,Y0+(y0+y1)/2,TZ/2),(w,y1-y0,TZ),TRACK,bev=0.004); m=max(1,round(SP/gap)); g=SP/m; n=int((y1-y0)/g)+2; ln=[box('tkl%d'%i,(0,0,-1),(w-0.06,0.022,0.002),TLINE,bev=0.0005) for i in range(n)]
    def scr(u):
        for i,o in enumerate(ln): y=Y0+y0+(i*g+SP*u)%(n*g); o.location=(0,y,TZ+0.0006 if Y0+y0+0.03<y<Y0+y1-0.03 else -1)
    return scr

def _trail_ground(SP):
    """a dirt path with stones and grass tufts at its edges, the pattern repeats every SP metres"""
    import random; rd=random.Random(7); box('dirt',(0,Y0-0.20,0.004),(1.15,3.5,0.016),DIRT,bev=0.005); it=[]
    for k in range(9):
        x=rd.choice((-1,1))*rd.uniform(0.30,0.62); y=rd.uniform(0,SP); a=rd.uniform(0.018,0.05); kind=rd.random()
        for c in range(4):
            bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=2,radius=1.0); o=bpy.context.object; o.name='stone'; o.scale=(a*1.25,a,a*0.6); o.rotation_euler=(0,0,k*1.3); o.data.materials.append(ROCK); it.append((o,x,y+c*SP,a*0.25))
    for k in range(10):
        x=(1 if k%2 else -1)*rd.uniform(0.50,0.68); y=rd.uniform(0,SP)
        for c in range(4):
            e=group('tuft')
            for j in range(5): an=j*1.26; attach(cyl('blade',(0,0,0),(0.030*math.cos(an),0.030*math.sin(an),0.055+0.012*(j%3)),0.0035,GRASS),e)
            it.append((e,x,y+c*SP,0.0))
    def scr(u):
        for o,x,y,z in it: yy=Y0-1.90+(y+SP*u)%(4*SP); o.location=(x,yy,z+0.011 if yy<Y0+1.5 else -1)
    return scr

def _walk(YF,TR,sf,x,pz,bob,lean,lift=1.0,heel=14,push=44,turn=5,zt=TZ):
    """walking legs for a scrolling floor: ball of the foot at YF (m from Y0) at touchdown, TR metres of stance over sf of the cycle; returns pose(t) and the distance per cycle"""
    yT=YF+TR; sw=1-sf; YK=[(i*sf/6,YF+TR*i/6) for i in range(7)]+[(sf+sw*0.30,yT-0.39*TR),(sf+sw*0.60,yT-0.89*TR),(sf+sw*0.85,yT-1.06*TR)]
    ZK=[(0.0,0.0022*heel),(0.07,0.0),(sf*0.35,0.0),(sf*0.7,0.0),(sf,0.004),(sf+sw*0.25,0.035*lift),(sf+sw*0.5,0.045*lift),(sf+sw*0.8,0.080*lift)]; PK=[(0.0,heel),(0.09,0),(sf*0.42,0),(sf*0.68,-3),(sf*0.88,-push*0.48),(sf+0.02,-push),(sf+sw*0.36,-push*0.65),(sf+sw*0.65,0),(sf+sw*0.86,heel)]
    def go(t):
        c=math.cos(4*math.pi*(t-0.30)); w=math.cos(2*math.pi*t); reset(); move('pelvis',(0.012*math.sin(2*math.pi*t),Y0-0.02,zt+pz+bob*c)); rot('pelvis',R(lean),'X'); rot('pelvis',R(-turn*w),'Z'); rot('spine2',R(turn*w),'Z'); rot('neck',R(-lean*0.8),'X')
        for sgn,s,ph in ((1,'L',0.0),(-1,'R',0.5)):
            u=(t+ph)%1.0; f=_per(PK,u); tw=1.0 if u<sf else max(0.0,1-(u-sf)/0.12); a=-R(f); own=Vector((sgn*0.06,-math.cos(a),-math.sin(a))); _ball_leg(s,sgn,(sgn*x,Y0+_per(YK,u),zt+BZ0+max(0.0,_per(ZK,u))),f,pole=(0.14,-1,0.25),toe=tuple(own.lerp(Vector((sgn*0.06,-1,0)),tw) if f<0 else own))
        upd(); return w
    return go,TR/sf

def _hands_head(k=1.0):
    Th=tf('head')
    for sgn,s in ((1,'L'),(-1,'R')): arm(s,sgn,Th@Vector((sgn*0.065,0.085,1.555)),(Th.to_3x3()@Vector((sgn*1.0,-0.25,0.15))),Th.to_3x3()@Vector((-sgn*0.3,-1.0,0.0)),grab=False)

@ex
def bodyweight_walking_lunge():
    # Bodyweight_Walking_Lunge: hands on the hips; step forward, sink until the back knee almost touches the floor, push through the front heel and bring the back foot through to standing; other leg
    OPT.setdefault('hinge',1); OPT.setdefault('wh_z',0.185); OPT.setdefault('wh_y',0.02); activate(CARDP,CARDS); S=OPT.get('wl_s',0.76); scr=_track(2*S,gap=0.38)
    FL=[(0.0,0.0),(0.05,0.0),(0.34,1.0),(1.0,1.0)]; LL=[(0.0,0.0),(0.05,0.0),(0.19,1.0),(0.34,0.0),(1.0,0.0)]; FR=[(0.0,0.0),(0.58,0.0),(0.93,1.0),(1.0,1.0)]; LR=[(0.0,0.0),(0.58,0.0),(0.76,1.0),(0.93,0.0),(1.0,0.0)]; BF=[(0.0,0.0),(0.42,0.50),(0.52,0.50),(0.95,1.0),(1.0,1.0)]; DZ=[(0.0,0.0),(0.10,0.02),(0.44,1.0),(0.52,1.0),(0.88,0.0),(1.0,0.0)]; HR=[(0.0,0.0),(0.12,0.0),(0.42,1.0),(0.62,1.0),(0.92,0.0),(1.0,0.0)]
    def pose(p):
        t=p%1.0; half=0 if t<0.5 else 1; u=(t*2)%1.0; q=_keys(DZ,u); W=S*(half+u); wb=S*(half+_keys(BF,u)); reset(); yb=Y0-0.02-(wb-W); move('pelvis',(0,yb,TZ+0.806-OPT.get('wl_d',0.335)*q)); rot('pelvis',R(3+3*q),'X'); rot('neck',R(-3),'X')
        for sgn,s in ((1,'L'),(-1,'R')):
            lead=(s=='L')==(half==0); w=S*(half+_keys(FL if lead else FR,u)); z=(0.075*_keys(LL,u) if lead else 0.085*_keys(LR,u)); f=(-14*_keys(LL,u)*(1 if u<0.2 else -0.8) if lead else -58*_keys(HR,u)); a=-R(f); tw=0.0 if lead else 1-_keys(LR,u); own=Vector((sgn*0.05,-math.cos(a),-math.sin(a)))
            _ball_leg(s,sgn,(sgn*0.105,Y0-0.150-(w-W),TZ+BZ0+z+(0.0 if lead else 0.009*_keys(HR,u))),f,pole=(0.08,-1,0.2 if lead else -0.25*q),toe=tuple(own.lerp(Vector((sgn*0.05,-1,0)),tw) if f<0 else own))
        upd(); _waist_hand('L',1); _waist_hand('R',-1)
        if OPT.get('gdbg'): print('WL %.3f'%t,[(s,round((PB['foot'+s].head-PB['thigh'+s].head).length,3),'kn',round(PB['shin'+s].head.z,3)) for s in 'LR'])
        return dict(u=W/(2*S))
    return dict(F=0.0,pose=pose,update=lambda st_,p: scr(st_['u']),cam=tuple(OPT.get('wl_cam',((2.90,Y0-1.65,1.25),(0.0,Y0-0.05,0.80),36))))

def _leg_loop(o,fr,bone,rad,front=1.0):
    """a rubber loop round both legs at the share fr of the bone"""
    c={s:PB[bone+s].head.lerp(PB[bone+s].tail,fr) for s in 'LR'}; P=[]
    for sgn,s in ((1,'L'),(-1,'R')):
        ang=(-90,-35,20,65,90) if sgn>0 else (90,115,160,215,270); P+=[c[s]+Vector((sgn*rad*0.0+math.cos(R(a_))*rad*(1 if sgn>0 else 1),math.sin(R(a_))*rad,0)) for a_ in ang]
    _set_tube(o,P,closed=True,rnd=0.02)

@ex
def monster_walk():
    # Monster_Walk: a band around the ankles and one above the knees, feet at least shoulder width all the time, short steps forward in a quarter squat
    OPT.setdefault('hinge',1); activate(('gluteus medius','tensor fasciae latae','gluteus minimus'),('gluteus maximus','rectus femoris','vastus')); go,SP=_walk(-0.300,0.24,0.64,0.225,0.715,0.006,14,lift=0.75,heel=5,push=20,turn=3); scr=_track(SP,gap=0.38); b1=_tube('mwa',0.008,BANDM); b2=_tube('mwk',0.008,BANDM)
    def pose(p):
        t=p%1.0; go(t); _waist_hand('L',1); _waist_hand('R',-1); return dict(t=t)
    def update(st_,p): scr(st_['t']); _leg_loop(b1,0.84,'shin',0.052); _leg_loop(b2,0.80,'thigh',0.083)
    return dict(F=0.0,pose=pose,update=update,cam=tuple(OPT.get('mw_cam',((1.75,Y0-2.75,1.25),(0.0,Y0-0.05,0.80),37))))

@ex
def trail_running_walking():
    # Trail_Running_Walking: easy running on a dirt path with stones and grass
    return _gait_tm('jog',trail=True)

@ex
def bicycling():
    # Bicycling: a road bicycle seen from the side, saddle high enough for an almost straight leg at the bottom, hands on the bars, wheels and road lines move together
    OPT.setdefault('hinge',1); OPT.setdefault('pronfix',1); activate(CARDP,CARDS); SY=Y0+0.17; SZ=0.888; C=Vector((0,Y0-0.13,0.29)); r=0.165; WR=0.335; HB=Vector((0,Y0+0.30,WR)); HF=Vector((0,Y0-0.76,WR)); FR=mat('bframe',(0.03,0.16,0.42),0.25,0.2); TIRE=mat('tire',(0.02,0.02,0.022),0.8)
    pos_,put_=None,None; cr={s:cyl('crk'+s,(0,0,0),(0,0,1),0.011,STEEL) for s in 'LR'}; pd={s:box('ped'+s,(0,0,0),(0.09,0.085,0.018),GRIPM,bev=0.003) for s in 'LR'}; cyl('cax',(-0.075,C.y,C.z),(0.075,C.y,C.z),0.018,STEEL); cyl('chr',(0.040,C.y,C.z),(0.045,C.y,C.z),0.095,STEEL); cyl('cog',(0.040,HB.y,HB.z),(0.045,HB.y,HB.z),0.038,STEEL)
    for dz in (0.095,-0.095): beam('chain',(0.0425,C.y,C.z+dz),(0.0425,HB.y,HB.z+dz*0.40),0.006,GRAPH)
    ST=Vector((0,SY+0.03,SZ-0.04)); SJ=C.lerp(ST,0.72); HT=Vector((0,Y0-0.555,0.86)); HL=Vector((0,Y0-0.595,0.72)); H=Vector((0,Y0-0.50,1.13)); beam('fst',C,ST,0.026,FR); beam('ftt',SJ,HT,0.032,FR); beam('fdt',C,HL,0.040,FR); beam('fht',HL,HT+Vector((0,0.008,0.05)),0.040,FR); beam('fstem',HT,Vector((0,Y0-0.535,1.09)),0.028,STEEL); beam('fstm2',(0,Y0-0.535,1.09),H,0.026,STEEL); cyl('hbar',H+Vector((-0.24,0,0)),H+Vector((0.24,0,0)),0.0155,GRIPM)
    for sx in (1,-1): beam('fcs',C+Vector((sx*0.022,0,0)),HB+Vector((sx*0.048,0,0)),0.016,FR); beam('fss',SJ+Vector((sx*0.02,0,0)),HB+Vector((sx*0.048,0,0)),0.014,FR); beam('ffk',HL+Vector((sx*0.034,0.0,-0.02)),HF+Vector((sx*0.042,0,0)),0.020,FR)
    box('bsad',(0,SY-0.01,SZ-0.015),(0.10,0.26,0.05),PAD,bev=0.022); box('bsadr',(0,SY+0.09,SZ-0.012),(0.19,0.10,0.055),PAD,bev=0.026)
    wh=[]
    for hub in (HB,HF):
        e=group('wheel'); bpy.ops.mesh.primitive_torus_add(major_radius=WR-0.017,minor_radius=0.017,major_segments=72,minor_segments=12,rotation=(0,math.pi/2,0)); o=bpy.context.object; o.name='tire'; o.data.materials.append(TIRE); bpy.ops.object.shade_smooth(); attach(o,e)
        bpy.ops.mesh.primitive_torus_add(major_radius=WR-0.042,minor_radius=0.010,major_segments=72,minor_segments=8,rotation=(0,math.pi/2,0)); o=bpy.context.object; o.name='rim'; o.data.materials.append(STEEL); bpy.ops.object.shade_smooth(); attach(o,e); attach(cyl('hub',(-0.035,0,0),(0.035,0,0),0.020,STEEL),e)
        for k in range(5):
            for d in (-0.10,0.10): a=2*math.pi*k/5+d; attach(cyl('spk',(0.012 if d>0 else -0.012,0.015*math.cos(a),0.015*math.sin(a)),(0,(WR-0.045)*math.cos(a),(WR-0.045)*math.sin(a)),0.0035,STEEL),e)
        e.location=hub; wh.append(e)
    TURN=1.4; SP=TURN*2*math.pi*WR; scr=_track(SP,gap=0.60,w=0.80,y0=-1.70,y1=1.45)
    def pos(t): return {s:C+Vector((sgn*0.115,-r*math.sin(2*math.pi*t+(0 if s=='L' else math.pi)),r*math.cos(2*math.pi*t+(0 if s=='L' else math.pi)))) for sgn,s in ((1,'L'),(-1,'R'))}
    def pose(p):
        t=p%1.0; reset(); rot('pelvis',R(16),'X'); move('pelvis',(0,SY-0.015,SZ+0.105)); spine(9); rot('neck',R(-20),'X'); rot('pelvis',R(1.5*math.sin(2*math.pi*t)),'Y'); tl=_cycle_legs(pos(t),t,r,-10,9,0.115); upd(); g={}
        for sgn,s in ((1,'L'),(-1,'R')): g[s]=arm(s,sgn,H+Vector((sgn*0.18,0,0)),(sgn*0.6,0.5,-0.6),(0,-0.4,-1),bar=(1,0,0),sq=0.03)
        return dict(t=t,tl=tl,g=g)
    def update(st_,p):
        t=st_['t']; P=pos(t); scr(t)
        for sgn,s in ((1,'L'),(-1,'R')): setcyl(cr[s],Vector((sgn*0.070,C.y,C.z)),Vector((sgn*0.070,P[s].y,P[s].z))); pd[s].location=P[s]; pd[s].rotation_euler=(R(-st_['tl'][s]),0,0)
        for e in wh: e.rotation_euler=(2*math.pi*TURN*t,0,0)
    return dict(F=0.0,pose=pose,update=update,cam=tuple(OPT.get('bc_cam',((3.15,Y0-1.20,1.25),(0.0,Y0-0.18,0.84),35))))

@ex
def inchworm():
    # Inchworm: legs straight, hands on the floor in front of the feet; walk the hands out to a push-up position, then walk the feet up to the hands in small steps
    OPT.setdefault('pronfix',1); activate(('long head of biceps femoris','semitendinosus','semimembranosus'),('gastrocnemius','soleus','gluteus maximus','longissimus','iliocostalis','rectus abdominis','clavicular part of&deltoid')); D0=0.36; D1=1.24; S=D1-D0; NH=8; NF=12; T1=0.43; T2=0.45; scr=_track(S,gap=0.44)
    def slot(u,n,k0):      # moves of one limb: it owns every second slot; returns (share of the way done, lift)
        x=u*n; d=0.0; l=0.0
        for k in range(k0,n,2):
            v=max(0.0,min(1.0,x-k)); d+=smooth(v); l=max(l,math.sin(math.pi*v))
        return d/(n/2),l
    def pose(p):
        t=p%1.0; uh=min(1.0,t/T1); uf=max(0.0,min(1.0,(t-T2)/(1-T2-0.02))); h={s:slot(uh,NH,k) for k,s in ((0,'L'),(1,'R'))}; f={s:slot(uf,NF,k) for k,s in ((0,'R'),(1,'L'))}; mh=(h['L'][0]+h['R'][0])/2; mf=(f['L'][0]+f['R'][0])/2; W=S*t; D=D0+S*(mh-mf); k=max(0.0,min(1.0,(D-0.62)/0.60)); k=smooth(k); ft=-3-62*k
        yv=lambda w: Y0+0.42-(w-W)      # world distance -> view y
        lf=PB['footL'].bone.length; fv=Vector(_foot_vec(1,ft,0.0)).normalized(); dfe=f['L'][0]-f['R'][0]; mr=mf-0.5*math.sqrt(dfe*dfe+0.0016)+0.02; A=Vector((0,yv(S*mr),TZ+BZ0))-fv*lf; be=R(12*(1-(D-D0)/S)); Hn=Vector((0,yv(D0+S*mh),TZ+0.035)); Sh=Hn+Vector((0,math.sin(be),math.cos(be)))*OPT.get('iw_a',0.545); L1=OPT.get('iw_l',0.738); L2=0.507
        d=Sh-A; dl=min(d.length,L1+L2-0.004); x=(L1*L1-L2*L2+dl*dl)/(2*dl); hh=math.sqrt(max(0.0,L1*L1-x*x)); e1=d.normalized(); e2=Vector((0,e1.z,-e1.y)); e2=e2 if e2.z>0 else -e2; Hp=A+e1*x+e2*hh; tr=(Sh-Hp).normalized(); th=math.atan2(-tr.y,tr.z)
        reset(); rot('pelvis',th,'X'); move('pelvis',Hp); upd(); hm=(PB['thighL'].head+PB['thighR'].head)/2; move('pelvis',PB['pelvis'].head+Vector((0,Hp.y-hm.y,Hp.z-hm.z))); upd(); rot('neck',R(-28+10*k),'X')
        for sgn,s in ((1,'L'),(-1,'R')):
            fz=0.026*f[s][1]; _ball_leg(s,sgn,(sgn*0.075,yv(S*f[s][0]),TZ+BZ0+0.005+fz),ft-6*f[s][1],x_out=0.03,pole=(0.05,-1,0.3),toe=(sgn*0.03,-1,0.0))
        upd(); g={}
        for sgn,s in ((1,'L'),(-1,'R')):
            w=Vector((sgn*0.20,yv(D0+S*h[s][0])+0.055,TZ+0.026+0.060*h[s][1])); g[s]=arm(s,sgn,w,(sgn*0.7,0.9,0.1),(0,1,0),curl=FLAT,grab=False); _orient(s,Vector((-sgn*0.05,-1,-0.05-0.35*h[s][1])),Vector((0,0,-1)))
        if OPT.get('gdbg'): print('IW %.3f D %.2f th %.0f'%(t,D,math.degrees(th)),'hip',round(Hp.z,2),[(s,round((PB['foot'+s].head-PB['thigh'+s].head).length,3),round((PB['fore3'+s].tail-PB['upper'+s].head).length,3)) for s in 'LR'])
        return dict(t=t)
    return dict(F=0.0,pose=pose,update=lambda st_,p: scr(st_['t']),cam=tuple(OPT.get('iw_cam',((2.95,Y0-1.75,1.25),(0.0,Y0-0.12,0.42),37))))

@ex
def wind_sprints():
    # Wind_Sprints: hanging from a bar, the knees are driven up in turn, one rises while the other goes down, the body does not swing
    BZ=2.48; _pullbar(BZ); OPT.setdefault('hinge',1); activate(('rectus abdominis','iliacus','psoas'),('rectus femoris','external oblique','tensor fasciae'))
    def pose(p):
        t=p%1.0; k={'L':(1-math.cos(2*math.pi*t))/2,'R':(1+math.cos(2*math.pi*t))/2}; k={s:v**1.25 for s,v in k.items()}; pz=BZ-0.62-0.507-0.02; py=Y0
        for it in range(4):
            reset(); move('pelvis',(0,py,pz)); rot('pelvis',R(-5),'X'); rot('pelvis',R(3*(k['L']-k['R'])),'Y'); rot('neck',R(-4),'X'); g={}
            for sgn,s in ((1,'L'),(-1,'R')):
                e=k[s]; a=R(2+100*e); b=R(8+92*e); aim('thigh'+s,(sgn*0.04,-math.sin(a),-math.cos(a))); aim('shin'+s,(0,-math.sin(a-b),-math.cos(a-b))); aim('foot'+s,(0,-math.sin(a-b+R(62)),-math.cos(a-b+R(62)))); g[s]=arm(s,sgn,(sgn*0.27,Y0-0.02,BZ),(sgn*1,0.2,-0.3),(0,-1,0),bar=(1,0,0))
            d=Vector((0,Y0-0.02,BZ))-(g['L']+g['R'])/2; d.x=0
            if d.length<0.002: break
            pz+=d.z; py+=d.y
        return dict(g=g)
    return dict(F=0.0,pose=pose,update=lambda st_,p:None,cam=((2.85,Y0-2.45,1.70),(0.0,Y0,1.42),35))

@ex
def frog_hops():
    # Frog_Hops: hands behind the head, deep squat with the torso upright; jump forward low and long, absorb the landing into the next squat
    OPT.setdefault('hinge',1); OPT.setdefault('pronfix',1); activate(CARDP,CARDS); S=OPT.get('fh_s',0.78); scr=_track(S,gap=0.39)
    PZ=[(0.0,1.0),(0.12,1.0),(0.40,-0.10),(0.53,-0.42),(0.66,0.05),(0.90,1.0),(1.0,1.0)]; BF=[(0.0,0.0),(0.16,0.0),(0.40,0.24),(0.66,0.90),(0.82,1.0),(1.0,1.0)]; FF=[(0.0,0.0),(0.40,0.0),(0.665,1.0),(1.0,1.0)]; HL=[(0.0,0.0),(0.24,0.0),(0.40,1.0),(0.60,0.25),(0.68,0.0),(1.0,0.0)]
    def pose(p):
        t=p%1.0; q=_keys(PZ,t); W=S*t; wb=S*_keys(BF,t); wf=S*_keys(FF,t); v=(t-0.40)/0.265; lf=0.15*4*v*(1-v) if 0<v<1 else 0.0; hl=_keys(HL,t); qq=max(0.0,q); reset(); move('pelvis',(0,Y0+0.10-(wb-W)+0.14*qq,TZ+0.815-0.345*q)); rot('pelvis',R(5+26*qq+6*hl),'X'); rot('chest',R(-8*qq),'X'); rot('neck',R(-14*qq-4),'X')
        for sgn,s in ((1,'L'),(-1,'R')): f=-52*hl; a=-R(f); own=Vector((sgn*0.22,-math.cos(a),-math.sin(a))); _ball_leg(s,sgn,(sgn*0.225,Y0-0.06-(wf-W),TZ+BZ0+lf),f,x_out=0.30,pole=(0.42,-1,0.15),toe=tuple(own.lerp(Vector((sgn*0.25,-1,0)),1.0 if lf<=0 else 0.3)))
        upd(); _hands_head()
        if OPT.get('gdbg'): print('FH %.3f'%t,[(s,round((PB['foot'+s].head-PB['thigh'+s].head).length,3)) for s in 'LR'])
        return dict(t=t)
    return dict(F=0.0,pose=pose,update=lambda st_,p: scr(st_['t']),cam=tuple(OPT.get('fh_cam',((2.80,Y0-1.85,1.30),(0.0,Y0+0.02,0.84),35))))

@ex
def yoke_walk():
    # Yoke_Walk: the crossbar of a loaded frame lies on the upper back, hands steady the side posts, chest up, short quick steps, the frame stays just off the floor
    OPT.setdefault('hinge',1); OPT.setdefault('pronfix',1); activate(CARDP,CARDS[:4]+('longissimus','iliocostalis','rectus abdominis','gluteus medius','gastrocnemius'),through=ERECT); go,SP=_walk(-0.325,0.34,0.62,0.115,0.795,0.007,9,lift=0.8,heel=8,push=34,turn=3); scr=_track(SP,gap=0.55,w=1.75); e=group('yoke'); XP=0.60
    attach(cyl('ybar',(-XP,0,0),(XP,0,0),0.030,GRAPH),e); attach(cyl('ypad',(-0.24,0,0),(0.24,0,0),0.042,PAD),e)
    for sx in (1,-1):
        attach(box('ypost',(sx*XP,0,-0.50),(0.065,0.065,1.70),STEEL),e); attach(box('ysk',(sx*XP,0,-1.33),(0.08,1.00,0.06),STEEL),e)
        for y in (0.34,-0.34): attach(cyl('ypeg',(sx*XP,y,-1.31),(sx*XP,y,-0.98),0.024,STEEL),e); [attach(cyl('ypl',(sx*XP,y,-1.29+j*0.05),(sx*XP,y,-1.25+j*0.05),0.155,IRON),e) for j in range(2)]
    def pose(p):
        t=p%1.0; go(t); Tc=tf('chest'); c=Tc@Vector((0,0.082,1.405)); c.x*=0.6; g={}
        for sgn,s in ((1,'L'),(-1,'R')): rot('clav'+s,R(sgn*-8),'Z')
        upd()
        for sgn,s in ((1,'L'),(-1,'R')): g[s]=arm(s,sgn,(c.x+sgn*(XP-0.036),c.y-0.052,c.z-0.10),(sgn*0.4,0.35,-1.0),(sgn*0.75,0.65,0),bar=(0,0,1),sq=0.03)
        return dict(t=t,c=c,g=g)
    def update(st_,p): scr(st_['t']); e.location=st_['c']; e.rotation_euler=(0,R(0.8*math.sin(2*math.pi*st_['t'])),0)
    return dict(F=0.0,pose=pose,update=update,cam=tuple(OPT.get('yk_cam',((2.35,Y0-2.75,1.40),(0.0,Y0-0.02,0.95),32))))

@ex
def rickshaw_carry():
    # Rickshaw_Carry: standing inside a loaded frame, arms straight on the side handles, chest up, brisk controlled steps
    OPT.setdefault('hinge',1); OPT.setdefault('pronfix',1); activate(('flexor digitorum superficialis','flexor digitorum profundus','flexor carpi','brachioradialis'),('descending part of&trapezius','rectus abdominis')+CARDP+CARDS[:4]+('longissimus','iliocostalis'),through=ERECT); go,SP=_walk(-0.330,0.36,0.62,0.105,0.800,0.008,5,lift=0.85,heel=9,push=36,turn=3); scr=_track(SP,gap=0.58,w=1.35); e=group('ricks'); XR=0.36
    for sx in (1,-1):
        attach(cyl('rrail',(sx*XR,-0.62,0),(sx*XR,0.82,0),0.024,STEEL),e); attach(cyl('rgrip',(sx*XR,-0.12,0),(sx*XR,0.12,0),0.0265,GRIPM),e)
        for y in (-0.60,0.80): attach(cyl('rpost',(sx*XR,y,0),(sx*XR,y,-0.60),0.022,STEEL),e)
        attach(cyl('rlow',(sx*XR,-0.60,-0.58),(sx*XR,0.80,-0.58),0.022,STEEL),e)
        for y in (-0.60,0.80): attach(cyl('rpeg',(sx*XR,y,-0.36),(sx*(XR+0.17),y,-0.36),0.022,STEEL),e); [attach(cyl('rpl',(sx*(XR+0.045+j*0.045),y,-0.36),(sx*(XR+0.082+j*0.045),y,-0.36),0.19,IRON),e) for j in range(2)]
    for z in (0,-0.58): attach(cyl('rcross',(-XR,0.80,z),(XR,0.80,z),0.022,STEEL),e)
    def pose(p):
        t=p%1.0; go(t); g={}; z=[]
        for sgn,s in ((1,'L'),(-1,'R')): rot('clav'+s,R(sgn*4),'Z')
        upd(); sm=_shmid(); y=sm.y+0.005; zz=(_hang_z(PB['upperL'].head,XR,y)+_hang_z(PB['upperR'].head,-XR,y))/2+0.004
        for sgn,s in ((1,'L'),(-1,'R')): g[s]=arm(s,sgn,(sgn*XR,y,zz),(sgn*0.3,1,0),(-sgn,0,0),bar=(0,1,0),sq=0.03)
        return dict(t=t,g=g,c=Vector((0,y,zz)))
    def update(st_,p): scr(st_['t']); e.location=st_['c']
    return dict(F=0.0,pose=pose,update=update,cam=tuple(OPT.get('rk_cam',((2.35,Y0-2.55,1.45),(0.0,Y0+0.02,0.84),35))))

@ex
def fast_skipping():
    # Fast_Skipping: step and hop on one leg, then step and hop on the other; the free knee drives up on the hop, short time in the air, arms swing opposite to the legs
    OPT.setdefault('hinge',1); activate(CARDP,CARDS); SP=OPT.get('fs_s',1.45); scr=_track(SP,gap=0.48); a0=-0.35; b0=-0.32
    YK=[(0.0,a0),(0.05,a0+0.05*SP),(0.10,a0+0.10*SP),(0.15,a0+0.15*SP),(0.19,-0.20),(0.235,b0),(0.285,b0+0.05*SP),(0.335,b0+0.10*SP),(0.385,b0+0.15*SP),(0.43,b0+0.195*SP),(0.55,0.17),(0.66,-0.08),(0.76,-0.30),(0.88,-0.42)]
    ZK=[(0.0,0.006),(0.04,0.0),(0.10,0.0),(0.15,0.006),(0.192,0.045),(0.235,0.004),(0.27,0.0),(0.36,0.0),(0.43,0.010),(0.55,0.20),(0.66,0.36),(0.74,0.36),(0.86,0.15)]; PK=[(0.0,2),(0.05,0),(0.10,-6),(0.15,-30),(0.19,-34),(0.235,-10),(0.30,-2),(0.37,-14),(0.43,-50),(0.55,-72),(0.66,-34),(0.76,-6),(0.88,8)]
    def pose(p):
        t=p%1.0; c=math.cos(4*math.pi*(t-0.195)); reset(); w=math.cos(2*math.pi*(t-0.70)); move('pelvis',(0.010*math.sin(2*math.pi*(t-0.02)),Y0-0.03,TZ+0.795+0.026*c+0.010*math.cos(8*math.pi*(t-0.20)))); rot('pelvis',R(5),'X'); rot('pelvis',R(-5*w),'Z'); rot('spine2',R(6*w),'Z'); rot('chest',R(5*w),'Z'); rot('neck',R(-4),'X'); rot('neck',R(-5*w),'Z')
        for sgn,s,ph in ((1,'L',0.0),(-1,'R',0.5)):
            u=(t+ph)%1.0; f=_per(PK,u); tw=1.0 if u<0.43 else max(0.0,1-(u-0.43)/0.10); a=-R(f); own=Vector((sgn*0.06,-math.cos(a),-math.sin(a))); _ball_leg(s,sgn,(sgn*0.080,Y0+_per(YK,u),TZ+BZ0+max(0.0,_per(ZK,u))),f,pole=(0.10,-1,0.25),toe=tuple(own.lerp(Vector((sgn*0.06,-1,0)),tw) if f<0 else own))
        upd()
        for sgn,s in ((1,'L'),(-1,'R')): _swing_arm(s,sgn,-2-sgn*36*w,88-sgn*10*w,inw=0.02,out=0.27)
        if OPT.get('gdbg'): print('FS %.3f'%t,[(s,round((PB['foot'+s].head-PB['thigh'+s].head).length,3)) for s in 'LR'])
        return dict(t=t)
    return dict(F=0.0,pose=pose,update=lambda st_,p: scr(st_['t']),cam=tuple(OPT.get('fs_cam',((2.75,Y0-1.75,1.35),(0.0,Y0-0.05,0.88),35))))
