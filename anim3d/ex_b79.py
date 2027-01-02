# arm track: the whole movement is posed once without rendering, then the roll of the upper arm and the twist of the forearm are solved over time.
# One pose alone cannot tell the roll of a nearly straight arm, and the twist angle jumps by 360 deg / 3 between two frames; both read as "the arm spins, muscles vanish".
ARMTRACK=('bear_plank_shoulder_taps','plank_ball_roll','all_fours_quad_stretch','worlds_greatest_stretch','lunge_pass_through','kettlebell_figure_8','kettlebell_pass_between_legs','keg_load','sandbag_load','atlas_stones','atlas_stone_trainer','log_lift','circus_bell','cable_judo_flip','muscle_up','kipping_muscle_up','heavy_bag_thrust','turkish_get_up_lunge','turkish_get_up_squat','tire_flip','linear_3_part_start','open_palm_kettlebell_clean','one_arm_open_palm_kettlebell_clean','drop_push','incline_push_up_depth_jump','one_arm_ball_slam','supine_one_arm_throw','scoop_throw','backward_ball_throw','chest_push_3_point','chest_push_run_release','london_bridges','triceps_stretch','isometric_neck_sides','sledgehammer_swings','dumbbell_clean','medicine_ball_chest_pass','kneeling_chest_push','split_snatch','snatch_from_blocks','snatch','power_snatch_from_blocks','power_snatch','hang_snatch_below_knees','hang_snatch','power_stairs','clean_and_press','clean_and_jerk','one_arm_kettlebell_jerk','plyo_kettlebell_pushups','on_your_back_quad_stretch','push_up_to_side_plank','smith_hang_power_clean')
_AT={}; _LT={}
def _caps():
    """the body as capsules (a, b, radius at a, radius at b): trunk, head, legs"""
    upd(); C=[]; P={}
    for b,z in (('pelvis',0.90),('spine1',1.05),('spine3',1.20),('chest',1.33)):
        T=tf(b)
        for sx in (1,-1): P[b,sx]=_v(T@Vector((sx*0.075,-0.075,z)))
        C.append((P[b,1],P[b,-1],0.085,0.085))
    for sx in (1,-1): C+=[(P[a,sx],P[b,sx],0.085,0.085) for a,b in (('pelvis','spine1'),('spine1','spine3'),('spine3','chest'))]
    h=_v(tf('head')@Vector((0,-0.085,1.62))); C.append((h,h+1e-4,0.085,0.085)); nt=len(C)
    for s in 'LR': C+=[(_v(PB['thigh'+s].head),_v(PB['shin'+s].head),0.082,0.055),(_v(PB['shin'+s].head),_v(PB['foot'+s].head),0.055,0.034)]
    return C,nt
def _pen(A,B,C,r,lo=0.0,n=7):
    """how deep the segments A-B (arrays of points) go into the capsules C"""
    u=np.linspace(lo,1,n)[None,:,None]; X=A[:,None]*(1-u)+B[:,None]*u; D=np.zeros(len(B))
    for a,b,r0,r1 in C: ab=b-a; t=np.clip(((X-a)@ab)/(ab@ab),0,1); d=np.linalg.norm(X-(a+t[...,None]*ab),axis=2); D=np.maximum(D,((r0+(r1-r0)*t)+r-d).max(1))
    return D
def _swivel(R_,s,cyc):
    """the elbow may turn about the line shoulder-wrist: choose the turn over the whole movement that keeps the arm out of the legs, the trunk and the head, close to the designed one, without sudden changes"""
    n=len(R_); K=72; an=np.radians(np.arange(K)*5.0); COST=np.zeros((n,K)); EL=np.zeros((n,K,3)); P0=[]; bad=0; ref=None
    for i,q in enumerate(R_):
        S,E0,W,H=q[s][:4]; ax=_nz(W-S); m=E0-S; c=S+ax*(m@ax); v=E0-c; r=np.linalg.norm(v); hd=_nz(H@_nz(_v(rig.data.bones['hand'+s].tail_local-rig.data.bones['hand'+s].head_local)))
        x=_nz(np.cross(ax,[0.0,0.0,1.0]) if ref is None else ref-ax*(ref@ax)); ref=x; y=np.cross(ax,x); E=c+r*(np.cos(an)[:,None]*x+np.sin(an)[:,None]*y); EL[i]=E; p0=math.atan2(v@y,v@x) if r>0.01 else (P0[-1] if P0 else 0.0); P0.append(p0)
        C,nt=q['caps']; D=np.maximum(_pen(E,np.repeat(W[None],K,0),C,0.040),_pen(np.repeat(S[None],K,0),E,C[nt-1:],0.050,0.45)); D=np.maximum(D,_pen(np.repeat(S[None],K,0),E,C[:nt-1],0.030,0.6)); dv=np.abs((an-p0+math.pi)%(2*math.pi)-math.pi)*min(1.0,r/0.08)
        wa=np.degrees(np.arccos(np.clip(((W-E)/np.linalg.norm(W-E,axis=1)[:,None])@hd,-1,1))); wa0=math.degrees(math.acos(max(-1,min(1,_nz(W-E0)@hd)))); COST[i]=(np.maximum(0,D)*100)**2*3+dv**2*OPT.get('sw_dev',1.0)+(np.maximum(0,wa-max(50,wa0))/10)**2; k0=int(round(p0/math.radians(5)))%K; bad=max(bad,D[k0])
    if OPT.get('capdbg'): print('TRACK %s designed arm inside the body: %.0f mm'%(s,bad*1000))
    rw=OPT.get('sw_roll',0.0)
    if bad<0.004 and not rw: return
    st=np.abs((np.arange(K)[:,None]-np.arange(K)[None]+K//2)%K-K//2)*5.0; TR=np.where(st>25,1e6,(st/5.0)**2*OPT.get('sw_sm',0.6)); rep=3 if cyc else 1; CC=np.concatenate([COST]*rep); N=len(CC); V=CC[0].copy(); BK=[]
    if rw:      # sw_roll: the turn of the upper arm about its own axis costs too, so the muscles of the shoulder do not spin
        UU=np.stack([EL[i]-R_[i][s][0] for i in range(n)]); UU/=np.linalg.norm(UU,axis=2)[...,None]; FF=np.stack([R_[i][s][2]-EL[i] for i in range(n)]); HH=np.cross(UU,FF); sb_=np.linalg.norm(HH,axis=2); HH/=np.maximum(1e-9,sb_)[...,None]; WR=np.clip(sb_/0.234/0.35,0.05,1)
        def RC(i0,i):
            a=UU[i0][None]; b=UU[i][:,None]; ax=np.cross(a,b); c=(a*b).sum(2); x=np.broadcast_to(HH[i0][None],ax.shape); u=np.cross(ax,x); v=x+u+np.cross(ax,u)/np.maximum(0.05,1+c)[...,None]; h=np.broadcast_to(HH[i][:,None],v.shape); d=np.degrees(np.arctan2((np.broadcast_to(b,v.shape)*np.cross(v,h)).sum(2),(v*h).sum(2))); return rw*(d/5.0)**2*np.minimum(WR[i0][None],WR[i][:,None])
        RO=[RC((i-1)%n,i%n) for i in range(n)]
    for i in range(1,N):
        M=V[None]+TR+(RO[i%n] if rw else 0.0); j=M.argmin(1); BK.append(j); V=M[np.arange(K),j]+CC[i]
    k=int(V.argmin()); path=[k]
    for j in reversed(BK): k=int(j[k]); path.append(k)
    path=path[::-1]; lo=n if rep==3 else 0; w=np.unwrap(np.radians(np.array(path)*5.0)); ker=np.array([1,3,5,6,5,3,1.0]); ker/=ker.sum(); w=np.convolve(np.pad(w,3,mode='edge'),ker,'valid')[lo:lo+n]; lft=0
    ref=None
    for i,q in enumerate(R_):
        S,E0,W=q[s][:3]; ax=_nz(W-S); m=E0-S; c=S+ax*(m@ax); r=np.linalg.norm(E0-c); x=_nz(np.cross(ax,[0.0,0.0,1.0]) if ref is None else ref-ax*(ref@ax)); ref=x; y=np.cross(ax,x); E=c+r*(math.cos(w[i])*x+math.sin(w[i])*y); q[s]=(S,E,W)+q[s][3:]; lft=max(lft,_pen(E[None],W[None],q['caps'][0],0.040)[0])
    if OPT.get('capdbg'): print('TRACK %s elbow path changed, left inside: %.0f mm'%(s,lft*1000))
def _rows(ex):
    import glob
    for f in glob.glob(MODEL_DIR+'/b[0-9]*.txt'):
        for l in open(f):
            q=l.strip().split('|')
            if q[0]==ex: return [float(x) for x in open(MODEL_DIR+'/'+q[2]).read().strip().split(',')],q[3]
    return None,None
def _v(x): return np.array([x[0],x[1],x[2]],float)
def _nz(x): return x/max(1e-12,np.linalg.norm(x))
def _axrot(u,a):
    K=np.array([[0,-u[2],u[1]],[u[2],0,-u[0]],[-u[1],u[0],0]]); return np.eye(3)+math.sin(a)*K+(1-math.cos(a))*(K@K)
def _atrack(T,w,l1,l2,cyc):
    """angles T with weights w -> unwrapped, smooth angles; gaps (w=0) are filled in; cyc: the sequence repeats after len(T) frames"""
    n=len(T); i0=int(np.argmax(w)); X=np.array(T,float)
    for d in (1,-1):
        i=i0; ref=X[i0]
        while 0<=i+d<n:
            i+=d; X[i]=ref+(X[i]-ref+math.pi)%(2*math.pi)-math.pi
            if w[i]>0.15: ref=X[i]
            else: ref=ref+w[i]*(X[i]-ref)
    A=np.diag(np.array(w,float)+1e-6); D1=np.diff(np.eye(n),axis=0); D2=np.diff(np.eye(n),2,axis=0); A=A+l1*D1.T@D1+l2*D2.T@D2; return np.linalg.solve(A,np.array(w)*X+1e-6*X[i0])
def _arm_track(E):
    PSA,mode=_rows(EX); cyc=bool(mode and mode.startswith('cycle'))
    if PSA is None: return
    REC=[]
    for p in PSA:
        E['pose'](p); upd(); q={}
        for s in 'LR':
            q[s]=(_v(PB['upper'+s].head),_v(PB['fore1'+s].head),_v(PB['hand'+s].head),np.array(PB['hand'+s].matrix.to_3x3()@PB['hand'+s].bone.matrix_local.to_3x3().inverted()),np.array(PB['upper'+s].matrix.to_3x3()@PB['upper'+s].bone.matrix_local.to_3x3().inverted()))
        q['caps']=_caps(); REC.append(q)
    for s in 'LR': _swivel(REC,s,cyc)
    n=len(PSA); rep=3 if cyc else 1
    for sgn,s in ((1,'L'),(-1,'R')):
        B=rig.data.bones; ud0=_nz(_v(B['upper'+s].tail_local-B['upper'+s].head_local)); fd0=_nz(_v(B['fore3'+s].tail_local-B['fore1'+s].head_local)); e0=_nz(np.cross(ud0,np.array([0,-1.0,0]))); ef=_nz(e0-fd0*(e0@fd0)); ka0=_nz(_v(B['index0'+s].head_local-B['little0'+s].head_local)); M0=np.stack([ud0,e0,np.cross(ud0,e0)],1); F0=np.stack([fd0,ef,np.cross(fd0,ef)],1)
        U=[];Fd=[];Q=[];Qu=[]
        for q in REC*rep: a,b,c,H,Uo=q[s][:5]; U.append(_nz(b-a)); Fd.append(_nz(c-b)); Q.append(H); Qu.append(Uo)
        N=len(U); a=_nz(np.cross(U[0],[0.3,0.2,0.9])); T=[];W=[];FR=[]
        for i in range(N):      # frame (a, b) carried along the direction of the upper arm without turning about it
            if i:
                v=np.cross(U[i-1],U[i]); L=np.linalg.norm(v)
                if L>1e-9: a=_axrot(v/L,math.atan2(L,U[i-1]@U[i]))@a
                a=_nz(a-U[i]*(a@U[i]))
            b=np.cross(U[i],a); FR.append((a.copy(),b)); h=np.cross(U[i],Fd[i]); sb=np.linalg.norm(h); k=max(0.0,min(1.0,(sb-0.10)/0.35)); wb=k*k*(3-2*k)
            eo=Qu[i]@e0; eo=eo-U[i]*(eo@U[i]); m=(h/sb if sb>1e-6 else eo) if wb>0.02 else eo; T.append(math.atan2(m@b,m@a)); W.append(max(wb,OPT.get('at_w0',1e-5)))
        th=_atrack(T,W,OPT.get('at_l1',0.01),OPT.get('at_l2',2.0),cyc); T2=[];W2=[];R0=[]
        for i in range(N):
            a,b=FR[i]; e=a*math.cos(th[i])+b*math.sin(th[i]); Mu=np.stack([U[i],e,np.cross(U[i],e)],1)@M0.T; e2=e-Fd[i]*(e@Fd[i]); e2=_nz(e2); Mf=np.stack([Fd[i],e2,np.cross(Fd[i],e2)],1)@F0.T; k0=Mf@ka0; k0=k0-Fd[i]*(k0@Fd[i]); k1=Q[i]@ka0; k1=k1-Fd[i]*(k1@Fd[i]); l_=np.linalg.norm(k1); T2.append(math.atan2(Fd[i]@np.cross(k0,k1),k0@k1)); W2.append(max(0.004,min(1.0,(l_/0.6)**3))); R0.append((Mu,Mf))
        tw=_atrack(T2,W2,0.0,OPT.get('at_l3',0.4),cyc); lo=N//3 if rep==3 else 0; m=np.mean([sgn*x for x in tw[lo:lo+n]]); sh=0.0
        while m+sh>1.5*math.pi: sh-=2*math.pi
        while m+sh<-0.5*math.pi: sh+=2*math.pi
        tw=tw+sgn*sh; dt=np.degrees(sgn*tw[lo:lo+n]); er=np.degrees([abs((T[i]-th[i]+math.pi)%(2*math.pi)-math.pi)*W[i] for i in range(lo,lo+n)])
        if OPT.get('capdbg'): print('TRACK %s forearm twist %.0f..%.0f deg (anatomical -20..180), hinge error up to %.0f deg at p %.3f'%(s,dt.min(),dt.max(),er.max(),PSA[int(er.argmax())]))
        for i in range(n):
            Mu,Mf=R0[lo+i]; f=Fd[lo+i]; _AT.setdefault('%.5f'%PSA[i],{})[s]=[Matrix(Mu.tolist())]+[Matrix((_axrot(f,tw[lo+i]*g)@Mf).tolist()) for g in (0.30,0.65,1.0)]
def _near(D,p):
    k=min(D,key=lambda k:abs(float(k)-p)) if D else None; return D[k] if k and abs(float(k)-p)<0.02 else None
def _arm_apply(p):
    q=_near(_AT,p)
    if not q: return
    for s in 'LR':
        upd(); H=PB['hand'+s].matrix.copy()
        for b,M in zip(('upper','fore1','fore2','fore3'),q[s]): pb=PB[b+s]; pb.matrix=Matrix.Translation(pb.head)@(M@pb.bone.matrix_local.to_3x3()).to_4x4(); upd()
        PB['hand'+s].matrix=H; upd()
def _pocket(s,sgn,ang,r,ax,down=(0,0,-1),ft=0.0095,palm=0.015,init=None):
    """fingers bent by ang (three joints); a rod of radius r along ax then settles by its weight in the pocket the fingers and the palm make: returns its centre. Nothing goes through the fingers"""
    for f in FING:
        for j in range(3): PB['%s%d%s'%(f,j,s)].matrix_basis=Matrix.Identity(4)
    upd(); ka=(PB['index0'+s].head-PB['little0'+s].head).normalized(); sg=1 if s=='L' else -1
    for f in FING:
        for j in range(3): rot('%s%d%s'%(f,j,s),-sg*ang[j],ka)
    upd(); ax=_nz(_v(ax)); g=_v(down); g=_nz(g-ax*(g@ax)); h=np.cross(ax,g); P=[];T=[]; hb=PB['hand'+s]; m=sum((PB[f+'0'+s].head for f in FING),Vector())/4; _,_,w=hand_frame(s)
    for f in FING:
        for j in range(3):
            b=PB['%s%d%s'%(f,j,s)]
            for t in (0.0,0.25,0.5,0.75,1.0): P.append(_v(b.head.lerp(b.tail,t))); T.append(ft)
    for t in np.linspace(0.15,1.0,10): P.append(_v(hb.head.lerp(m,t))); T.append(palm)
    P=np.array(P); T=np.array(T)+r; Q=np.stack([P@h,P@g],1); c=np.array([0.0,0.0]); q0=[PB['%s%d%s'%(f,j,s)].head for f in FING for j in (0,1,2)]+[PB['%s2%s'%(f,s)].tail for f in FING]; c0=_v(sum(q0,Vector())/len(q0))+_v(w)*0.004 if init is None else _v(init); c=np.array([c0@h,c0@g])
    def gap(c): return (np.linalg.norm(Q-c,axis=1)-T).min()
    for _ in range(300):      # out of the fingers first
        if gap(c)>=0: break
        i=(np.linalg.norm(Q-c,axis=1)-T).argmin(); c=c+(c-Q[i])/max(1e-9,np.linalg.norm(c-Q[i]))*0.0006
    st=0.0010
    for _ in range(400):
        best=None
        for a in np.radians(np.arange(-80,81,10)):
            n=c+st*np.array([math.sin(a),math.cos(a)])
            if gap(n)>=-0.0002 and (best is None or n[1]>best[1]+1e-9): best=n
        if best is None:
            st/=2
            if st<1e-4: break
        else: c=best
    a_=float(c0@ax); C=h*c[0]+g*c[1]+ax*a_
    if OPT.get('gdbg'): print('POCKET',s,[round(x,2) for x in ang],'gap %.4f'%gap(c),'from wrist',[round(float(x),3) for x in C-_v(hb.head)])
    return Vector(C.tolist()),ka
_PK={}
def _pocket_path(key,s,sgn,A0,A1,r,ax,k,n=25,**kw):
    """_pocket for the fingers between A0 (k=0, open) and A1 (k=1, closed), solved once on a grid of k and smoothed: the rod rolls evenly along the fingers instead of hopping from joint to joint. Returns its centre; leaves the fingers bent for k"""
    hb=PB['hand'+s]
    if (key,s) not in _PK:
        L=[]; c=None
        for i in range(n): c,_=_pocket(s,sgn,_lerp3(A0,A1,i/(n-1)),r,ax,init=c,**kw); L.append(_v(hb.matrix.inverted()@c))
        L=np.array(L); m=6; X=np.pad(L,((m,m),(0,0)),mode='reflect',reflect_type='odd'); g=np.exp(-0.5*(np.arange(-m,m+1)/2.6)**2); g/=g.sum(); _PK[key,s]=np.stack([np.convolve(X[:,j],g,'valid') for j in range(3)],1)
    P=_PK[key,s]; u=k*(n-1); i=min(n-2,int(u)); C=hb.matrix@Vector((P[i]*(1-(u-i))+P[i+1]*(u-i)).tolist()); _pocket(s,sgn,_lerp3(A0,A1,k),r,ax,init=C,**kw); return C
def _lerp3(a,b,k): return tuple(x+(y-x)*k for x,y in zip(a,b))
def _dish_plate(R_=0.17):
    """olympic plate with a deep lip: local X = its axis, +X = the open side where the fingertips go under the lip; the lip is a 24 mm round ring centred at x = 0"""
    e=group('dplate'); bpy.ops.mesh.primitive_torus_add(major_radius=R_-0.012,minor_radius=0.012,major_segments=72,minor_segments=18); o=bpy.context.object; o.name='dprim'; o.rotation_euler=(0,math.pi/2,0); o.data.materials.append(IRON); bpy.ops.object.shade_smooth(); attach(o,e)
    attach(cyl('dpd',(-0.046,0,0),(-0.032,0,0),R_-0.006,IRON),e); bpy.ops.mesh.primitive_cylinder_add(vertices=96,radius=R_-0.003,depth=0.040,end_fill_type='NOTHING'); w=bpy.context.object; w.name='dpw'; w.rotation_euler=(0,math.pi/2,0); w.location=(-0.022,0,0); w.data.materials.append(IRON); sd=w.modifiers.new('s','SOLIDIFY'); sd.thickness=0.012; sd.offset=-1; attach(w,e)
    attach(cyl('dph',(-0.048,0,0),(-0.006,0,0),0.042,IRON),e); attach(cyl('dpb',(-0.050,0,0),(-0.004,0,0),0.026,STEEL),e); return e

LEGTRACK=('worlds_greatest_stretch','turkish_get_up_lunge','turkish_get_up_squat','tire_flip','linear_3_part_start','keg_load','sandbag_load','atlas_stones','ankle_on_the_knee','spider_crawl')
def _leg_track(E):
    """roll of the thigh over the whole movement: the knee bends about its own hinge; with a straight knee the kneecap looks over the toes. Without it the thigh spins in one frame when the hip folds deeply"""
    PSA,mode=_rows(EX); cyc=bool(mode and mode.startswith('cycle'))
    if PSA is None: return
    REC=[]
    for p in PSA: E['pose'](p); upd(); REC.append({s:(_v(PB['thigh'+s].head),_v(PB['shin'+s].head),_v(PB['foot'+s].head),_v(PB['foot'+s].tail-PB['foot'+s].head)) for s in 'LR'})
    n=len(PSA); rep=3 if cyc else 1
    for s in 'LR':
        B=rig.data.bones; ud0=_nz(_v(B['thigh'+s].tail_local-B['thigh'+s].head_local)); fd0=_nz(_v(B['shin'+s].tail_local-B['shin'+s].head_local)); e0=_nz(np.cross(ud0,np.array([0,1.0,0]))); ef=_nz(e0-fd0*(e0@fd0)); M0=np.stack([ud0,e0,np.cross(ud0,e0)],1); F0=np.stack([fd0,ef,np.cross(fd0,ef)],1); U=[];Fd=[];FR=[];T=[];W=[]
        for q in REC*rep: a,b,c,f=q[s]; U.append(_nz(b-a)); Fd.append(_nz(c-b))
        a=_nz(np.cross(U[0],[0.3,0.2,0.9])); N=len(U)
        for i in range(N):
            if i:
                v=np.cross(U[i-1],U[i]); L=np.linalg.norm(v)
                if L>1e-9: a=_axrot(v/L,math.atan2(L,U[i-1]@U[i]))@a
                a=_nz(a-U[i]*(a@U[i]))
            b=np.cross(U[i],a); FR.append((a.copy(),b)); h=np.cross(U[i],Fd[i]); sb=np.linalg.norm(h); k=max(0.0,min(1.0,(sb-0.08)/0.35)); wb=k*k*(3-2*k); f=(REC*rep)[i][s][3]; t_=np.cross(_nz(f),U[i]); lt=np.linalg.norm(t_); m=h/max(sb,1e-9)*wb+(t_/max(lt,1e-9))*(1-wb)*min(1.0,lt/0.4); T.append(math.atan2(m@b,m@a)); W.append(max(wb,0.15*min(1.0,lt/0.4)))
        th=_atrack(T,W,0.0,OPT.get('lt_l2',1.0),cyc); lo=N//3 if rep==3 else 0
        for i in range(n):
            a,b=FR[lo+i]; e=a*math.cos(th[lo+i])+b*math.sin(th[lo+i]); u=U[lo+i]; f=Fd[lo+i]; e2=_nz(e-f*(e@f)); _LT.setdefault('%.5f'%PSA[i],{})[s]=[Matrix((np.stack([u,e,np.cross(u,e)],1)@M0.T).tolist()),Matrix((np.stack([f,e2,np.cross(f,e2)],1)@F0.T).tolist())]
def _leg_apply(p):
    for s,q in (_near(_LT,p) or {}).items():
        upd(); f=PB['foot'+s].tail-PB['foot'+s].head; t=PB['toe'+s].tail-PB['toe'+s].head
        for b,M in zip(('thigh','shin'),q): pb=PB[b+s]; pb.matrix=Matrix.Translation(pb.head)@(M@pb.bone.matrix_local.to_3x3()).to_4x4(); upd()
        PB['foot'+s].matrix_basis=Matrix.Identity(4); PB['toe'+s].matrix_basis=Matrix.Identity(4); aim('foot'+s,f); aim('toe'+s,t)
