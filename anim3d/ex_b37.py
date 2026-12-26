# ex_b37.py — batch 37 (app партія 38; exec'd by ex_an.py after ex_b36.py; shares its globals)
# World: body faces -Y in rest; Y0/ZH = hip-root y/z. Rules: RULES.md. Comments only at the END of a line (RULES: comment swallow).

def _bar_down_legs(sm,Lh,y0=None):
    """bar centre hanging at arm's length Lh from the shoulder midpoint, slid forward so it never passes through the legs"""
    y=sm.y if y0 is None else y0; z=sm.z-Lh
    for _ in range(3):
        for s_ in 'LR':
            for b_,r_ in (('thigh',0.09),('shin',0.095)):
                a_=PB[b_+s_].head; t_=PB[b_+s_].tail
                if min(a_.z,t_.z)<=z<=max(a_.z,t_.z): k_=(z-a_.z)/(t_.z-a_.z+1e-9); y=min(y,a_.y+(t_.y-a_.y)*k_-r_-0.05)
            hp=PB['thigh'+s_].head
            if hp.z-0.06<=z<=hp.z+0.16: y=min(y,hp.y-OPT.get('bdl_hip',0.15))      # in front of the hips at the lockout
        z=sm.z-math.sqrt(max(0.0,Lh*Lh-(sm.y-y)**2))
    return Vector((0,y,z))

def _rdl(e,DH,wide,stiff):
    """romanian deadlift body (as romanian_deadlift) standing DH above the floor; wide: stance half-width; stiff: straighter knees"""
    reset(); pz=DH+0.81-(0.06-0.03*stiff)*e; py=Y0+(0.24+0.04*stiff)*e
    rot('pelvis',R(2+(66+6*stiff)*e),'X'); move('pelvis',(0,py,pz)); rot('spine3',R(-3*e),'X'); rot('neck',R(-30*e),'X')
    for sgn,s in ((1,'L'),(-1,'R')): leg(s,sgn,(sgn*wide,Y0-0.03,DH+0.068),(sgn*(0.15+wide-0.14),-1,0.05),(sgn*(0.10+0.5*(wide-0.14)),-0.93,-0.36))

@ex
def romanian_deadlift_from_deficit():
    # Romanian_Deadlift_from_Deficit: standing on a low platform with the bar held at the hips, overhand grip a shoulder width apart, knees
    # soft; push the hips back and lower the bar along the legs with a flat back until a deep stretch (the platform lets it go lower than the
    # feet), drive the hips forward back to standing
    OPT.setdefault('pronfix',1)
    activate(('long head of biceps femoris','semitendinosus','semimembranosus','gluteus maximus'),('short head of biceps femoris','adductor magnus','longissimus','iliocostalis','multifidus'),through=ERECT)
    DH=OPT.get('rd_h',0.06); bb=barbell(0.20,1.05,1); box('dplat',(0,Y0-0.05,DH/2),(0.80,0.62,DH),PAD,None,0.004)
    def pose(p):
        e=smooth(p); _rdl(e*OPT.get('rd_deep',1.08),DH,0.14,0.0); c=_bar_down_legs(_shmid(),OPT.get('rdl_L',0.592)); g={}
        for sgn,s in ((1,'L'),(-1,'R')): g[s]=arm(s,sgn,c+Vector((sgn*0.23,0,0)),(sgn*0.6,1.0,0.0),(0,1,0),sq=0.05,bar=(1,0,0))
        return dict(g=g)
    return dict(F=0.0,pose=pose,update=upd_bar(bb),cam=tuple(OPT.get('rd_cam',((2.55,Y0-1.65,1.30),(0.0,Y0+0.05,0.75),34))))

@ex
def wide_stance_stiff_legs():
    # Wide_Stance_Stiff_Legs: feet wider than the shoulders, toes a little out, bar held at the hips with an overhand grip, knees almost straight;
    # hinge at the hips and lower the bar along the legs with a flat back until the hamstrings stretch, return to standing
    OPT.setdefault('pronfix',1)
    activate(('long head of biceps femoris','semitendinosus','semimembranosus','gluteus maximus'),('adductor magnus','gracilis','longissimus','iliocostalis','multifidus'),through=ERECT)
    bb=barbell(0.225,1.05,1)
    def pose(p):
        e=smooth(p); _rdl(e,0.0,OPT.get('ws_w',0.27),1.0); c=_bar_down_legs(_shmid(),OPT.get('rdl_L',0.594)); g={}
        for sgn,s in ((1,'L'),(-1,'R')): g[s]=arm(s,sgn,c+Vector((sgn*0.21,0,0)),(sgn*0.6,1.0,0.0),(0,1,0),sq=0.05,bar=(1,0,0))      # hands inside the knees
        return dict(g=g)
    return dict(F=0.0,pose=pose,update=upd_bar(bb),cam=tuple(OPT.get('ws_cam',((2.55,Y0-1.85,1.30),(0.0,Y0+0.05,0.75),35))))

@ex
def snatch_deadlift():
    # Snatch_Deadlift: bar over the middle of the feet, very wide (snatch) overhand grip, hips lower and chest more upright than in a normal
    # deadlift; push the floor away and stand up with the bar sliding up the legs to the hip crease, lower it back to the floor
    OPT.setdefault('pronfix',1); OPT.setdefault('devmax',50)
    activate(('gluteus maximus','rectus femoris','vastus','long head of biceps femoris','semitendinosus'),('adductor magnus','longissimus','iliocostalis','descending part of&trapezius','rhomboid','latissimus dorsi'),through=ERECT)
    GX=OPT.get('sd_gx',0.52); bb=barbell(0.225,1.05,1)
    def pose(p):
        e=smooth(p); reset(); dx=GX-0.18; SD=math.sqrt(max(0.05,0.583**2-dx*dx-0.03**2))      # vertical reach left with the hands this wide
        zb=0.225*(1-e)+(1.33-SD)*e; pz=OPT.get('sd_pz0',0.47)*(1-e)+0.815*e; py=Y0+0.17*(1-e)
        rot('pelvis',math.acos(max(-1.0,min(1.0,(zb+SD-pz)/0.507))),'X'); move('pelvis',(0,py,pz)); rot('neck',R(-24*(1-e)),'X')
        for sgn,s in ((1,'L'),(-1,'R')): leg(s,sgn,(sgn*0.15,Y0-0.03,0.068),(sgn*0.25,-1,0.05),(sgn*0.12,-0.93,-0.36))
        c=_bar_down_legs(_shmid(),math.sqrt(SD*SD+0.0009),_shmid().y-0.03); c.z=max(c.z,0.225); g={}
        for sgn,s in ((1,'L'),(-1,'R')):
            sh=PB['upper'+s].head.copy(); g[s]=arm(s,sgn,Vector((sgn*GX,c.y,c.z)),(sgn*0.8,1.0,0.0),(0,1,0),sq=0.05,bar=(1,0,0))
        return dict(g=g)
    return dict(F=0.0,pose=pose,update=upd_bar(bb),cam=tuple(OPT.get('sd_cam',((2.75,Y0-1.95,1.30),(0.0,Y0+0.05,0.70),36))))

@ex
def jerk_dip_squat():
    # Jerk_Dip_Squat: bar in the front rack on the shoulders, feet hip-width, elbows forward; dip straight down a short way by bending the knees
    # with the torso upright, then drive back up hard through the legs
    OPT.setdefault('fs_dz',OPT.get('jd_dz',0.12)); OPT.setdefault('fs_hip',OPT.get('jd_hip',4)); OPT.setdefault('fs_dy',0.03); OPT.setdefault('fs_up',2)
    r=front_squat(); r['cam']=tuple(OPT.get('jd_cam',((2.45,Y0-1.85,1.40),(0.0,Y0+0.0,0.95),40))); return r

@ex
def frankenstein_squat():
    # Frankenstein_Squat: bar resting on the front of the shoulders with no hands, arms held straight out in front at shoulder height to keep it
    # in place; squat to parallel keeping the torso upright and the elbows high, stand back up
    OPT.setdefault('pronfix',1)
    activate(('rectus femoris','vastus','gluteus maximus'),('adductor magnus','rectus abdominis','longissimus','iliocostalis','clavicular part of&deltoid'),through=ERECT)
    bb=barbell(0.225,1.05,1)
    def pose(p):
        e=smooth(p); reset(); pz=0.82-OPT.get('fk_dz',0.33)*e; py=Y0+0.02+0.12*e
        rot('pelvis',R(3+OPT.get('fk_hip',22)*e),'X'); move('pelvis',(0,py,pz)); rot('spine3',R(-8*e),'X'); rot('chest',R(-4*e),'X'); rot('neck',R(-6*e),'X')
        for sgn,s in ((1,'L'),(-1,'R')): leg(s,sgn,(sgn*0.20,Y0-0.04,0.068),(sgn*0.45,-1,0.1),(sgn*0.30,-0.88,-0.36))
        for sgn,s in ((1,'L'),(-1,'R')): rot('clav'+s,R(-sgn*OPT.get('fk_clav',10)),'Y')      # shoulders shrugged up and forward: the delts make the shelf
        upd(); Tc=tf('chest'); T3=Tc.to_3x3(); c=Tc@Vector((0,-OPT.get('fk_y',0.165),OPT.get('fk_z',1.395))); ax=(T3@Vector((1,0,0))).normalized()
        for sgn,s in ((1,'L'),(-1,'R')):
            sh=PB['upper'+s].head.copy(); fw=Vector((0,-1,0)); arm(s,sgn,sh+fw*OPT.get('fk_L',0.53)+Vector((-sgn*0.03,0,0.02)),(sgn*1.0,0.2,-0.3),(0,0,-1),grab=False,curl=FLAT); flat_hand(s,(-sgn*0.05,-1,0))      # arms straight out in front, palms down
        return dict(c=c,ax=ax)
    def update(st_,p): place(bb,st_['c'],st_['ax'])
    return dict(F=0.0,pose=pose,update=update,cam=tuple(OPT.get('fk_cam',((2.45,Y0-1.85,1.40),(0.0,Y0+0.0,0.90),40))))

@ex
def overhead_squat():
    # Overhead_Squat: barbell locked out overhead in a wide snatch grip, arms straight, the bar over the middle of the feet; squat down to
    # parallel or below keeping the bar stacked over the feet and the torso upright, stand back up
    OPT.setdefault('pronfix',1); OPT.setdefault('devmax',50)
    activate(('rectus femoris','vastus','gluteus maximus'),('adductor magnus','acromial part of deltoid','descending part of&trapezius','triceps brachii','longissimus','iliocostalis','rectus abdominis'),through=ERECT)
    GX=OPT.get('os_gx',0.50); bb=barbell(0.20,1.05,1)
    def pose(p):
        e=smooth(p); reset(); pz=0.82-OPT.get('os_dz',0.34)*e; py=Y0+0.02+OPT.get('os_dy',0.14)*e
        rot('pelvis',R(3+OPT.get('os_hip',26)*e),'X'); move('pelvis',(0,py,pz)); rot('spine3',R(-OPT.get('os_up',10)*e),'X'); rot('chest',R(-6*e),'X'); rot('neck',R(-4*e),'X')
        for sgn,s in ((1,'L'),(-1,'R')): leg(s,sgn,(sgn*0.20,Y0-0.04,0.068),(sgn*0.45,-1,0.1),(sgn*0.30,-0.88,-0.36))
        for sgn,s in ((1,'L'),(-1,'R')): rot('clav'+s,R(-sgn*OPT.get('os_clav',12)),'Y')      # shoulders shrugged up under the bar
        upd(); sm=_shmid(); by=OPT.get('os_by',Y0-0.04)*0.5+sm.y*0.5      # bar between the shoulders' line and the middle of the feet
        g={}
        for sgn,s in ((1,'L'),(-1,'R')):
            sh=PB['upper'+s].head.copy(); dx=sgn*GX-sh.x; dy=by-sh.y; zt=sh.z+math.sqrt(max(0.01,OPT.get('os_L',0.55)**2-dx*dx-dy*dy))
            g[s]=arm(s,sgn,Vector((sgn*GX,by,zt)),(sgn*1.0,0.3,-0.4),(0,-0.45,0.9),sq=0.05,bar=(1,0,0))      # palms up and a little forward
        return dict(g=g)
    return dict(F=0.0,pose=pose,update=upd_bar(bb),cam=tuple(OPT.get('os_cam',((2.55,Y0-2.25,1.55),(0.0,Y0+0.0,1.05),40))))

@ex
def one_arm_side_deadlift():
    # One-Arm_Side_Deadlift: a barbell on the floor beside the right foot, running front to back; squat down and grip it in the middle with the
    # right hand, chest up, back flat; stand up holding it at the side like a suitcase, the bar kept level, lower it back to the floor
    OPT.setdefault('pronfix',1)
    activate(('gluteus maximus','rectus femoris','vastus','quadratus lumborum&left','external oblique&left'),('long head of biceps femoris','adductor magnus','longissimus','iliocostalis','flexor carpi','descending part of&trapezius'),through=ERECT)
    HX=OPT.get('oa_hx',0.29); RP=0.20; bb=barbell(RP,1.05,1)
    def pose(p):
        e=smooth(p); hz=RP*(1-e)+OPT.get('oa_top',0.745)*e; HY=Y0-0.03; a=R(OPT.get('oa_lean',30)*(1-e)+2*e); tl=R(OPT.get('oa_tilt',8)*(1-e))
        def at(pz):      # hips sink (deeper than _side_dead allows) until the right arm hangs to the bar; the torso tilts a little toward it
            reset(); rot('pelvis',a,'X'); rot('pelvis',-tl,'Y'); move('pelvis',(0,HY+0.02+0.50*math.sin(a),pz)); rot('neck',R(-20*(1-e)),'X')
            for sgn,s in ((1,'L'),(-1,'R')): leg(s,sgn,(sgn*0.15,Y0-0.03,0.068),(sgn*0.25,-1,0.05),(sgn*0.10,-0.93,-0.36))
            return _hang_z(PB['upperR'].head,-HX,HY)      # where the straight right arm's grip reaches
        _bisect(at,0.30,0.95,hz)
        sh=PB['upperR'].head.copy(); g={'R':arm('R',-1,(-HX,HY,hz),(-0.3,1.0,0.1),(1,0,0),sq=0.05,bar=(0,1,0))}      # palm in on the bar's middle
        shL=PB['upperL'].head.copy(); arm('L',1,shL+Vector((OPT.get('oa_fx',0.24),-0.06,-OPT.get('oa_fz',0.46))),(1.0,0.3,0.0),(-1,0,0),grab=False,curl=(0.25,0.35,0.25))      # free arm out to the side for balance (on the hip it sank into the thigh at the bottom)
        return dict(g=g)
    def update(st_,p): place(bb,st_['g']['R'],Vector((0,1,0)))
    return dict(F=0.0,pose=pose,update=update,cam=tuple(OPT.get('oa_cam',((-2.75,Y0-1.16,1.30),(-0.15,Y0+0.04,0.65),32))))

@ex
def snatch_shrug():
    # Snatch_Shrug: standing tall-ish with the bar at mid-thigh in a wide (snatch) overhand grip, knees soft, shoulders just over the bar; drive
    # the hips and knees straight, rise onto the balls of the feet and shrug the shoulders up hard, arms straight; settle back down
    OPT.setdefault('pronfix',1); OPT.setdefault('devmax',50)
    activate(('descending part of trapezius','gastrocnemius','soleus','gluteus maximus'),('levator scapulae','vastus','rectus femoris','longissimus','iliocostalis'),through=ERECT)
    GX=OPT.get('ss2_gx',0.50); bb=barbell(0.20,1.05,1)
    def pose(p):
        e=smooth(p); reset(); rise=OPT.get('ss2_rise',0.06)*e; pz=0.78+OPT.get('ss2_up',0.05)*e+rise; py=Y0+0.06*(1-e)
        rot('pelvis',R(OPT.get('ss2_l0',24)*(1-e)-3*e),'X'); move('pelvis',(0,py,pz)); rot('neck',R(-14*(1-e)),'X')
        hd=Vector((0,-OPT.get('ss2_fy',0.62),-0.78))      # heels lift: the foot points down toward the ball; only as far as the heels actually rise (clean_shrug has no rise and its toes went 6 cm into the floor; user)
        for sgn,s in ((1,'L'),(-1,'R')): leg(s,sgn,(sgn*0.15,Y0-0.03-0.35*rise,0.068+rise*1.25),(sgn*0.25,-1,0.05),tuple(Vector((sgn*0.10,-0.93,-0.36)).lerp(Vector((sgn*0.05,hd.y,hd.z)),e*min(1.0,OPT.get('ss2_rise',0.06)/0.06))))
        for sgn,s in ((1,'L'),(-1,'R')): rot('clav'+s,R(-sgn*OPT.get('ss2_sh',22)*e),'Y')      # the shrug
        upd(); sm=_shmid(); dx=GX-0.18; Lv=math.sqrt(max(0.05,OPT.get('ss2_L',0.583)**2-dx*dx)); c=_bar_down_legs(sm,Lv); g={}
        for sgn,s in ((1,'L'),(-1,'R')): g[s]=arm(s,sgn,Vector((sgn*GX,c.y,c.z)),(sgn*0.8,1.0,0.0),(0,1,0),sq=0.05,bar=(1,0,0))
        return dict(g=g)
    return dict(F=0.0,pose=pose,update=upd_bar(bb),cam=tuple(OPT.get('ss2_cam',((2.55,Y0-1.95,1.35),(0.0,Y0+0.05,0.85),38))))

def _chain_links(Ls,a,b,L):
    """chain of len(Ls) links (total length L) from a to b: straight when taut, else hanging in a parabola of the same arc length"""
    def path(h,n=24): return [a.lerp(b,u/n)-Vector((0,0,4*h*(u/n)*(1-u/n))) for u in range(n+1)]
    def alen(P): return sum((P[i+1]-P[i]).length for i in range(len(P)-1))
    h=0.0
    if (b-a).length<L:
        lo,hi=0.0,L
        for _ in range(30):
            m=(lo+hi)/2
            if alen(path(m))<L: lo=m
            else: hi=m
        h=(lo+hi)/2
    P=path(h); cum=[0.0]
    for i in range(len(P)-1): cum.append(cum[-1]+(P[i+1]-P[i]).length)
    tot=cum[-1]; n=len(Ls)
    for k,o in enumerate(Ls):
        s=(k+0.5)/n*tot; i=max(0,min(len(P)-2,next((q for q in range(len(P)-1) if cum[q+1]>=s),len(P)-2))); u=(s-cum[i])/max(1e-9,cum[i+1]-cum[i])
        d=(P[i+1]-P[i]).normalized(); s1=d.cross(Vector((1,0,0)))
        if s1.length<1e-3: s1=d.cross(Vector((0,1,0)))
        s1.normalize(); s2=d.cross(s1); z=s1 if k%2==0 else s2; x=d.cross(z)
        o.location=P[i].lerp(P[i+1],u); o.rotation_euler=Matrix((x,d,z)).transposed().to_euler(); o.scale=(1,1.5,1)

def _chain(k,a,b,L):
    """chain of length L hung from a to b: straight when taut, otherwise sagging through a lowered midpoint (two straight runs)"""
    d=(b-a).length; m=(a+b)/2
    if d<L: m=m-Vector((0,0,math.sqrt(max(0.0,(L/2)**2-(d/2)**2))))
    setcyl(k[0],a,m); setcyl(k[1],m,b)

@ex
def hanging_bar_good_morning():
    # Hanging_Bar_Good_Morning: the bar hangs from the rack on chains at about stomach height; bent over underneath it with the bar across the rear
    # of the shoulders, back flat and tight, knees soft, torso near parallel; lift the torso to standing (the chains go slack), lower the bar
    # back until the chains take it
    OPT.setdefault("devmax",50)
    activate(('long head of biceps femoris','semitendinosus','semimembranosus','gluteus maximus'),('adductor magnus','longissimus','iliocostalis','multifidus'),through=ERECT)
    bb=barbell(0.20,1.05,1); built={}; CX=0.80; ch={}
    def body(e):
        reset(); pz=0.83-0.05*e; py=Y0+0.02+0.17*e
        rot('pelvis',R(4+OPT.get('hg_hip',70)*e),'X'); move('pelvis',(0,py,pz)); rot('neck',R(2-14*e),'X')
        for sgn,s in ((1,'L'),(-1,'R')): leg(s,sgn,(sgn*0.15,Y0-0.03,0.068),(sgn*0.2,-1,0.05),(sgn*0.12,-0.93,-0.36))
        Tc=tf('chest'); c=Tc@Vector((0,0.045,1.395)); ax=(Tc.to_3x3()@Vector((1,0,0))).normalized(); return Tc,c,ax
    def pose(p):
        e=1.0-smooth(p)      # p=0: bent over, the bar hanging on taut chains
        if 'top' not in built:
            ys=[body(k_/10)[1].y for k_ in range(11)]
            Tc,c,ax=body(1.0); built['c0']=c.copy(); T=Vector((0,c.y,OPT.get('hg_top',1.95))); built['top']=T; y0_=min(ys)-0.12; y1_=max(ys)+0.12
            PX=OPT.get('hg_px',1.16)
            for sx in (1,-1):      # posts outside the bar ends (x 1.16 > sleeve end 1.05) and in front of/behind the bar path: at x 0.95 the plates (radius 0.20) swept through them (user, twice)
                for y_ in (y0_,y1_): box('upr',(sx*PX,y_,1.00),(0.07,0.07,2.00),STEEL)
                box('ubase',(sx*PX,(y0_+y1_)/2,0.03),(0.12,y1_-y0_+0.12,0.06),STEEL); box('uside',(sx*PX,(y0_+y1_)/2,2.0),(0.07,y1_-y0_,0.07),STEEL)
            box('xtop',(0,c.y,T.z+0.04),(2*PX+0.07,0.07,0.07),STEEL)
            built['L']=(Vector((CX,c.y,T.z))-(c+ax*CX)).length      # chain length: taut at the bottom
            for sx in (1,-1): ch[sx]=[_torus('lnk',(0,0,0),(0,0,1),0.016,0.0045,STEEL) for _ in range(max(4,round(built['L']/0.042)))]      # real links: a smooth tube read as a chain that stretched and shrank (user)
        Tc,c,ax=body(e); g={}
        for sgn,s in ((1,'L'),(-1,'R')):
            rot('clav'+s,R(sgn*-10),'Z'); g[s]=arm(s,sgn,c+ax*sgn*0.42,Tc.to_3x3()@Vector((sgn*0.6,0.5,-1.0)),Tc.to_3x3()@Vector((0,-1,0.6)),bar=ax,curl=CURL_RING,roll=OPT.get('sqroll',-35))
        return dict(g=g,c=c,ax=ax)
    def update(st_,p):
        c=st_['c']; ax=st_['ax']; place(bb,c,ax)
        for sx in (1,-1): _chain_links(ch[sx],Vector((sx*CX,built['top'].y,built['top'].z)),c+ax*sx*CX,built['L'])
    return dict(F=0.0,pose=pose,update=update,cam=tuple(OPT.get('hg_cam',((1.6,Y0-2.9,1.60),(0.0,Y0-0.15,1.02),34))))

@ex
def bent_over_two_arm_long_bar_row():
    # Bent_Over_Two-Arm_Long_Bar_Row: one end of a barbell in a landmine behind, the loaded end in front; straddling the bar, knees slightly bent,
    # torso close to parallel to the floor, both hands on the bar just behind the plates (one in front of the other); row the bar to the chest,
    # lower it until the arms are straight
    OPT.setdefault('hingemax',40); OPT.setdefault('pronfix',1)
    YH=Y0+0.12; PZ=OPT.get('tl_pz',0.74); P=Vector((0,Y0+OPT.get('tl_py',1.30),0.05))
    activate(('latissimus dorsi','rhomboid','transverse part of&trapezius','teres major','scapular spinal part of deltoid'),('biceps brachii','brachialis','brachioradialis','ascending part of&trapezius','longissimus','iliocostalis'))
    box('lmbase',(0,P.y+0.06,0.025),(0.30,0.30,0.05),STEEL); cyl('lmpin',(0,P.y,0.03),(0,P.y,0.09),0.03,STEEL)
    bar=cyl('tbar',(0,0,0),(0,0,1),0.0145,KNURL); slv=cyl('tslv',(0,0,0),(0,0,1),0.025,STEEL)
    plates=[cyl('tpl',(0,0,0),(0,0,0.03),OPT.get('tl_pr',0.17),IRON) for _ in range(2)]; hubs=[cyl('thub',(0,0,0),(0,0,0.034),0.045,BOLT) for _ in range(2)]
    RH=[None]
    def pose(p):
        e=smooth(p); reset(); rot('pelvis',R(OPT.get('tl_hip',62)),'X'); move('pelvis',(0,YH,PZ)); rot('spine3',R(-4),'X'); rot('neck',R(-26),'X')
        for sgn,s in ((1,'L'),(-1,'R')): leg(s,sgn,(sgn*0.25,Y0-0.03,0.068),(sgn*0.45,-1,0.1),(sgn*0.20,-0.90,-0.36))
        shm=_shmid(); T2=tf('spine2'); low=Vector((0,shm.y-0.02,_hang_z(shm+Vector((0.18,0,0)),0.05,shm.y-0.02))); high=T2@Vector((0,-OPT.get('tl_hf',0.34),OPT.get('tl_hz',1.00)))
        if RH[0] is None: RH[0]=(low-P).length
        H=P+(low.lerp(high,e)-P).normalized()*RH[0]; d=(H-P).normalized(); g={}
        for sgn,s,o in ((1,'L',-0.055),(-1,'R',0.055)):      # right hand in front, left behind it, each closing round the bar from its own side
            g[s]=arm(s,sgn,H+d*o+Vector((sgn*0.012,0,0)),(sgn*0.45,1.0,0.3),Vector((-sgn,0,0)),sq=0.05,bar=tuple(d))
        return dict(g=g,H=H,d=d)
    def update(st_,p):
        d=st_['d']; r0=RH[0]+OPT.get('tl_gap',0.14); setcyl(bar,P,P+d*r0); setcyl(slv,P+d*r0,P+d*(r0+0.30))
        for k,(pl,hb) in enumerate(zip(plates,hubs)): a_=r0+0.03+k*0.034; setcyl(pl,P+d*a_,P+d*(a_+0.03)); setcyl(hb,P+d*(a_-0.002),P+d*(a_+0.032))
    return dict(F=0.0,pose=pose,update=update,cam=tuple(OPT.get('tl_cam',((2.45,Y0-1.45,1.55),(0.0,Y0+0.05,0.62),40))))
