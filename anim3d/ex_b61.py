# batch 62: the snatch family (floor / blocks / hang / below the knees, full squat or power catch), snatch balance, split jerk, squat jerk, jerk balance.  All cycle1, 96 frames

def _snatch(e0,q1,blocks=False,note='',split=False):
    """one full lift: e0 = start of the pull (0 floor .. 1 standing), q1 = catch depth (1 = overhead squat at parallel, 0.35 = power catch)"""
    OPT.setdefault('pronfix',1); OPT.setdefault('devmax',50); OPT.setdefault('hinge',1); GX=OPT.get('sn_gx',0.50); bb=barbell(0.225,1.05,1); FX=0.17; SD0=math.sqrt(0.583**2-(GX-0.18)**2-0.03**2)
    activate(('long head of biceps femoris','semitendinosus','semimembranosus','gluteus maximus','rectus femoris','vastus') if q1>0.6 else ('long head of biceps femoris','semitendinosus','semimembranosus','gluteus maximus'),(('rectus femoris','vastus') if q1<=0.6 else ())+('descending part of&trapezius','longissimus','iliocostalis','clavicular part of&deltoid','acromial part of&deltoid','triceps brachii','gastrocnemius','soleus'),through=ERECT)
    if blocks:
        zb=0.225*(1-e0)+(1.33-SD0)*e0-0.225
        for sx in (1,-1): box('blk',(sx*0.935,Y0-0.19,zb/2),(0.20,0.62,zb),mat('blkw',(0.42,0.27,0.15),0.6))
    EK=[(0.0,e0),(0.05,e0),(0.25,1.0),(0.82,1.0),(0.96,e0),(1.0,e0)]; HK=[(0.0,0.0),(0.19,0.0),(0.27,1.0),(0.35,0.0),(1.0,0.0)]; KK=[(0.0,0.0),(0.225,0.0),(0.385,1.0),(0.70,1.0),(0.86,0.0),(1.0,0.0)]; QK=[(0.0,0.0),(0.27,0.0),(0.40,q1),(0.46,q1),(0.60,0.0),(0.72,0.0),(0.79,0.12),(0.86,0.0),(1.0,0.0)]
    FK=BK=[(0.0,0.0),(1.0,0.0)]
    if split: FK=[(0.0,0.0),(0.265,0.0),(0.375,1.0),(0.47,1.0),(0.545,0.0),(1.0,0.0)]; BK=[(0.0,0.0),(0.265,0.0),(0.375,1.0),(0.54,1.0),(0.615,0.0),(1.0,0.0)]
    def stp(Q,t): return _keys(Q,t),min(1.0,abs(_keys(Q,min(1.0,t+0.008))-_keys(Q,max(0.0,t-0.008)))*4.0)
    def pose(p):
        t=p%1.0; e=_keys(EK,t); h=_keys(HK,t); k=_keys(KK,t); q=_keys(QK,t); f,fl=stp(FK,t); b,bl=stp(BK,t); drop=(0.5*(f+b))**1.25*0.185; reset(); rise=0.060*h; zb=0.225*(1-e)+(1.33-SD0)*e; pz=0.47*(1-e)+OPT.get('sn_top',0.805)*e; py=Y0+0.17*(1-e)
        ln=math.degrees(math.acos(max(-1.0,min(1.0,(zb+SD0-pz)/0.507))))*(1-smooth(max(0.0,(e-0.80)/0.20)))+3*smooth(max(0.0,(e-0.80)/0.20)); ln=ln*(1-h)-3*h
        rot('pelvis',R(ln+OPT.get('sn_hip',26)*q),'X'); move('pelvis',(0,py+0.14*q+(b*0.41-f*0.35)*0.4,pz+rise+0.005*q-0.345*q-drop)); rot('spine3',R(-10*q),'X'); rot('chest',R(-6*q),'X'); rot('neck',R(-24*(1-e)-4*q),'X')
        if not split:
          for sgn,s in ((1,'L'),(-1,'R')): leg(s,sgn,(sgn*FX,Y0-0.035-0.35*rise,0.068+rise*1.5),(sgn*(0.25+0.20*min(1,q)),-1,0.08),tuple(Vector((sgn*0.24,-0.90,-0.36)).lerp(Vector((sgn*0.10,-0.62,-0.78)),h)))
        else:
            w=min(1.0,b*1.1); leg('L',1,(FX,Y0-0.035-0.35*f-0.022*h,0.069+0.007*f+0.086*h+0.045*fl),(0.25,-1,0.08),tuple(Vector((0.22,-0.90,-0.36)).lerp(Vector((0.08,-0.62,-0.78)),h))); leg('R',-1,(-FX,Y0-0.035+0.41*b-0.022*h,0.069+max(0.086*h,0.085*w)+0.035*bl),(-0.25,-1,0.08-0.18*w),tuple(Vector((-0.22,-0.90,-0.36)).lerp(Vector((-0.06,-0.55,-0.83)),max(h,w))))
            if w>0: aim('toeR',Vector((-0.10,-1,-0.1)).lerp(Vector((-0.03,-1,0.02)),w))
        for sgn,s in ((1,'L'),(-1,'R')): rot('clav'+s,R(-sgn*(20*h*(1-k)+12*k)),'Y')
        upd(); sm=_shmid(); low=_bar_down_legs(sm,math.sqrt(SD0*SD0+0.0009),sm.y-0.03); low.z=max(low.z,0.225); by=(Y0-0.04)*0.45+sm.y*0.55; dx=GX-0.18; top=Vector((0,by,sm.z+math.sqrt(max(0.01,0.572**2-dx*dx-(by-sm.y)**2))))
        r=0.46; z=low.z+(top.z-low.z)*k; w=k; bul=OPT.get('sn_f',0.150)*math.sin(math.pi*w)**0.8 if 0<w<1 else 0.0; c=Vector((0,low.y+(top.y-low.y)*w-bul,z)); u=max(-1.0,min(1.0,(z-sm.z)/r)); g={}
        for sgn,s in ((1,'L'),(-1,'R')):
            pzz=max(-1.0,min(1.0,-u*2.2+0.25)); pl=Vector((sgn*1.0,0.65*(1-abs(u))+0.15,pzz*0.8)); pl=pl.lerp(Vector((sgn*1.0,0.3,-0.4)),smooth(max(0.0,(k-0.75)/0.25))); pn=(0,1,0) if u<0.0 else (0,-1,0.2+0.5*k)
            for _ in range(2): g[s]=arm(s,sgn,c+Vector((sgn*GX,0,0)),pl,pn,bar=(1,0,0),sq=0.03); fd=(PB['hand'+s].head-PB['fore1'+s].head).normalized(); pn=(0,-fd.z,fd.y)      # the palm follows the forearm round the bar: back, down, forward
        if OPT.get('sndbg'): print('SN %.3f e %.2f q %.2f k %.2f u %.2f'%(t,e,q,k,u),'pel',round(PB['pelvis'].head.z,3),'bar',tuple(round(v,3) for v in c),'reach %.3f'%(c+Vector((GX,0,0))-PB['upperL'].head).length,'miss %.3f'%((c+Vector((GX,0,0)))-g['L']).length)
        return dict(g=g)
    return dict(F=0.0,pose=pose,update=upd_bar(bb),cam=tuple(OPT.get('sn_cam',((2.75,Y0-2.40,1.45),(0.0,Y0-0.02,0.95),28))))

@ex
def snatch():
    # Snatch: from the floor into a full overhead squat, stand up
    return _snatch(0.0,1.12)
@ex
def snatch_from_blocks():
    # Snatch_from_Blocks: plates on blocks, bar at the knees; full catch
    return _snatch(0.46,1.12,blocks=True)
@ex
def hang_snatch():
    # Hang_Snatch: from the hang at the hips; full catch
    return _snatch(0.84,1.12)
@ex
def hang_snatch_below_knees():
    # Hang_Snatch_-_Below_Knees: from the hang just below the knees; full catch
    return _snatch(0.36,1.12)
@ex
def power_snatch():
    # Power_Snatch: from the floor, caught in a quarter squat
    return _snatch(0.0,0.36)
@ex
def power_snatch_from_blocks():
    # Power_Snatch_from_Blocks: plates on blocks, bar at the knees, caught in a quarter squat
    return _snatch(0.46,0.36,blocks=True)

@ex
def snatch_balance():
    # Snatch_Balance / Heaving_Snatch_Balance: bar on the back of the shoulders with a wide grip; short dip and drive, drop under the bar into a full overhead squat, stand up, lower
    OPT.setdefault('pronfix',1); OPT.setdefault('devmax',50); OPT.setdefault('hinge',1); GX=OPT.get('sb_gx',0.50); bb=barbell(0.225,1.05,1); FX=0.18
    activate(('rectus femoris','vastus','gluteus maximus'),('adductor magnus','acromial part of&deltoid','clavicular part of&deltoid','triceps brachii','descending part of&trapezius','longissimus','iliocostalis','soleus'),through=ERECT)
    DK=[(0.0,0.0),(0.05,0.0),(0.17,-0.095),(0.27,0.035),(0.33,0.0),(1.0,0.0)]; KK=[(0.0,0.0),(0.23,0.0),(0.42,1.0),(0.76,1.0),(0.95,0.0),(1.0,0.0)]; QK=[(0.0,0.0),(0.26,0.0),(0.43,1.12),(0.50,1.12),(0.68,0.0),(1.0,0.0)]; HK=[(0.0,0.0),(0.19,0.0),(0.27,1.0),(0.34,0.0),(1.0,0.0)]
    def pose(p):
        t=p%1.0; d=_keys(DK,t); k=_keys(KK,t); q=_keys(QK,t); h=_keys(HK,t); reset(); rot('pelvis',R(3+26*q),'X'); move('pelvis',(0,Y0+0.01+0.14*q,ZH-0.008+d-0.345*q)); rot('spine3',R(-10*q),'X'); rot('chest',R(-6*q),'X'); rot('neck',R(8*(1-k)-4*q),'X')
        for sgn,s in ((1,'L'),(-1,'R')): leg(s,sgn,(sgn*FX,Y0-0.03-0.022*h,0.069+0.082*h),(sgn*(0.30+0.15*min(1,q)),-1,0.1),tuple(Vector((sgn*0.24,-0.90,-0.36)).lerp(Vector((sgn*0.10,-0.62,-0.78)),h)))
        for sgn,s in ((1,'L'),(-1,'R')): rot('clav'+s,R(sgn*-10*(1-k)),'Z'); rot('clav'+s,R(-sgn*12*k),'Y')
        upd(); Tc=tf('chest'); c0=Tc@Vector((0,0.058,1.392)); sm=_shmid(); by=(Y0-0.04)*0.45+sm.y*0.55; by=by*q+(sm.y+0.03)*(1-q) if q<1 else by; dx=GX-0.18; c1=Vector((0,by,sm.z+math.sqrt(max(0.01,0.570**2-dx*dx-(by-sm.y)**2)))); c=c0.lerp(c1,k)+Vector((0,OPT.get('sb_b',0.115)*math.sin(math.pi*min(1.0,k*1.15)) if k<0.87 else 0.0,0)); g={}
        for sgn,s in ((1,'L'),(-1,'R')): g[s]=arm(s,sgn,c+Vector((sgn*GX,0,0)),Vector((sgn*1.0,0.25,-0.7)).lerp(Vector((sgn*1.0,0.3,-0.4)),k),Vector((0,-1,0.6)).lerp(Vector((0,-0.7,0.7)),k),bar=(1,0,0),sq=0.03)
        if OPT.get('sndbg'): print('SB %.3f q %.2f k %.2f'%(t,q,k),'bar',tuple(round(v,3) for v in c),'reach %.3f'%(c+Vector((GX,0,0))-PB['upperL'].head).length)
        return dict(g=g)
    return dict(F=0.0,pose=pose,update=upd_bar(bb),cam=tuple(OPT.get('sb_cam',((2.55,Y0-2.55,1.45),(0.0,Y0+0.03,1.04),31))))

def _jerk(mode):
    """bar on the front of the shoulders, dip and drive; mode split = feet split front/back under the bar, squat = full squat under the bar, balance = from a short split the front foot steps on"""
    OPT.setdefault('pronfix',1); OPT.setdefault('hinge',1); bb=barbell(0.225,1.05,1); GX=0.32 if mode!='squat' else 0.33; split=mode!='squat'; s0=0.0 if mode!='balance' else 0.45; SY0=0.35; SY1=0.41
    activate(('rectus femoris','vastus') if mode!='balance' else ('clavicular part of&deltoid','acromial part of&deltoid'),('gluteus maximus','long head of biceps femoris','semitendinosus','clavicular part of&deltoid','acromial part of&deltoid','triceps brachii','soleus','gastrocnemius') if mode!='balance' else ('gluteus maximus','rectus femoris','vastus','long head of biceps femoris','semitendinosus','triceps brachii'))
    DK=[(0.0,0.0),(0.05,0.0),(0.17,-0.095),(0.26,0.035 if mode!='balance' else 0.0),(0.33,0.0),(1.0,0.0)]; HK=[(0.0,0.0),(0.19,0.0),(0.26,1.0 if mode!='balance' else 0.0),(0.33,0.0),(1.0,0.0)]; AK=[(0.0,0.0),(0.22,0.0),(0.38,1.0),(0.78,1.0),(0.96,0.0),(1.0,0.0)]
    FK=[(0.0,s0),(0.255,s0),(0.385,1.0),(0.50,1.0),(0.59,0.45),(0.72,0.45 if mode=='balance' else 0.45),(1.0,0.45)] if mode=='balance' else [(0.0,0.0),(0.255,0.0),(0.385,1.0),(0.50,1.0),(0.59,0.42),(0.635,0.42),(0.71,0.0),(1.0,0.0)]      # front foot
    BK=[(0.0,s0),(1.0,s0)] if mode=='balance' else [(0.0,0.0),(0.255,0.0),(0.385,1.0),(0.58,1.0),(0.625,1.0),(0.72,0.0),(1.0,0.0)]      # rear foot
    QK=[(0.0,0.0),(0.26,0.0),(0.40,1.05),(0.47,1.05),(0.66,0.0),(1.0,0.0)]
    def stp(K,t): a=_keys(K,t); d=_keys(K,min(1.0,t+0.012))-_keys(K,max(0.0,t-0.012)); return a,min(1.0,abs(d)*4.0)
    def pose(p):
        t=p%1.0; k=_keys(AK,t); d=_keys(DK,t); h=_keys(HK,t); reset(); g={}
        if split:
            f,fl=stp(FK,t); b,bl=stp(BK,t); drop=(0.5*(f+b))**1.25*OPT.get('je_dz',0.185); yy=(b*SY1-f*SY0)*0.5; rot('pelvis',R(1),'X'); move('pelvis',(0,Y0+0.01+yy*0.80,ZH-0.008+d-drop))
            leg('L',1,(0.13,Y0-0.02-SY0*f-0.022*h,0.070+0.086*h+0.045*fl),(0.15,-1,0.2),tuple(Vector((0.10,-0.93,-0.36)).lerp(Vector((0.06,-0.62,-0.78)),h)))
            w=min(1.0,b*1.1); leg('R',-1,(-0.13,Y0-0.02+SY1*b-0.022*h,0.070+max(0.086*h,0.085*w)+0.035*bl),(-0.10,-1,-0.1),tuple(Vector((-0.10,-0.93,-0.36)).lerp(Vector((-0.04,-0.55,-0.83)),max(h,w)))); aim('toeR',Vector((-0.05,-1,-0.1)).lerp(Vector((-0.03,-1,0.02)),max(h,w)))
            q=0.0
        else:
            q=_keys(QK,t); rot('pelvis',R(3+26*q),'X'); move('pelvis',(0,Y0+0.01+0.14*q,ZH-0.008+d-0.345*q)); rot('spine3',R(-12*q),'X'); rot('chest',R(-7*q),'X'); rot('neck',R(-4*q),'X')
            for sgn,s in ((1,'L'),(-1,'R')): leg(s,sgn,(sgn*0.18,Y0-0.03-0.022*h,0.069+0.082*h),(sgn*(0.30+0.15*min(1,q)),-1,0.1),tuple(Vector((sgn*0.24,-0.90,-0.36)).lerp(Vector((sgn*0.10,-0.62,-0.78)),h)))
        for sgn,s in ((1,'L'),(-1,'R')): rot('clav'+s,R(-sgn*12*k),'Y')
        upd(); sm=_shmid(); dx=GX-0.18; by=sm.y+(0.0 if q==0 else 0.45*q*((Y0-0.04)-sm.y)); P0=Vector((0,sm.y-0.17,sm.z+0.10)); P1=Vector((0,sm.y-0.19,sm.z+0.38)); P2=Vector((0,by,sm.z+math.sqrt(max(0.01,0.570**2-dx*dx-(by-sm.y)**2)))); c=P0*(1-k)**2+P1*2*k*(1-k)+P2*k*k; rot('neck',R(10*math.sin(math.pi*min(1,k*1.4))),'X')
        for sgn,s in ((1,'L'),(-1,'R')): g[s]=arm(s,sgn,c+Vector((sgn*GX,0,0)),Vector((sgn*0.45,-1.0,-0.7)).lerp(Vector((sgn*1.0,0.1,-0.3)),k),(0,-1,0.3),bar=(1,0,0))
        if OPT.get('sndbg'): print('JE %.3f k %.2f q %.2f'%(t,k,q),'pel',tuple(round(v,3) for v in PB['pelvis'].head),'kneeR',tuple(round(v,3) for v in PB['shinR'].head),'ankR',tuple(round(v,3) for v in PB['footR'].head),'reach %.3f'%(c+Vector((GX,0,0))-PB['upperL'].head).length)
        return dict(g=g)
    return dict(F=0.0,pose=pose,update=upd_bar(bb),cam=tuple(OPT.get('je_cam',((2.75,Y0-2.30,1.45),(0.0,Y0+0.03,1.05),31))))

@ex
def split_jerk():
    # Split_Jerk: dip, drive, split the feet under the bar, recover the front foot, then the rear one, lower
    return _jerk('split')
@ex
def squat_jerk():
    # Squat_Jerk: dip, drive, drop into a full squat under the bar, stand up, lower
    return _jerk('squat')
@ex
def jerk_balance():
    # Jerk_Balance: from a short split dip, press the bar and step the front foot forward under it, step back, lower
    return _jerk('balance')
