# batch 71: self-massage on a foam roller — quadriceps, adductors, hamstrings, calves, iliotibial tract, peroneals, latissimus, lower back, rhomboids, piriformis.  Cyclic: the roller rolls half of the way the body moves
import json as _js, os as _os
FOAM=mat('foam',(0.05,0.17,0.23),0.85); FOAMR=mat('foamr',(0.08,0.26,0.34),0.8); RLR=0.075
def _foam_roller(L=0.46):
    e=group('foam'); attach(cyl('fmc',(-L/2,0,0),(L/2,0,0),RLR-0.006,FOAM),e); attach(cyl('fmh',(-L/2-0.001,0,0),(L/2+0.001,0,0),RLR-0.030,GRAPH),e)
    for i in range(10):
        a=2*math.pi*i/10; n=5 if i%2 else 3
        for j in range(n): w=L/n; attach(box('fmr',(-L/2+w*(j+0.5),(RLR-0.007)*math.cos(a),(RLR-0.007)*math.sin(a)),(w-0.012,0.028,0.013),FOAMR,rot_=(a-math.pi/2,0,0),bev=0.004),e)
    return e
def _smr(key,body,roll,free,A,n=5,ax='x',half=0.10,soft=0.009,pid=None,lo=None):
    """body(D,h) poses everything that rests on the roller; h is solved so that the skin just presses into the foam by 'soft'; roll = (across, along) place of the roller at D = 0; free(D) poses the limbs that stand on the floor.
    The heights are kept in smr_cal.json, so every render process uses the same numbers"""
    f=MODEL_DIR+'/smr_cal.json'; C=_js.load(open(f)) if _os.path.exists(f) else {}; Ds=[-A+2*A*i/(n-1) for i in range(n)]
    def solve(D,h):
        import numpy as _np
        for _ in range(9):
            body(D,h); upd(); V=_skin_co(); c=roll[1]+D/2; u,v=(V[:,1],V[:,0]) if ax=='x' else (V[:,0],V[:,1]); m=(_np.abs(u-c)<RLR*0.96)&(_np.abs(v-roll[0])<half)&(V[:,2]>0.02)
            if lo is not None: m&=lo(V)
            d=u[m]-c; g=float((RLR+_np.sqrt(RLR**2-d*d)-V[m][:,2]).max())-soft if m.any() else -0.05; h+=(1.0 if _==0 else 0.62)*g
            if OPT.get('gdbg'): print('SMR %s D %.3f h %.4f gap %.4f'%(key,D,h,g))
            if abs(g)<0.0012: break
        return h
    H=[]
    def hh(D):
        if not H:
            if key in C and not OPT.get('recal'): H.extend(C[key])
            else:
                h=OPT.get('smr_h0',0.25)
                for d in Ds: h=solve(d,h); H.append(h)
                C.update(_js.load(open(f)) if _os.path.exists(f) else {}); C[key]=[round(x,4) for x in H]; _js.dump(C,open(f,'w'))
        u=(D+A)/(2*A)*(n-1); i=max(0,min(n-2,int(u))); w=u-i; g=lambda j:H[max(0,min(n-1,j))]; m1=(g(i+1)-g(i-1))/2; m2=(g(i+2)-g(i))/2
        return (2*w**3-3*w*w+1)*g(i)+(w**3-2*w*w+w)*m1+(-2*w**3+3*w*w)*g(i+1)+(w**3-w*w)*m2
    rl=_foam_roller(OPT.get('smr_len',0.46))
    def pose(p): D=-A*math.cos(2*math.pi*p); body(D,hh(D)); upd(); free(D); upd(); return dict(D=D)
    def update(st_,p):
        c=roll[1]+st_['D']/2; a=st_['D']/2/RLR
        if ax=='x': rl.location=(roll[0],c,RLR+0.012*0); rl.rotation_euler=(-a,0,0)
        else: rl.location=(c,roll[0],RLR); rl.rotation_euler=(a,0,math.pi/2) if False else Matrix.Rotation(a,3,'Y').to_4x4().to_3x3().to_euler() if False else (Matrix.Rotation(a,3,'Y')@Matrix.Rotation(math.pi/2,3,'Z')).to_euler()
    return pose,update
def _elbow_prop(s,sgn,E,fw):
    """forearm lying on the floor: elbow at E, hand along fw"""
    f=Vector(fw).normalized(); lf=(PB['fore3'+s].bone.tail_local-PB['fore1'+s].bone.head_local).length; sh=PB['upper'+s].head.copy(); W=Vector(E)+f*lf; W.z=0.060; arm(s,sgn,W,tuple(Vector(E)-(sh+W)/2),(0,0,-1),curl=FLAT,grab=False); flat_hand(s,tuple(f+Vector((0,0,-0.05))))
def _hands_back(y,x=0.20,w=0.80):
    """both palms on the floor behind the hips, fingers outwards and back"""
    for sgn,s in ((1,'L'),(-1,'R')): _palm_back(s,sgn,sgn*x,y,w)
def _palm_back(s,sgn,x,y,w=0.8): _flat_palm(s,sgn,Vector((x,y,0.06)),Vector((sgn*w,0.6,0)).normalized(),Vector((0,0,-1)),lambda q:q.z-0.012-0.022,(sgn*0.5,1.0,0.1),(0,1,-1),bar=(1,0,0))
def _crossed_arms():
    """each hand on the opposite shoulder, the forearms crossed on the chest"""
    Tc=tf('chest'); T3=Tc.to_3x3()
    for sgn,s in ((1,'L'),(-1,'R')): arm(s,sgn,Tc@Vector((-sgn*0.13,-0.27,1.205+(0.035 if s=='L' else 0.0))),T3@Vector((sgn*0.5,-1.0,-0.9)),T3@Vector((0,1,0)),curl=FLAT,grab=False)
def _prone_prop(D,h,C_,dx=0.0,lo=66,hi=100):
    """forearm plank whose elbows stay on the floor while the body shifts by D (along y) and dx (sideways); h = height of the pelvis"""
    lu=PB['upperL'].bone.length
    def at(a): reset(); rot('pelvis',R(a),'X'); move('pelvis',(dx,Y0+D,h)); upd(); return _shmid()
    if 'E' not in C_: C_['E']=at(80).y+0.01
    f=lambda a:(lambda m:m.z-0.062-math.sqrt(max(0.01,lu*lu-(m.y-C_['E'])**2-dx*dx)))(at(a)); _bis(f,lo,hi,0.0,n=14); rot('neck',R(-14),'X'); rot('head',R(-8),'X'); upd()
def _prone_arms(C_):
    for sgn,s in ((1,'L'),(-1,'R')): sh=_shmid(); _elbow_prop(s,sgn,(sgn*0.175,C_['E'],0.062),(-sgn*0.10,-1,0))
def _toe_leg(s,sgn,x,y,pole,z=0.176): leg(s,sgn,(x,y,z),pole,(0,-0.32,-0.95)); aim('toe'+s,(0,-1,0.05))

@ex
def smr_quadriceps():
    # Quadriceps-SMR: face down on the forearms, the roller under one thigh, that foot off the floor; the other leg pushes, roll from above the knee to below the hip
    OPT.setdefault('pronfix',1); floor_mat(Y0+0.02,2.1,0.80); OPT.setdefault('smr_len',0.36); C_={}; activate(('rectus femoris left','vastus&left','rectus femoris&left'),())
    def body(D,h): _prone_prop(D,h,C_); aim('thighL',(0.05,1,-0.03)); aim('shinL',(0.03,1,0.10)); aim('footL',(0,0.95,-0.10)); aim('toeL',(0,1,0))
    def free(D): _prone_arms(C_); _toe_leg('R',-1,-0.34,Y0+0.50,(-1,0.1,0.0))
    pose,update=_smr('quadriceps',body,(0.155,Y0+0.25),free,0.13,half=0.11); return dict(F=0.0,pose=pose,update=update,cam=tuple(OPT.get('sm_cam',((2.55,Y0-1.45,1.10),(0.05,Y0+0.08,0.20),38))))

@ex
def smr_adductors():
    # Adductor: face down on the forearms, one thigh out to the side with the knee bent, the inner thigh on the roller (which lies along the body); shift sideways, roll between the hip and the knee
    OPT.setdefault('pronfix',1); box('mat',(0.05,Y0+0.02,0.006),(1.25,2.1,0.012),MATM,None,0.003); OPT.setdefault('smr_len',0.36); C_={}; activate(('adductor magnus left','adductor longus left','adductor brevis left','gracilis left','adductor minimus left'),())
    def body(D,h): _prone_prop(0.0,h,C_,dx=D); aim('thighL',(1,0.05,-0.05)); hp=PB['thighL'].head.copy(); k=PB['thighL'].tail.copy(); leg('L',1,k+Vector((0.06,0.355,-0.03)),(1,-0.55,0.0),(0.45,0.88,-0.12)); aim('toeL',(0.45,0.88,-0.1))
    def free(D): _prone_arms(C_); _toe_leg('R',-1,-0.13,Y0+0.66,(-0.6,0,-0.5))
    pose,update=_smr('adductors',body,(Y0+0.03,0.30),free,0.09,ax='y',half=0.13); return dict(F=0.0,pose=pose,update=update,cam=tuple(OPT.get('sm_cam',((1.15,Y0+2.55,0.85),(0.10,Y0+0.06,0.22),36))))

def _sit_prop(D,h,C_,arms='LR',roll=0.0,reach=0.500,y1=0.40,lo=18,hi=78):
    """hips off the floor, leaning back on straight arms; the palms stay in place while the body shifts by D"""
    s0=arms[0]; sx=1 if s0=='L' else -1
    def at(a): reset(); rot('pelvis',R(-a),'X'); rot('pelvis',R(roll),'Y'); move('pelvis',(0,Y0+D,h)); upd(); return PB['upper'+s0].head.copy()
    W=Vector((sx*0.24,Y0+y1,0.060)); _bis(lambda a:(at(a)-W).length,lo,hi,reach,n=14); rot('chest',R(-4),'X'); rot('neck',R(14),'X'); rot('head',R(6),'X'); upd()
def _heel_up(s,sgn,d,up=(0,-0.35,0.94)): aim('foot'+s,up); aim('toe'+s,(0,-0.25,0.97))
SITC=((2.45,Y0-1.50,1.15),(0.0,Y0-0.12,0.28),38)
@ex
def smr_hamstrings():
    # Hamstring-SMR: seated with straight arms behind, the roller under one thigh, the other foot on the floor; lift the hips and roll from below the hip to above the knee
    OPT.setdefault('pronfix',1); floor_mat(Y0-0.10,2.1,0.80); OPT.setdefault('smr_len',0.36); C_={}; activate(('long head of biceps femoris left','short head of biceps femoris left','semitendinosus left','semimembranosus left'),())
    def body(D,h): _sit_prop(D,h,C_); aim('thighL',(0.05,-1,-0.03)); aim('shinL',(0.03,-1,-0.05)); _heel_up('L',1,None)
    def free(D): _hands_back(Y0+0.40,0.24); leg('R',-1,(-0.25,Y0-0.44,0.080),(-0.25,-0.3,1),(-0.10,-0.93,-0.36))
    pose,update=_smr('hamstrings',body,(0.145,Y0-0.22),free,0.12,half=0.10); return dict(F=0.0,pose=pose,update=update,cam=tuple(OPT.get('sm_cam',SITC)))
@ex
def smr_calves():
    # Calves-SMR: seated with straight arms behind, the roller under the calf, the other leg crossed on top; hips off the floor, roll from below the knee to above the ankle
    OPT.setdefault('pronfix',1); floor_mat(Y0-0.10,2.1,0.80); OPT.setdefault('smr_len',0.40); C_={}; activate(('gastrocnemius&left','medial head of gastrocnemius left','lateral head of gastrocnemius left','soleus left'),())
    def body(D,h): _sit_prop(D,h,C_); aim('thighL',(-0.05,-1,-0.045)); aim('shinL',(-0.05,-1,-0.075)); _heel_up('L',1,None)
    def free(D): a=PB['shinL'].head.lerp(PB['shinL'].tail,0.80); leg('R',-1,a+Vector((0.045,0.0,0.090)),(-0.25,-0.1,1),(0.10,-0.40,0.91)); aim('toeR',(0.1,-0.25,0.97)); _hands_back(Y0+0.40,0.24)
    pose,update=_smr('calves',body,(0.06,Y0-0.60),free,0.12,half=0.10); return dict(F=0.0,pose=pose,update=update,cam=tuple(OPT.get('sm_cam',SITC)))
@ex
def smr_piriformis():
    # Piriformis-SMR: sitting on the roller, one ankle over the other knee, weight on the buttock of the crossed leg, one hand behind on the floor, the other one draws the knee closer; small rolls
    OPT.setdefault('pronfix',1); floor_mat(Y0-0.05,2.0,0.80); C_={}; activate(('piriformis left','gluteus maximus left','gluteus medius left'),())
    def body(D,h): _sit_prop(D,h,C_,arms='R',roll=7,y1=0.36,hi=66)
    def free(D):
        leg('R',-1,(-0.13,Y0-0.47,0.080),(-0.12,-0.2,1),(-0.06,-0.93,-0.36)); k=PB['shinR'].head.copy(); t=(PB['thighR'].head-k).normalized(); leg('L',1,k+t*0.055+Vector((0.02,0.015,0.098)),(1,0.05,0.35),(-0.85,-0.15,0.45)); aim('toeL',(-0.85,-0.15,0.45)); _palm_back('R',-1,-0.24,Y0+0.36)
        kn=PB['shinL'].head.copy(); arm('L',1,kn+Vector((0.03,0.045,0.112)),(0.8,0.5,-0.5),(-0.2,-0.5,-0.8),curl=FLAT,grab=False); _orient('L',(-0.25,-0.93,-0.05),(0,-0.1,-1))
    pose,update=_smr('piriformis',body,(0.02,Y0+0.045),free,0.08,half=0.20); return dict(F=0.0,pose=pose,update=update,cam=tuple(OPT.get('sm_cam',((2.30,Y0-1.75,1.20),(0.0,Y0-0.06,0.36),39))))

def _side_prop(D,h,C_):
    """on the right side (head toward +Y, chest facing -X), the right elbow stays on the floor while the body shifts by D"""
    lu=PB['upperR'].bone.length
    def at(a): _on_side(Y0+D,h); rot('pelvis',R(a),'X'); upd(); return PB['upperR'].head.copy()
    if 'E' not in C_: q=at(8); C_['E']=Vector((q.x-0.01,q.y+0.02,0.060))
    _bis(lambda a:(at(a)-C_['E']).length-lu if at(a).z>C_['E'].z else -1.0,-8,40,0.0,n=14); rot('neck',R(8),'X'); upd()
def _side_arms(C_):
    _elbow_prop('R',-1,C_['E'],(-1,0.12,0)); hp=PB['thighL'].head.copy(); u=(PB['chest'].head-PB['pelvis'].head).normalized(); arm('L',1,hp+u*0.085+Vector((-0.02,0,0.105)),(-0.25,0.35,1),(0,0,-1),curl=FLAT,grab=False); _orient('L',tuple(-u+Vector((-0.12,0,-0.12))),(0,0,-1))
SIDC=((-2.35,Y0-1.30,1.15),(0.0,Y0-0.02,0.28),38)
@ex
def smr_iliotibial_tract():
    # Iliotibial_Tract-SMR: on the side, the roller under the outer thigh, the upper leg crossed in front with the foot on the floor; roll from the hip to the knee
    OPT.setdefault('pronfix',1); box('mat',(-0.12,Y0-0.05,0.006),(0.90,2.1,0.012),MATM,None,0.003); OPT.setdefault('smr_len',0.40); C_={}; activate(('tensor fasciae latae right','iliotibial tract right','gluteus medius right','vastus lateralis right'),())
    def body(D,h): _side_prop(D,h,C_); aim('thighR',(-0.02,-1,-0.03)); aim('shinR',(0.02,-1,-0.02)); aim('footR',(-0.80,-0.60,0.0)); aim('toeR',(-0.9,-0.4,0))
    def free(D): _side_arms(C_); leg('L',1,(-0.36,Y0-0.30,0.080),(-0.8,-0.5,0.9),(-0.62,-0.70,-0.36))
    pose,update=_smr('iliotibial',body,(0.02,Y0-0.21),free,0.14,half=0.12); return dict(F=0.0,pose=pose,update=update,cam=tuple(OPT.get('sm_cam',((-1.35,Y0-2.35,1.10),(0.0,Y0-0.02,0.28),38))))
@ex
def smr_peroneals():
    # Peroneals-SMR: on the side on the forearm, the roller under the outer side of the lower leg, the other leg on top, hips off the floor; roll from below the knee to above the ankle
    OPT.setdefault('pronfix',1); box('mat',(-0.12,Y0-0.05,0.006),(0.90,2.1,0.012),MATM,None,0.003); OPT.setdefault('smr_len',0.40); C_={}; activate(('fibularis longus right','fibularis brevis right','fibularis tertius right'),())
    def body(D,h): _side_prop(D,h,C_); aim('thighR',(-0.02,-1,-0.05)); aim('shinR',(0.02,-1,-0.06)); aim('footR',(-0.80,-0.60,0.0)); aim('toeR',(-0.9,-0.4,0))
    def free(D): _side_arms(C_); a=PB['shinR'].tail.copy(); leg('L',1,a+Vector((-0.015,0.02,0.105)),(-1,0,0.1),(-0.80,-0.60,0.0)); aim('toeL',(-0.9,-0.4,0))
    pose,update=_smr('peroneals',body,(0.0,Y0-0.60),free,0.12,half=0.12); return dict(F=0.0,pose=pose,update=update,cam=tuple(OPT.get('sm_cam',((-2.45,Y0-1.55,0.50),(0.0,Y0-0.08,0.28),38))))
@ex
def smr_latissimus():
    # Latissimus_Dorsi-SMR: on the side with the hips on the floor, the roller just below the armpit, the lower arm stretched out past the head; small slow rolls along the lat
    OPT.setdefault('pronfix',1); box('mat',(-0.12,Y0+0.05,0.006),(0.90,2.2,0.012),MATM,None,0.003); C_={}; activate(('latissimus dorsi right','teres major right'),())
    def body(D,h): _on_side(Y0+D,0.180); rot('pelvis',R(OPT.get('lt_r',14)),'Y'); rot('pelvis',math.asin(max(-0.2,min(0.75,(h-0.18)/0.36))),'X'); rot('neck',R(OPT.get('lt_n',-6)),'X'); upd(); sh=PB['upperR'].head.copy(); u=(PB['chest'].head-PB['pelvis'].head).normalized(); arm('R',-1,sh+Vector((-0.10,0.44,0.02)),(0.3,0.1,-1),(-0.4,0,1),curl=FLAT,grab=False); _orient('R',(-0.15,0.98,-0.05),(-0.5,0,0.86))
    def free(D):
        leg('R',-1,(0.03,Y0-0.735,0.066),(-1,0,0.0),(-0.80,-0.60,-0.04)); aim('toeR',(-0.9,-0.4,0)); leg('L',1,(-0.36,Y0-0.34,0.080),(-0.8,-0.3,0.9),(-0.62,-0.70,-0.36)); hp=PB['thighL'].head.copy(); u=(PB['chest'].head-PB['pelvis'].head).normalized(); arm('L',1,hp+u*0.165+Vector((-0.01,0,0.125)),(-0.25,0.35,1),(0,0,-1),curl=FLAT,grab=False); _orient('L',tuple(-u+Vector((-0.12,0,-0.12))),(0,0,-1))
    pose,update=_smr('latissimus',body,(0.02,Y0+0.36),free,0.07,half=0.14); return dict(F=0.0,pose=pose,update=update,cam=tuple(OPT.get('sm_cam',((-2.35,Y0-0.95,1.20),(0.0,Y0+0.12,0.28),37))))

def _back_roll(key,tilt,y,A,mus,sec,side=0.0,neck=15,fy=0.46,hug=True,soft=0.009):
    OPT.setdefault('pronfix',1); floor_mat(Y0+0.05,2.1,0.80); activate(mus,sec,through=mus)
    def body(D,h): supine(h,Y0+D,tilt); rot('pelvis',R(side),'Y'); rot('neck',R(neck),'X'); rot('head',R(6),'X'); upd(); _crossed_arms()
    def free(D):
        for sgn,s in ((1,'L'),(-1,'R')): leg(s,sgn,(sgn*0.15,Y0-fy,0.080),(sgn*0.12,-0.3,1.0),(sgn*0.10,-0.93,-0.36))
    pose,update=_smr(key,body,(0.0,Y0+y),free,A,half=0.19 if soft>0.005 else 0.24,soft=soft); return dict(F=0.0,pose=pose,update=update,cam=tuple(OPT.get('sm_cam',((1.85,Y0+2.25,0.42),(0.0,Y0+0.06,0.32),38))))
@ex
def smr_lower_back():
    # Lower_Back-SMR: the roller under the lower back, arms crossed, hips raised, the weight a little to one side of the spine; short rolls
    return _back_roll('lower_back',OPT.get('lb_t',14),OPT.get('lb_y',0.255),0.055,('longissimus thoracis','iliocostalis lumborum','multifidus lumborum','quadratus lumborum'),(),side=5,fy=0.50,soft=OPT.get('lb_s',0.0))
@ex
def smr_rhomboids():
    # Rhomboids-SMR: the roller under the upper back, arms crossed so the shoulder blades move apart, hips off the floor; roll the middle and upper back
    return _back_roll('rhomboids',2,0.37,0.12,('rhomboid',),('transverse part of&trapezius','ascending part of&trapezius'),neck=16)
