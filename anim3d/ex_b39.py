# ======================= batch 40 (2026-12-20)
BANDM=mat('band',(0.10,0.42,0.18),0.65)
def _band_rig():
    B={s:dict(h=cyl('bh'+s,(0,0,0),(0,0,0.13),0.016,RUB),a=cyl('ba'+s,(0,0,0),(0,0,1),0.005,BANDM),b=cyl('bb'+s,(0,0,0),(0,0,1),0.005,BANDM),s=cyl('bs'+s,(0,0,0),(0,0,1),0.007,BANDM)) for s in 'LR'}
    B['f']=cyl('bfl',(0,0,0),(0,0,1),0.007,BANDM); return B
def _band_feet(ball=False,out=0.055):
    """band anchor points at sole level on the outer edge of each foot (the band runs under both feet); ball: under the balls (heels up)"""
    ft={}
    for sgn,s in ((1,'L'),(-1,'R')):
        a=PB['foot'+s].head; b=PB['toe'+s].head; m=b.copy() if ball else a.lerp(b,0.55)
        ft[s]=Vector((m.x+sgn*out,m.y,0.008))
    return ft
def _band_set(B,g,ka,ft):
    for s in 'LR': _trx_set(B[s],g[s],ka[s],ft[s],0.09)
    setcyl(B['f'],ft['L'],ft['R'])
def _band(base,cam=None,ball=False,out=0.055):
    """a dumbbell exercise done with a tube band stood on: the dumbbells are removed, band handles follow the fists"""
    n0={o.name for o in bpy.data.objects}; r=base()
    for o in [o for o in bpy.data.objects if o.name not in n0 and o.name.split('.')[0] in ('dumbbell','dbh','dbhead')]: bpy.data.objects.remove(o,do_unlink=True)
    B=_band_rig(); pose0=r['pose']
    def pose(p):
        st_=pose0(p); st_['ka']={s:KA[s].copy() for s in 'LR'}; st_['ft']=_band_feet(ball,out); return st_
    def update(st_,p): _band_set(B,st_['g'],st_['ka'],st_['ft'])
    r.update(pose=pose,update=update)
    if cam: r['cam']=cam
    return r

@ex
def scapular_pull_up():
    # Scapular_Pull-Up: overhand grip, dead hang; with the arms straight rise a few inches by pulling the shoulder blades down (a reverse shrug),
    # pause, lower slowly back to the hang
    BZ=2.30; _pullbar(BZ); GX=OPT.get('sq_gx',0.31)
    activate(('ascending part of&trapezius','latissimus dorsi','rhomboid'),('pectoralis minor','serratus anterior','teres major','transverse part of&trapezius'))
    def legs():
        for sgn,s in ((1,'L'),(-1,'R')): aim('thigh'+s,(sgn*0.03,-0.18,-1)); aim('shin'+s,(0,0.35,-1)); aim('foot'+s,(0,-0.45,-0.9))
    def pose(p):
        e=smooth(p); ca=OPT.get('sq_c0',24)+(OPT.get('sq_c1',-4)-OPT.get('sq_c0',24))*e
        def at(pz):
            reset(); move('pelvis',(0,Y0+0.01,pz)); legs()
            for sgn,s in ((1,'L'),(-1,'R')): rot('clav'+s,R(-sgn*ca),'Y')
            return _shmid().z
        _bisect(at,0.6,2.0,BZ-OPT.get('sq_reach',0.562)); g={}      # shoulder joints stay an arm's length under the bar: the depressing collarbones lift the trunk
        for sgn,s in ((1,'L'),(-1,'R')): g[s]=arm(s,sgn,(sgn*GX,Y0-0.02,BZ),(sgn*1.0,0.3,-0.5),(0,-1,0),bar=(1,0,0))
        return dict(g=g)
    return dict(F=0.0,pose=pose,update=lambda st_,p:None,cam=tuple(OPT.get('sq_cam',((2.55,Y0-2.25,1.85),(0.0,Y0,1.62),40))))

def _bench_var(bot,extra=None):
    """bench press whose lowest bar point is bot above the chest touch (boards, pins); extra(bottom_centre) builds the props"""
    BT=0.44; PZ=BT+0.122; YH=Y0; flat_bench(YH+0.30,BT)
    activate(*BENCH_ACT); bb=barbell(); C_={}
    def pose(p):
        supine(PZ,YH); rot('neck',R(4),'X'); feet_floor(YH)
        shL,shR=shoulders(); sy=(shL.y+shR.y)/2; sz=(shL.z+shR.z)/2; e=smooth(p)
        b0=Vector((0,sy-0.15,PZ+0.170)); top=Vector((0,sy+0.005,sz+0.545)); k=bot/(top.z-b0.z); b=b0.lerp(top,k)
        if 'B' not in C_: C_['B']=b.copy()
        c=b.lerp(top,e); g={}
        for sgn,s in ((1,'L'),(-1,'R')):
            g[s]=arm(s,sgn,c+Vector((sgn*(0.36-0.02*(k+(1-k)*e)),0,0)),(sgn*0.9,-0.5,-0.45+0.3*(k+(1-k)*e)),(0,-1,0.15),sq=0.05,bar=(1,0,0))
        return dict(g=g)
    def update(st_,p):
        g=st_['g']; place(bb,(g['L']+g['R'])/2,g['L']-g['R'])
        if extra and 'done' not in C_: extra(C_['B']); C_['done']=1
    return dict(F=0.0,pose=pose,update=update,cam=((2.45,YH-1.35,1.70),(0.0,YH+0.18,0.62),46))

@ex
def board_press():
    # Board_Press: bench press with a stack of 2x6 boards on the chest (two here, held by a partner or tucked under the shirt); lower the bar
    # to touch the boards, press back to lockout
    OPT.setdefault('pronfix',1); NB=int(OPT.get('bp_nb',2)); bz=OPT.get('bp_bz',0.0)
    def boards(B):
        for i in range(NB): box('board',(0,B.y+OPT.get('bp_by',0.0),B.z-RB-0.002-0.019-0.038*i+bz),(0.14,0.38,0.036),WOOD,None,0.003)
    return _bench_var(NB*0.038+0.002+bz,boards)

@ex
def pin_presses():
    # Pin_Presses: bench set inside a power rack, the bar resting on the safety pins a few inches above the chest; press it from a dead stop
    # to lockout, lower it back onto the pins and let it settle before the next rep
    OPT.setdefault('pronfix',1); H=OPT.get('pp2_h',0.09)
    def rackp(B):
        z=B.z-RB-0.017; X=OPT.get('pp2_x',0.60)
        for sx in (1,-1):
            for dy in (-0.42,0.42): box('rup',(sx*(X+0.02),B.y+dy,1.05),(0.07,0.07,2.10),STEEL)
            cyl('rpin',(sx*X,B.y-0.48,z),(sx*X,B.y+0.48,z),0.017,STEEL); box('rbase',(sx*(X+0.02),B.y,0.03),(0.10,0.98,0.06),STEEL)
            box('rtop',(sx*(X+0.02),B.y,2.08),(0.07,0.84,0.06),STEEL)
        for dy in (-0.42,0.42): box('rx',(0,B.y+dy,2.08),(2*X+0.11,0.07,0.06),STEEL)
    r=_bench_var(H,rackp); r['cam']=tuple(OPT.get('pp2_cam',((1.25,Y0-2.75,2.15),(0.0,Y0+0.10,0.75),38))); return r

@ex
def clean_shrug():
    # Clean_Shrug: shoulder-width double overhand grip, bar hanging at mid-thigh, back straight and inclined slightly forward; extend and
    # shrug the shoulders up toward the ears with the arms straight, lower under control
    OPT.setdefault('ss2_L',0.593); OPT.setdefault('ss2_gx',OPT.get('cs_gx',0.25)); OPT.setdefault('ss2_rise',OPT.get('cs_rise',0.0)); OPT.setdefault('ss2_l0',OPT.get('cs_l0',16)); OPT.setdefault('ss2_up',OPT.get('cs_up',0.044))
    r=snatch_shrug(); activate(('descending part of trapezius',),('levator scapulae','gluteus maximus','vastus','longissimus','iliocostalis'),through=ERECT); r['cam']=tuple(OPT.get('cs_cam',((2.45,Y0-1.95,1.40),(0.0,Y0+0.05,0.95),38))); return r

@ex
def clean_pull():
    # Clean_Pull: bar on the floor by the shins, overhand grip just outside the legs, hips low, back flat, shoulders over the bar; drive the bar
    # up past the knees keeping the back angle, then extend hips and knees explosively, rise on the toes and shrug, arms straight; lower
    OPT.setdefault('pronfix',1)
    activate(('gluteus maximus','rectus femoris','vastus','descending part of trapezius','gastrocnemius','soleus'),('long head of biceps femoris','semitendinosus','adductor magnus','longissimus','iliocostalis','rhomboid'),through=ERECT)
    GX=OPT.get('cp_gx',0.28); bb=barbell(0.225,1.05,1)
    def pose(p):
        e=smooth(p); reset(); dx=GX-0.18; SD=math.sqrt(max(0.05,0.593**2-dx*dx-0.03**2))
        f=smooth(min(1.0,e/OPT.get('cp_f',0.82))); x=smooth(max(0.0,min(1.0,(e-OPT.get('cp_x0',0.62))/(1-OPT.get('cp_x0',0.62)))))      # pull from the floor, overlapped by the extension onto the toes
        rise=OPT.get('cp_rise',0.07)*x; zb=0.225*(1-f)+(1.33-SD)*f; pz=OPT.get('cp_pz0',0.50)*(1-f)+0.815*f; py=Y0+0.15*(1-f)
        rot('pelvis',math.acos(max(-1.0,min(1.0,(zb+SD-pz)/0.507)))-R(OPT.get('cp_back',6))*x,'X'); move('pelvis',(0,py,pz+rise)); rot('neck',R(-24*(1-f)),'X')
        hd=Vector((0,-0.62,-0.78))
        for sgn,s in ((1,'L'),(-1,'R')): leg(s,sgn,(sgn*0.15,Y0-0.03-0.35*rise,0.068+rise*1.25),(sgn*0.25,-1,0.05),tuple(Vector((sgn*0.12,-0.93,-0.36)).lerp(Vector((sgn*0.05,hd.y,hd.z)),x)))
        for sgn,s in ((1,'L'),(-1,'R')): rot('clav'+s,R(-sgn*OPT.get('cp_sh',20)*x),'Y')
        upd(); c=_bar_down_legs(_shmid(),math.sqrt(SD*SD+0.0009),_shmid().y-0.03); c.z=max(c.z,0.225); g={}
        for sgn,s in ((1,'L'),(-1,'R')): g[s]=arm(s,sgn,Vector((sgn*GX,c.y,c.z)),(sgn*0.8,1.0,0.0),(0,1,0),sq=0.05,bar=(1,0,0))
        return dict(g=g)
    return dict(F=0.0,pose=pose,update=upd_bar(bb),cam=tuple(OPT.get('cp_cam',((2.75,Y0-1.95,1.30),(0.0,Y0+0.05,0.72),36))))

@ex
def weighted_crunches():
    # Weighted_Crunches: on the back, knees bent about 90 deg with the feet flat, a plate held to the chest; roll the shoulders about 10 cm off
    # the floor with the lower back staying down, squeeze, lower slowly
    YH=Y0; PZ=0.142; floor_mat(YH+0.25)
    activate(('rectus abdominis',),('external oblique','internal oblique'))
    pl=cyl('wcpl',(0,0,0),(0,0,0.03),OPT.get('wc2_r',0.14),IRON); hb=cyl('wchub',(0,0,0),(0,0,0.034),0.04,BOLT)
    def pose(p):
        e=smooth(p); supine(PZ,YH)
        for b,k in (('spine2',9),('spine3',11),('chest',9)): rot(b,R(k*e*OPT.get('wc2_k',1.0)),'X')
        rot('neck',R(6+12*e),'X')
        for sgn,s in ((1,'L'),(-1,'R')):
            hip=PB['thigh'+s].head.copy(); leg(s,sgn,(sgn*0.14,hip.y-0.42,0.07),(sgn*0.2,-0.4,1.0),(sgn*0.05,-0.93,-0.36))
        Tc=tf('chest'); Rc=Tc.to_3x3(); P=Tc@Vector((0,-OPT.get('wc2_py',0.262),OPT.get('wc2_pz',1.25))); ax=(Rc@Vector((0,1,0))).normalized(); g={}
        for sgn,s in ((1,'L'),(-1,'R')):
            g[s]=arm(s,sgn,P+(Rc@Vector((sgn*(OPT.get('wc2_r',0.14)+0.004),0,0))),Rc@Vector((sgn*0.5,0.6,-0.7)),Rc@Vector((-sgn,0,0)),bar=tuple(Rc@Vector((0,0,1))))      # fists on the rim at each side, palms in
        return dict(P=P,ax=ax,g=g)
    def update(st_,p):
        P,ax=st_['P'],st_['ax']; setcyl(pl,P-ax*0.015,P+ax*0.015); setcyl(hb,P-ax*0.017,P+ax*0.017)
    return dict(F=0.0,pose=pose,update=update,cam=tuple(OPT.get('wc2_cam',((2.45,YH-1.35,1.25),(0.0,YH+0.18,0.30),42))))

@ex
def upright_row_with_bands():
    # Upright_Row_-_With_Bands: standing on a tube band, handles in an overhand grip a little narrower than the shoulders resting on the thighs;
    # lead with the elbows and lift the handles close to the body up to the upper chest, lower slowly
    return _band(db_upright_row)

@ex
def lateral_raise_with_bands():
    # Lateral_Raise_-_With_Bands: standing on a band, handles at the sides of the thighs, slight bend in the elbows; raise the arms out to the
    # sides until a little above level, lower slowly
    return _band(lateral_raise)

@ex
def shoulder_press_with_bands():
    # Shoulder_Press_-_With_Bands: standing on a band, handles at shoulder height at each side, palms forward, elbows bent under the hands;
    # press up until the arms are straight overhead, lower back to the shoulders
    return _band(standing_db_press,out=0.08)      # wider under the feet: overhead the band ran 8 mm into the outer thighs

@ex
def calf_raises_with_bands():
    # Calf_Raises_-_With_Bands: the balls of the feet on the band, handles held at the sides of the head as for a shoulder press, palms forward,
    # elbows out; rise high onto the toes, lower the heels back to the floor
    activate(('medial head of gastrocnemius','lateral head of gastrocnemius','soleus'),('fibularis longus','tibialis posterior','flexor hallucis longus','clavicular part of&deltoid'))
    B=_band_rig()
    def pose(p):
        e=smooth(p); reset(); a=R(OPT.get('cb_a0',21)+OPT.get('cb_rng',36)*e); lf=PB['footL'].bone.length
        ball=Vector((0,Y0-0.14,OPT.get('cb_bz',0.020)+OPT.get('cb_bu',0.006)*e)); ank=ball+Vector((0,math.cos(a)*lf,math.sin(a)*lf))      # the ball pad flattens less on tiptoe: toes were 14 mm under the floor
        move('pelvis',(0,ank.y+0.03,ank.z+0.745)); g={}
        for sgn,s in ((1,'L'),(-1,'R')):
            leg(s,sgn,(sgn*0.13,ank.y,ank.z),(sgn*0.2,-1,0.1),(sgn*0.08,-math.cos(a),-math.sin(a))); aim('toe'+s,(sgn*0.05,-1,0.02+OPT.get('cb_tu',0.12)*e))      # toes tilt up a little as the heels rise: flat they pushed 14 mm into the floor
        for sgn,s in ((1,'L'),(-1,'R')):
            sh=PB['upper'+s].head.copy(); g[s]=arm(s,sgn,Vector((sgn*0.30,sh.y-0.08,sh.z+0.07)),(sgn*1.0,0.15,-0.6),(0,-1,0.1))
        return dict(g=g,ka={s:KA[s].copy() for s in 'LR'},ft=_band_feet(True))
    def update(st_,p): _band_set(B,st_['g'],st_['ka'],st_['ft'])
    return dict(F=0.0,pose=pose,update=update,cam=tuple(OPT.get('cb_cam',((2.45,Y0-2.05,1.20),(0.0,Y0-0.02,0.85),36))))
