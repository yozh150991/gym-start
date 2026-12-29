# batch 67: the sled — push, prowler sprint, harness drag, overhead backward walk, backward drag, forward drag with press, row, reverse fly, overhead triceps extension, bear crawl drag.  Cyclic, on a scrolling track
SLED=mat('sledm',(0.42,0.03,0.025),0.45,0.2); STRP=mat('strap',(0.72,0.40,0.03),0.7)

def _sled(push=None):
    """loaded sled as a group, origin on the floor in its middle, front toward -y; push = 'high' (two uprights at the rear) / 'low' (a low push bar)"""
    e=group('sled')
    for sx in (1,-1): attach(box('sks',(sx*0.25,0,0.030),(0.065,0.98,0.045),SLED,bev=0.012),e); attach(beam('skf',(sx*0.25,-0.47,0.035),(sx*0.25,-0.58,0.11),0.040,SLED),e)
    for y in (-0.30,0.0,0.30): attach(box('skc',(0,y,0.075),(0.52,0.06,0.045),SLED,bev=0.008),e)
    attach(cyl('skp',(0,0,0.08),(0,0,0.52),0.024,STEEL),e)
    for j in range(4): attach(cyl('skw',(0,0,0.105+0.052*j),(0,0,0.147+0.052*j),0.215,IRON),e)
    if push:
        for sx in (1,-1): attach(cyl('sph',(sx*0.25,0.40,0.05),(sx*0.25,0.40,1.12 if push=='high' else 0.70),0.022,STEEL),e); attach(cyl('spg',(sx*0.25,0.40,0.80 if push=='high' else 0.45),(sx*0.25,0.40,1.12 if push=='high' else 0.70),0.0245,GRIPM),e); attach(beam('spb',(sx*0.25,-0.10,0.07),(sx*0.25,0.40,0.42),0.030,SLED),e)
        attach(cyl('spx',(-0.25,0.40,0.62 if push=='high' else 0.70),(0.25,0.40,0.62 if push=='high' else 0.70),0.020 if push=='high' else 0.0245,STEEL if push=='high' else GRIPM),e)
    return e

def _hitch(sl,xs=(0.0,),belt=False):
    """how the strap is fixed to the sled: a cross bar between the raised skid tips, a steel ring round it (held by two collars) and a carabiner; every strap ends in a sewn sleeve on the carabiner.
    hook(i, far points, sled y, side of the front) places the parts of ring i and returns the strap end points"""
    attach(cyl('htb',(-0.25,-0.555,0.098),(0.25,-0.555,0.098),0.018,SLED),sl); n=len(xs); RG=[_torus('hrg',(0,0,0),(1,0,0),0.033,0.0065,STEEL) for _ in xs]; CB=[_tube('hcb',0.0052,STEEL) for _ in xs]; SL=[[cyl('hsl',(0,0,0),(0,0,0.05),0.0125,GRIPM) for _ in range(2)] for _ in xs]
    for x in xs:
        for e in (0.018,-0.018): attach(cyl('hcl',(x+e-0.005,-0.555,0.098),(x+e+0.005,-0.555,0.098),0.026,STEEL),sl)
    DR=_torus('hdr',(0,0,0),(1,0,0),0.018,0.004,STEEL) if belt else None
    def hook(i,far,y,sg):
        B=Vector((xs[i],y+sg*0.555,TZ+0.098)); m=sum((Vector(f) for f in far),Vector((0,0,0)))/len(far); d=(m-B).normalized(); q=d.cross(Vector((0,0,1)).cross(d)).normalized(); q=d.cross(q).normalized(); RG[i].location=B+d*0.0085; u=B+d*0.030; v=B+d*0.112; w=0.017
        dy=Vector((0,d.y,d.z)).normalized(); RG[i].location=B+dy*0.0085; _set_tube(CB[i],[u+q*w,v+q*w,v-q*w,u-q*w],closed=True,rnd=0.016); E=v-d*0.006
        for j in (0,1):
            f=Vector(far[min(j,len(far)-1)]); e=(f-E).normalized(); setcyl(SL[i][j],E-e*0.008,E+e*0.060)
        if DR: DR.location=Vector(far[0])+(E-Vector(far[0])).normalized()*0.012
        return E
    return hook

def _lean_walk(t,go,lean,neck,spi=0.0):
    """walking pose of _walk with an extra forward lean of the trunk about the hips and the head kept up"""
    w=go(t); rot('pelvis',R(lean),'X'); 
    if spi: rot('spine2',R(spi),'X')
    rot('neck',R(-neck),'X'); upd(); return w

def _relegs(t,YF,TR,sf,x,lift,heel,push,zt=TZ):
    """legs of the walking cycle solved again after the trunk was moved"""
    yT=YF+TR; sw=1-sf; YK=[(i*sf/6,YF+TR*i/6) for i in range(7)]+[(sf+sw*0.30,yT-0.39*TR),(sf+sw*0.60,yT-0.89*TR),(sf+sw*0.85,yT-1.06*TR)]
    ZK=[(0.0,0.0022*max(0,heel)),(0.07,0.0),(sf*0.35,0.0),(sf*0.7,0.0),(sf,0.004),(sf+sw*0.25,0.035*lift),(sf+sw*0.5,0.045*lift),(sf+sw*0.8,0.080*lift)]; PK=[(0.0,heel),(0.09,min(heel,0)),(sf*0.42,min(heel,0)-2),(sf*0.68,min(heel,0)-6),(sf*0.88,-push*0.60),(sf+0.02,-push),(sf+sw*0.36,-push*0.75),(sf+sw*0.65,min(heel,0)-6),(sf+sw*0.86,heel)]
    for sgn,s,ph in ((1,'L',0.0),(-1,'R',0.5)):
        u=(t+ph)%1.0; f=_per(PK,u); tw=1.0 if u<sf else max(0.0,1-(u-sf)/0.12); a=-R(f); own=Vector((sgn*0.06,-math.cos(a),-math.sin(a))); _ball_leg(s,sgn,(sgn*x,Y0+_per(YK,u),zt+BZ0+max(0.0,_per(ZK,u))),f,pole=(0.14,-1,0.25),toe=tuple(own.lerp(Vector((sgn*0.06,-1,0)),tw) if f<0 else own))
    upd()

def _drive(t,pz,py,lean,neck,bob,turn=4,spi=0.0,G=None):
    """trunk leaning by lean degrees over driving legs G = (YF, TR, sf, x, lift, heel, push)"""
    w=math.cos(2*math.pi*t); reset(); move('pelvis',(0.010*math.sin(2*math.pi*t),Y0+py,TZ+pz+bob*math.cos(4*math.pi*(t-0.30)))); rot('pelvis',R(lean),'X'); rot('pelvis',R(-turn*w),'Z'); rot('spine2',R(turn*w),'Z')
    if spi: rot('chest',R(spi),'X')
    rot('neck',R(-neck),'X'); _relegs(t,*G); return w

def _sled_pusher(low):
    OPT.setdefault('hinge',1); OPT.setdefault('pronfix',1); activate(CARDP if not low else ('long head of biceps femoris','semitendinosus','semimembranosus','gluteus maximus'),(CARDS if not low else CARDP+('gastrocnemius','soleus'))+('triceps brachii','sternocostal head of pectoralis major','clavicular part of&deltoid'))
    G=(0.03,0.40,0.60,0.115,1.2,-12,40) if not low else (0.02,0.50,0.46,0.095,2.6,-16,48); SP=G[1]/G[2]; scr=_track(SP,gap=0.44,w=1.0,y0=-2.10,y1=1.05); sl=_sled('low' if low else 'high'); lean,neck,pz=(50,34,0.735) if not low else (62,44,0.700)
    HY=[None]
    def pose(p):
        t=p%1.0; _drive(t,pz,-0.02,lean,neck,0.008,G=G); sm=_shmid(); hz=1.00 if not low else 0.70
        if HY[0] is None: d=sm.z-hz-TZ; HY[0]=sm.y-math.sqrt(max(0.01,0.545**2-d*d))
        g={}
        for sgn,s in ((1,'L'),(-1,'R')): g[s]=arm(s,sgn,(sgn*0.25,HY[0],hz+TZ),(sgn*0.8,0.3,-0.6),(-sgn*0.25,-1,0) if not low else (0,-0.5,-1),bar=(0,0,1) if not low else (1,0,0),sq=0.03) if not low else arm(s,sgn,(sgn*0.17,HY[0],hz+TZ),(sgn*0.8,0.3,-0.4),(0,-0.6,-1),bar=(1,0,0),sq=0.03)
        return dict(t=t,g=g)
    def update(st_,p): scr(st_['t']); sl.location=(0,HY[0]-0.40,TZ)
    return dict(F=0.0,pose=pose,update=update,cam=tuple(OPT.get('sp_cam',((3.15,Y0-1.95,1.30),(0.0,Y0-0.55,0.62),34))))
@ex
def sled_push():
    # Sled_Push: arms straight on the uprights, trunk leaning about 45 degrees, short driving steps, full extension of the hip and knee behind the body
    return _sled_pusher(False)
@ex
def prowler_sprint():
    # Prowler_Sprint: hands on the low bar, flat back, quick powerful running steps
    return _sled_pusher(True)

def _belt(z0=0.955):
    """a waist belt fitted to the outline of the body (rest pose, arms left out); put() moves it with the pelvis and returns the strap point at the back"""
    import numpy as np; o=bpy.data.objects['Body']; n=len(o.data.vertices); V=np.empty(n*3,np.float32); o.data.vertices.foreach_get('co',V); V=V.reshape(-1,3)@np.array(o.matrix_world.to_3x3()).T.astype(np.float32)+np.array(o.matrix_world.translation,dtype=np.float32); N=28; rows=[]
    for i in range(4):
        z=z0+0.014*i; D=V[(np.abs(V[:,2]-z)<0.012)&(np.abs(V[:,0])<0.205)&(np.abs(V[:,1]-Y0)<0.24)]; c=np.array([0.0,(D[:,1].min()+D[:,1].max())/2]); a=np.arctan2(D[:,1]-c[1],D[:,0]); r=np.hypot(D[:,1]-c[1],D[:,0]); k=((a%(2*math.pi))/(2*math.pi)*N).astype(int)%N; R_=np.array([r[k==j].max() if (k==j).any() else 0.0 for j in range(N)])
        for _ in range(3): R_=np.maximum(R_,(np.roll(R_,1)+np.roll(R_,-1))/2)
        rows.append([Vector(((R_[j]+0.007)*math.cos(2*math.pi*(j+0.5)/N),c[1]+(R_[j]+0.007)*math.sin(2*math.pi*(j+0.5)/N),z)) for j in range(N)])
    if OPT.get('gdbg'): print('BELT',[tuple(round(x,3) for x in rows[1][j]) for j in (0,7,14,21)])
    b=[_tube('blt%d'%i,0.0085,GRAPH) for i in range(4)]
    def put():
        T=tf('pelvis')
        for o_,P in zip(b,rows): _set_tube(o_,[T@q for q in P],closed=True,rnd=0.01)
        return T@Vector((0,max(q.y for q in rows[2])+0.006,z0+0.021))
    return put

@ex
def sled_drag_harness():
    # Sled_Drag_-_Harness: a belt with a strap to the sled behind; lean in the direction of travel, push the floor away through the hips and knees, arms work as in walking
    OPT.setdefault('hinge',1); activate(CARDP,CARDS); G=(-0.16,0.42,0.62,0.105,1.0,2,40); SP=G[1]/G[2]; scr=_track(SP,gap=0.48,w=0.95,y0=-1.05,y1=2.55); sl=_sled(); hk=_hitch(sl,belt=True); sl.rotation_euler=(0,0,0); st=_tube('sdr',0.009,STRP); put=_belt()
    def pose(p):
        t=p%1.0; w=_drive(t,0.765,-0.03,24,14,0.009,G=G)
        for sgn,s in ((1,'L'),(-1,'R')): _swing_arm(s,sgn,6-sgn*30*math.cos(2*math.pi*(t-0.02)),66-sgn*8*w,inw=0.0,out=0.24)
        return dict(t=t)
    def update(st_,p): scr(st_['t']); a=put(); sl.location=(0,Y0+1.95,TZ); _set_tube(st,[a,hk(0,[a],Y0+1.95,-1)])
    return dict(F=0.0,pose=pose,update=update,cam=tuple(OPT.get('sh_cam',((3.55,Y0-0.95,1.40),(0.0,Y0+0.62,0.76),31))))

def _handles():
    return {s:cyl('sh'+s,(0,0,0),(0,0,0.13),0.0155,GRIPM) for s in 'LR'},{s:_tube('sst'+s,0.0065,STRP) for s in 'LR'}
def _put_handles(H,S,g,ax,end):
    """grip cylinders along ax through the fists and a V of straps from both ends of each grip to the sled ring"""
    for s in 'LR': a=Vector(ax[s]).normalized(); setcyl(H[s],g[s]-a*0.062,g[s]+a*0.062); e=Vector(end[s]); d=(e-g[s]).normalized(); k=g[s]+d*0.16; _set_tube(S[s],[k,g[s]-a*0.060,g[s]+a*0.060,k,e],rnd=0.004)

def _back_walk(mode):
    """facing the sled and walking backwards: over = handles held straight above the head, drag = leaning back, arms straight at waist height"""
    OPT.setdefault('hinge',1); OPT.setdefault('pronfix',1); over=mode=='over'
    if over: activate(('clavicular part of&deltoid','acromial part of&deltoid'),('gastrocnemius','rhomboid','transverse part of&trapezius','rectus femoris','vastus','triceps brachii'))
    else: activate(CARDP,CARDS+('flexor digitorum superficialis','flexor carpi','longissimus','iliocostalis'),through=ERECT)
    G=(-0.33,0.34,0.62,0.105,0.8,6,30) if over else (-0.46,0.36,0.62,0.120,0.75,4,26); SP=G[1]/G[2]; scr=_track(SP,gap=0.48,w=0.95,y0=-2.75,y1=0.95); sl=_sled(); hk=_hitch(sl); H,S=_handles(); SY=Y0-2.15
    def pose(p):
        t=p%1.0; tb=(1-t)%1.0
        if over: _drive(tb,0.790,-0.02,2,0,0.007,turn=2,G=G)
        else: _drive(tb,0.690,0.07,-4,4,0.007,turn=2,spi=10,G=G)
        sm=_shmid(); g={}; ax={}
        for sgn,s in ((1,'L'),(-1,'R')): rot('clav'+s,R(-sgn*12) if over else R(-sgn*2),'Y')
        upd()
        for sgn,s in ((1,'L'),(-1,'R')):
            sh=PB['upper'+s].head.copy()
            if over: g[s]=arm(s,sgn,sh+Vector((-sgn*0.02,-0.045,0.560)),(sgn*1.0,0.2,0.0),(0,-1,0.1),bar=(1,0,0),sq=0.03)
            else: d=Vector((-sgn*0.10,-0.82,-0.56)).normalized(); g[s]=arm(s,sgn,sh+d*0.572,(sgn*0.8,0.3,-0.5),(-sgn,0,0),bar=(0,0.5,1),sq=0.03)
            ax[s]=PB['index0'+s].head-PB['little0'+s].head
        return dict(t=t,g=g,ax=ax)
    def update(st_,p): scr(-st_['t']); sl.location=(0,SY,TZ); sl.rotation_euler=(0,0,math.pi); E=hk(0,[st_['g']['L'],st_['g']['R']],SY,1); _put_handles(H,S,st_['g'],st_['ax'],{'L':E,'R':E})
    return dict(F=0.0,pose=pose,update=update,cam=tuple(OPT.get('bw_cam',((3.55,Y0-1.75,1.50),(0.0,Y0-0.85,0.98),30) if over else ((3.45,Y0-1.75,1.35),(0.0,Y0-0.88,0.76),32))))
@ex
def sled_overhead_backward_walk():
    # Sled_Overhead_Backward_Walk
    return _back_walk('over')
@ex
def backward_drag():
    # Backward_Drag: lean back against the load, arms straight, short steps extending the knees
    return _back_walk('drag')

@ex
def forward_drag_with_press():
    # Forward_Drag_with_Press: back to the sled, a handle in each hand; walk forward leaning in and press the handles forward with every step
    OPT.setdefault('hinge',1); OPT.setdefault('pronfix',1); activate(('sternocostal head of pectoralis major','clavicular head of pectoralis major'),('triceps brachii','clavicular part of&deltoid','serratus anterior')+CARDP+CARDS[:4]); G=(-0.20,0.38,0.64,0.110,0.95,4,38); SP=G[1]/G[2]; scr=_track(SP,gap=0.46,w=0.95,y0=-1.25,y1=2.35); sl=_sled(); hk=_hitch(sl,(0.185,-0.185)); H,S=_handles(); SY=Y0+1.80
    def pose(p):
        t=p%1.0; k=(1-math.cos(4*math.pi*(t-0.06)))/2; k=k*k*(3-2*k)*0.6+k*0.4; _drive(t,0.770,-0.03,22,14,0.008,turn=2,G=G); T3=tf('chest').to_3x3(); g={}; ax={}
        for sgn,s in ((1,'L'),(-1,'R')): rot('clav'+s,R(-sgn*14*k),'Z')
        upd()
        for sgn,s in ((1,'L'),(-1,'R')):
            sh=PB['upper'+s].head.copy(); a=sh+T3@Vector((sgn*0.12,-0.13,-0.10)); b=sh+T3@Vector((-sgn*0.01,-0.565,0.03)); w=a.lerp(b,k); g[s]=arm(s,sgn,w,T3@Vector((sgn*1.0,0.35,-0.25)),T3@Vector((0,-0.25,-1)),bar=(1,0,0),sq=0.03); ax[s]=PB['index0'+s].head-PB['little0'+s].head
        return dict(t=t,g=g,ax=ax)
    def update(st_,p): scr(st_['t']); sl.location=(0,SY,TZ); _put_handles(H,S,st_['g'],st_['ax'],{'L':hk(0,[st_['g']['L']],SY,-1),'R':hk(1,[st_['g']['R']],SY,-1)})
    return dict(F=0.0,pose=pose,update=update,cam=tuple(OPT.get('fp_cam',((3.55,Y0-1.05,1.45),(0.0,Y0+0.45,0.80),31))))

def _sled_pull(mode):
    """standing work on the sled: pull it by D (row / reverse fly, facing it) or draw it with a triceps extension (facing away), then let the arms return while stepping away by D to tighten the strap"""
    OPT.setdefault('hinge',1); OPT.setdefault('pronfix',1); tri=mode=='tri'; D={'row':0.34,'fly':0.26,'tri':0.30}[mode]; di=-1 if tri else 1; H,S=_handles(); sl=_sled(); hk=_hitch(sl); SD=2.20 if not tri else 1.95; scr=_track(D,gap=D,w=0.95,y0=-2.85 if not tri else -0.95,y1=0.85 if not tri else 2.60)
    activate(*{'row':(('rhomboid','transverse part of&trapezius','latissimus dorsi'),('biceps brachii','brachialis','teres major','scapular spinal part of deltoid','brachioradialis')),'fly':(('scapular spinal part of deltoid',),('rhomboid','transverse part of&trapezius','infraspinatus','teres minor')),'tri':(('triceps brachii',),('anconeus','rectus abdominis'))}[mode])
    AK=[(0.0,0.0),(0.04,0.0),(0.30,1.0),(0.40,1.0),(0.62,0.0),(1.0,0.0)]; BK=[(0.0,0.0),(0.47,0.0),(0.93,1.0),(1.0,1.0)]; F1=[(0.0,0.0),(0.45,0.0),(0.67,1.0),(1.0,1.0)]; L1=[(0.0,0.0),(0.45,0.0),(0.56,1.0),(0.67,0.0),(1.0,0.0)]; F2=[(0.0,0.0),(0.70,0.0),(0.93,1.0),(1.0,1.0)]; L2=[(0.0,0.0),(0.70,0.0),(0.815,1.0),(0.93,0.0),(1.0,0.0)]; st0={'L':0.11 if mode!='row' else 0.0,'R':-0.11 if mode!='row' else 0.0}
    if tri: st0={'L':-0.17,'R':0.17}
    def pose(p):
        t=p%1.0; k=_keys(AK,t); b=_keys(BK,t); reset(); lean=(-3 if not tri else 13); move('pelvis',(0,Y0+0.03 if not tri else Y0-0.0,TZ+0.775 if not tri else TZ+0.785)); rot('pelvis',R(lean+(12-10*k if mode=='row' else 5)),'X') if not tri else rot('pelvis',R(lean),'X'); rot('neck',R(-6),'X')
        for sgn,s,F_,L_ in ((1,'L',F1,L1),(-1,'R',F2,L2)): wf=di*D*(_keys(F_,t)-b); z=0.05*_keys(L_,t); f=-16*_keys(L_,t)-(14 if tri and s=='R' else 0); _ball_leg(s,sgn,(sgn*0.135,Y0-0.150+st0[s]+wf,TZ+BZ0+z),f,x_out=0.12,pole=(0.18,-1,0.2),toe=(sgn*0.12,-1,0) if z<=0.0005 else None)
        for sgn,s in ((1,'L'),(-1,'R')):
            if not tri: rot('clav'+s,R(sgn*(-12+26*k)),'Z')
            else: rot('clav'+s,R(-sgn*16),'Y')
        upd(); T3=tf('chest').to_3x3(); g={}; ax={}
        for sgn,s in ((1,'L'),(-1,'R')):
            sh=PB['upper'+s].head.copy()
            if mode=='row': a=sh+Vector((-sgn*0.06,-0.545,-0.17)); c=Vector((sgn*0.215,sh.y-0.075,sh.z-0.285)); w=a.lerp(c,k)-Vector((0,0,0.03*math.sin(math.pi*k))); g[s]=arm(s,sgn,w,(sgn*0.45,0.9,-0.5),(-sgn,0,0),bar=(0,-0.25,1),sq=0.03)
            elif mode=='fly': th=R(4+84*k); el=R(-24+30*k); d=Vector((sgn*math.sin(th)*math.cos(el),-math.cos(th)*math.cos(el),math.sin(el))); g[s]=arm(s,sgn,sh+d*0.560,(sgn*0.3*(1-k)+0.0,0.5+0.3*k,-0.9),tuple(Vector((-sgn,0,0)).lerp(Vector((0,-1,0)),smooth(k))),bar=(0,-0.1,1),sq=0.03)
            else: u=Vector((-sgn*0.10,-0.16+0.10*k,1.0)).normalized(); lu=PB['upper'+s].bone.length; e=sh+u*lu; ph=R(118*(1-k)+4); f=Vector((-sgn*0.12,math.sin(ph),math.cos(ph))).normalized(); w=e+f*0.285; g[s]=arm(s,sgn,w,tuple(e-(sh+w)/2),(-sgn,0,0),bar=tuple(Vector((0,math.cos(ph),-math.sin(ph)))),sq=0.03)
            ax[s]=PB['index0'+s].head-PB['little0'+s].head
        if OPT.get('gdbg'): print('SL %.3f k %.2f'%(t,k),[(s,tuple(round(x,3) for x in g[s])) for s in 'LR'],[(s,round((PB['foot'+s].head-PB['thigh'+s].head).length,3)) for s in 'LR'])
        return dict(t=t,g=g,ax=ax,b=b)
    L0=[None]
    def update(st_,p):
        g=st_['g']; t=st_['t']; k=_keys([(0.0,0.0),(0.04,0.0),(0.30,1.0),(1.0,1.0)],t)      # the sled only ever moves toward the lifter, during the pull
        y=(Y0-SD)+D*k-D*st_['b'] if not tri else (Y0+SD)-D*k+D*st_['b']; sl.location=(0,y,TZ); sl.rotation_euler=(0,0,math.pi if not tri else 0); scr(-di*st_['b']); E=hk(0,[g['L'],g['R']],y,1 if not tri else -1); _put_handles(H,S,g,st_['ax'],{'L':E,'R':E})
    return dict(F=0.0,pose=pose,update=update,cam=tuple(OPT.get('sl_cam',((3.35,Y0-1.75,1.55),(0.0,Y0-0.80,0.86),31) if not tri else ((3.35,Y0-1.05,1.55),(0.0,Y0+0.62,1.00),30))))
@ex
def sled_row():
    # Sled_Row: facing the sled, pull the handles to the waist with the elbows back, step back to tighten the strap
    return _sled_pull('row')
@ex
def sled_reverse_flye():
    # Sled_Reverse_Flye: straight arms open to the sides, palms turn forward, step back
    return _sled_pull('fly')
@ex
def sled_overhead_triceps_extension():
    # Sled_Overhead_Triceps_Extension: back to the sled, elbows beside the head, extend the forearms overhead, step forward
    return _sled_pull('tri')

@ex
def bear_crawl_sled_drags():
    # Bear_Crawl_Sled_Drags: strap on a belt, hands and feet on the floor, back flat, knees bent and off the floor, opposite hand and foot step together
    OPT.setdefault('hinge',1); OPT.setdefault('pronfix',1); activate(CARDP,CARDS+('clavicular part of&deltoid','triceps brachii')); G=(0.05,0.32,0.62,0.120,0.9,-24,48); SP=G[1]/G[2]; scr=_track(SP,gap=0.46,w=0.95,y0=-1.25,y1=2.50); sl=_sled(); hk=_hitch(sl,belt=True); st=_tube('sdr',0.009,STRP); put=_belt(); HF=-0.66; sw=1-G[2]; yT=HF+G[1]
    YK=[(i*G[2]/6,HF+G[1]*i/6) for i in range(7)]+[(G[2]+sw*0.30,yT-0.36*G[1]),(G[2]+sw*0.60,yT-0.84*G[1]),(G[2]+sw*0.85,yT-1.03*G[1])]; ZK=[(0.0,0.0),(G[2]*0.3,0.0),(G[2]*0.65,0.0),(G[2],0.0),(G[2]+sw*0.28,0.055),(G[2]+sw*0.60,0.065),(G[2]+sw*0.88,0.018)]
    def pose(p):
        t=p%1.0; _drive(t,0.515,0.02,97,46,0.005,turn=3,G=G); g={}
        for sgn,s,ph in ((1,'L',0.5),(-1,'R',0.0)):
            u=(t+ph)%1.0; z=max(0.0,_per(ZK,u)); g[s]=arm(s,sgn,(sgn*0.19,Y0+_per(YK,u)+0.05,TZ+0.039+z),(sgn*0.8,0.8,0.1),(0,1,0),curl=FLAT,grab=False); _orient(s,Vector((-sgn*0.05,-1,-0.05-3.5*z)),Vector((0,0,-1)))
        if OPT.get('gdbg'): print('BC %.3f'%t,[(s,round((PB['foot'+s].head-PB['thigh'+s].head).length,3),'arm',round((PB['fore3'+s].tail-PB['upper'+s].head).length,3),'kn',round(PB['shin'+s].head.z,3)) for s in 'LR'],'sh',round(_shmid().z,3))
        return dict(t=t)
    def update(st_,p): scr(st_['t']); a=put(); sl.location=(0,Y0+1.90,TZ); _set_tube(st,[a,hk(0,[a],Y0+1.90,-1)])
    return dict(F=0.0,pose=pose,update=update,cam=tuple(OPT.get('bc_cam',((3.45,Y0-1.05,1.45),(0.0,Y0+0.45,0.50),33))))
