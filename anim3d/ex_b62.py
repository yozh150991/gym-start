# batch 63: the clean family (floor / blocks / hang / below the knees, full or power catch), clean and jerk, clean and press, dumbbell clean, rack delivery.  All cycle1

def _rack_arm(k,sgn):
    """elbow direction during a clean: hanging -> high and out -> under the bar -> forward in the rack"""
    A=Vector((sgn*1.0,0.65,0.15)); B=Vector((sgn*1.0,0.25,0.75)); C=Vector((sgn*1.0,-0.20,-0.25)); D=Vector((sgn*0.45,-1.0,-0.70))
    if k<0.40: return A.lerp(B,smooth(k/0.40))
    if k<0.66: return B.lerp(C,(k-0.40)/0.26)
    return C.lerp(D,(k-0.66)/0.34)      # an even swing of the elbows under the bar: no ease in the middle, it doubled the speed of the last frames

def _rack_hand(s,sgn,h,pl,**kw):
    """solve the arm twice: the palm follows the forearm around the bar (back when hanging, down when the elbow is behind, forward in the rack), so it never flips"""
    arm(s,sgn,h,pl,(0,1,0) if (PB['upper'+s].head-h).z>0.25 else (0,0,-1),bar=(1,0,0),sq=0.03); f=(h-PB['fore1'+s].head).normalized(); q=Vector((0,-f.z,f.y))
    return arm(s,sgn,h,pl,tuple(q.normalized()) if q.length>1e-3 else (0,1,0),**kw)

def _clean(e0,q1,blocks=False,after=None,db=False,split=False,smith=None):
    """one full clean: e0 = start of the pull (0 floor .. 1 standing), q1 = catch depth (1 = front squat at parallel, 0.35 = power catch); after = None / press / jerk"""
    OPT.setdefault('pronfix',1); OPT.setdefault('devmax',50); OPT.setdefault('hinge',1); GX=OPT.get('cl_gx',0.30); FX=0.16; SD0=math.sqrt(0.583**2-(GX-0.18)**2-0.03**2)
    if db: GX=0.30; ds=[dumbbell(0.062,0.070,0.075),dumbbell(0.062,0.070,0.075)]
    elif smith is None: bb=barbell(0.225,1.05,1)
    else: bb=barbell(); _smith_frame(smith); sl={sx:box('slide',(0,0,0),(0.07,0.09,0.12),STEEL) for sx in (1,-1)}
    legs=('rectus femoris','vastus','gluteus maximus'); ham=('long head of biceps femoris','semitendinosus','semimembranosus','gluteus maximus'); sh=('clavicular part of&deltoid','acromial part of&deltoid','triceps brachii')
    prim=sh[:2]+legs[:2] if after else (ham if (q1<0.6 or e0<0.1) else legs); sec=tuple(x for x in legs+ham+sh[:2]+(('triceps brachii',) if after else ())+('descending part of&trapezius','longissimus','iliocostalis','gastrocnemius','soleus') if x not in prim); activate(prim,sec,through=ERECT)
    if blocks:
        zb=0.225*(1-e0)+(1.33-SD0)*e0-0.225
        for sx in (1,-1): box('blk',(sx*0.935,Y0-0.19,zb/2),(0.20,0.62,zb),mat('blkw',(0.42,0.27,0.15),0.6))
    m=1.0 if not after else 0.655       # with a press or jerk the clean takes the first two thirds of the clock
    def K(*a): return [(0.0,a[0][1])]+[(t*m,v) for t,v in a if t>0]
    end=(0.72,0.86,0.82,0.96) if not after else (0.845/m,0.935/m,0.90/m,0.985/m); one=1.0/m
    EK=K((0,e0),(0.05,e0),(0.25,1.0),(end[2],1.0),(end[3],e0),(one,e0)); HK=K((0,0.0),(0.19,0.0),(0.27,1.0),(0.35,0.0),(one,0.0)); KK=K((0,0.0),(0.235 if not after else 0.225,0.0),(0.390 if not after else 0.420,1.0),(end[0],1.0),(end[1],0.0),(one,0.0)); QK=K((0,0.0),(0.27,0.0),(0.40,q1),(0.46,q1),(0.60,0.0),(end[0],0.0),(end[0]+0.06,0.10),(end[1],0.0),(one,0.0))
    OK=[(0.0,0.0),(1.0,0.0)]; DK=OK; FK=OK; BK=OK; H2=OK
    if after=='press': OK=[(0.0,0.0),(0.44,0.0),(0.58,1.0),(0.67,1.0),(0.80,0.0),(1.0,0.0)]
    if after=='jerk': DK=[(0.0,0.0),(0.44,0.0),(0.505,-0.095),(0.55,0.035),(0.585,0.0),(1.0,0.0)]; H2=[(0.0,0.0),(0.515,0.0),(0.552,1.0),(0.585,0.0),(1.0,0.0)]; OK=[(0.0,0.0),(0.53,0.0),(0.615,1.0),(0.745,1.0),(0.835,0.0),(1.0,0.0)]; FK=[(0.0,0.0),(0.547,0.0),(0.615,1.0),(0.665,1.0),(0.710,0.0),(1.0,0.0)]; BK=[(0.0,0.0),(0.547,0.0),(0.615,1.0),(0.705,1.0),(0.750,0.0),(1.0,0.0)]
    if split: FK=[(0.0,0.0),(0.265,0.0),(0.375,1.0),(0.47,1.0),(0.545,0.0),(1.0,0.0)]; BK=[(0.0,0.0),(0.265,0.0),(0.375,1.0),(0.54,1.0),(0.615,0.0),(1.0,0.0)]
    def stp(Q,t): return _keys(Q,t),min(1.0,abs(_keys(Q,min(1.0,t+0.008))-_keys(Q,max(0.0,t-0.008)))*4.0)
    def pose(p):
        t=p%1.0; e=_keys(EK,t); h=max(_keys(HK,t),_keys(H2,t)); k=_keys(KK,t); q=_keys(QK,t); o=_keys(OK,t); d=_keys(DK,t); f,fl=stp(FK,t); b,bl=stp(BK,t); reset(); rise=0.060*_keys(HK,t); zb=(0.225 if not db else 0.30)*(1-e)+(1.33-SD0)*e; pz=0.47*(1-e)+0.805*e; py=Y0+0.17*(1-e); w1=smooth(max(0.0,(e-0.80)/0.20))
        ln=math.degrees(math.acos(max(-1.0,min(1.0,(zb+SD0-pz)/0.507))))*(1-w1)+3*w1; h1=_keys(HK,t); ln=ln*(1-h1)-3*h1; drop=(0.5*(f+b))**1.25*0.185; yy=(b*0.41-f*0.35)*0.5
        rot('pelvis',R(ln+22*q),'X'); move('pelvis',(0,py+0.13*q+yy*0.8-((0.022*k-0.075*math.sin(math.pi*k)**1.5) if smith is not None else 0.0),pz+rise+d-drop-0.335*q)); rot('spine3',R(-11*q),'X'); rot('chest',R(-6*q),'X'); rot('neck',R(-24*(1-e)-4*q+10*math.sin(math.pi*min(1,o*1.4))),'X')
        hz=0.086*h1 if h1>0 else 0.0; h2=_keys(H2,t); hz=max(hz,0.082*h2); hh=max(h1,h2)
        leg('L',1,(FX,Y0-0.035-0.35*f-0.022*hh,0.069+hz+0.007*f+0.045*fl),(0.25+0.20*min(1,q),-1,0.08),tuple(Vector((0.20,-0.91,-0.36)).lerp(Vector((0.08,-0.62,-0.78)),hh)))
        w=min(1.0,b*1.1); leg('R',-1,(-FX,Y0-0.035+0.41*b-0.022*hh,0.069+max(hz,0.085*w)+0.035*bl),(-0.25-0.20*min(1,q),-1,0.08-0.18*w),tuple(Vector((-0.20,-0.91,-0.36)).lerp(Vector((-0.06,-0.55,-0.83)),max(hh,w)))); 
        if w>0: aim('toeR',Vector((-0.10,-1,-0.1)).lerp(Vector((-0.03,-1,0.02)),w))
        for sgn,s in ((1,'L'),(-1,'R')): rot('clav'+s,R(-sgn*(18*h1*(1-k)+5*math.sin(math.pi*k)+12*o)),'Y')
        upd(); sm=_shmid(); g={}
        if db:
            for sgn,s in ((1,'L'),(-1,'R')):
                sp=PB['upper'+s].head.copy(); dxx=GX-abs(sp.x); lo=Vector((sgn*GX,sp.y-0.02-0.10*(1-e),0)); lo.z=max(0.14,sp.z-math.sqrt(0.583**2-dxx*dxx-(lo.y-sp.y)**2)); hi=Vector((sgn*0.215,sp.y-0.180,sp.z+0.062)); c=lo.lerp(hi,k)+Vector((sgn*0.03,-0.13,0.0))*math.sin(math.pi*k); ax=Vector((0.0,1.0,0.0)).lerp(Vector((-sgn*0.25,1.0,0.12)),k).normalized()
                md=Vector((-sgn,0,0))
                for _ in range(3): g[s]=arm(s,sgn,c,_rack_arm(k,sgn).lerp(Vector((sgn*0.35,0.4,-1.0)),0.55*smooth(k)),md,bar=tuple(ax)); fd=(PB['hand'+s].head-PB['fore1'+s].head).normalized(); ax=md.cross(fd).normalized()      # neutral grip: the dumbbell turns with the forearm
                g[s+'x']=ax
            return dict(g=g)
        low=_bar_down_legs(sm,math.sqrt(SD0*SD0+0.0009),sm.y-0.03); low.z=max(low.z,0.225); P0=Vector((0,sm.y-0.17,sm.z+0.10)); c=low.lerp(P0,k)-Vector((0,OPT.get('cl_f',0.13)*math.sin(math.pi*k)**0.8 if 0<k<1 else 0.0,0))
        if smith is not None:
            sz=c.z; c=Vector((0,smith,sz))
            if k<0.05: c.z=max(sz,sm.z-math.sqrt(SD0*SD0-(smith-sm.y)**2))
        if o>0: dx=GX-0.18; P1=Vector((0,sm.y-0.19,sm.z+0.38)); P2=Vector((0,sm.y,sm.z+math.sqrt(0.570**2-dx*dx))); c=P0*(1-o)**2+P1*2*o*(1-o)+P2*o*o
        for sgn,s in ((1,'L'),(-1,'R')): pl=_rack_arm(k,sgn).lerp(Vector((sgn*1.0,0.1,-0.3)),o); g[s]=_rack_hand(s,sgn,c+Vector((sgn*GX,0,0)),pl,bar=(1,0,0),sq=0.03)
        if OPT.get('cldbg'): print('CL %.3f e %.2f q %.2f k %.2f o %.2f'%(t,e,q,k,o),'pel',round(PB['pelvis'].head.z,3),'bar',tuple(round(v,3) for v in c),'el',tuple(round(v,3) for v in PB['fore1L'].head),'reach %.3f'%(c+Vector((GX,0,0))-PB['upperL'].head).length,'miss %.3f'%((c+Vector((GX,0,0)))-g['L']).length)
        return dict(g=g)
    def upd_db(st_,p):
        for n,s in enumerate('LR'): place(ds[n],st_['g'][s],st_['g'][s+'x'])
    def upd_sm(st_,p):
        g=st_['g']; c=(g['L']+g['R'])/2; place(bb,c,Vector((1,0,0)))
        for sx in (1,-1): sl[sx].location=(sx*0.66,c.y,c.z)
    return dict(F=0.0,pose=pose,update=upd_db if db else (upd_sm if smith is not None else upd_bar(bb)),cam=tuple(OPT.get('cl_cam',((2.75,Y0-2.40,1.45),(0.0,Y0-0.02,0.95),28) if after else ((2.60,Y0-2.40,1.40),(0.0,Y0-0.04,0.80),30))))

@ex
def clean():
    # Clean: from the floor into a full front squat, stand up
    return _clean(0.0,1.08)
@ex
def clean_from_blocks():
    # Clean_from_Blocks: plates on blocks, bar at the knees; full catch
    return _clean(0.46,1.08,blocks=True)
@ex
def hang_clean():
    # Hang_Clean: from the hang at mid thigh; full catch
    return _clean(0.82,1.08)
@ex
def hang_clean_below_knees():
    # Hang_Clean_-_Below_the_Knees: from the hang just below the knees; full catch
    return _clean(0.36,1.08)
@ex
def power_clean():
    # Power_Clean: from the floor, caught in a quarter squat
    return _clean(0.0,0.36)
@ex
def power_clean_from_blocks():
    # Power_Clean_from_Blocks: plates on blocks, caught in a quarter squat
    return _clean(0.46,0.36,blocks=True)
@ex
def clean_and_jerk():
    # Clean_and_Jerk: full clean, then dip, drive and split jerk
    return _clean(0.0,1.08,after='jerk')
@ex
def clean_and_press():
    # Clean_and_Press: power clean, then a strict press
    return _clean(0.0,0.36,after='press')
@ex
def dumbbell_clean():
    # Dumbbell_Clean: two dumbbells from below the knees to the shoulders, caught in a quarter squat
    return _clean(0.36,0.36,db=True)
@ex
def rack_delivery():
    # Rack_Delivery: standing, the bar held at the lower chest with the elbows high; turn the elbows around the bar and deliver it to the shoulders without raising it, back
    OPT.setdefault('pronfix',1); OPT.setdefault('devmax',50); OPT.setdefault('hinge',1); GX=0.30; bb=barbell(0.225,1.05,1); activate(('clavicular part of&deltoid','acromial part of&deltoid'),('descending part of&trapezius','extensor carpi','flexor carpi','brachioradialis'))
    def pose(p):
        e=smooth(p); k=0.50+0.50*e; reset(); rot('pelvis',R(3),'X'); move('pelvis',(0,Y0+0.01,ZH-0.010)); stand_legs(wx=0.14,foot_out=0.15)
        for sgn,s in ((1,'L'),(-1,'R')): rot('clav'+s,R(-sgn*(12*(1-e)+3)),'Y')
        upd(); sm=_shmid(); a=Vector((0,sm.y-0.185,sm.z-0.10)); P0=Vector((0,sm.y-0.17,sm.z+0.10)); c=a.lerp(P0,e)-Vector((0,0.05*math.sin(math.pi*e),0)); g={}
        for sgn,s in ((1,'L'),(-1,'R')): g[s]=_rack_hand(s,sgn,c+Vector((sgn*GX,0,0)),_rack_arm(k,sgn),bar=(1,0,0),sq=0.03)
        if OPT.get('cldbg'): print('RD %.2f'%p,'el',tuple(round(v,3) for v in PB['fore1L'].head),'bar',tuple(round(v,3) for v in c))
        return dict(g=g)
    return dict(F=0.0,pose=pose,update=upd_bar(bb),cam=tuple(OPT.get('rd_cam',((1.90,Y0-1.95,1.65),(0.0,Y0-0.04,1.20),40))))
