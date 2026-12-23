"""Shot 1 timetable, 6 s at 30 fps: three flicks, then the tax post. The feed moves exactly with the thumb while it touches.  -> act1.npz"""
import numpy as np, hand
FPS,NF=30,180; T=np.arange(NF)/FPS; PX=.0675/540; DRAG,DT=185,.21; STEP=900; START=[.55,1.80,3.00]
mj=lambda x:(lambda x:x**3*(10-15*x+6*x*x))(np.clip(x,0,1)); ss=lambda a,b,x:(lambda t:t*t*(3-2*t))(np.clip((x-a)/(b-a),0,1))
V0=2*DRAG/DT; TAU=(STEP-DRAG)/V0
def scroll(t):
    s=0.
    for a in START:
        u=t-a
        if u>0: s+=DRAG*(min(u,DT)/DT)**2+(V0*TAU*(1-np.exp(-(u-DT)/TAU)) if u>DT else 0)
    return min(s,2700.)
S=np.array([scroll(t) for t in T]); S[T>4.55]=2700; m=(T>4.0)&(T<=4.55); S[m]=S[m]+(2700-S[m])*ss(4.0,4.55,T[m])
hi=hand.pose('R')['thumb'][3]+np.array([.0005,0,-.005]); lo=hi+np.array([.0035,0,-DRAG*PX]); up=np.array([0,-1.,0])
def tip(t):
    hover=lo+up*.0045
    if t<START[0]: return hover+(lo-hover)*mj((t-START[0]+.16)/.16)
    k=[i for i,a in enumerate(START) if t>=a][-1]; u=t-START[k]
    if u<DT: return lo+(hi-lo)*(u/DT)**2
    v=u-DT; top=hi+np.array([-.001,0,.0085])+up*.007
    if v<.20: q=v/.20; return hi+(top-hi)*np.array([mj(q),np.sin(q*np.pi/2),1-(1-q)**2])          # leaves the glass still moving
    if k==2: return top+(hi-top)*mj((v-.95)/.40)                                                   # sees it: thumb hangs, then sinks onto the glass
    w=(v-.21)/.46; e=mj(w); p=top+(hover-top)*e+up*.004*np.sin(np.pi*np.clip(w,0,1)); r=START[k+1]-t
    return p if r>.16 else hover+(lo-hover)*mj(1-r/.16) if e>=1 else p+(lo-p)*mj(1-r/.16)
def rodr(v,k,a): return v*np.cos(a)+np.cross(k,v)*np.sin(a)+k*(k@v)*(1-np.cos(a))
def reach(q,g):                                                      # both joints share the curl (tip joint a little more), then the whole thumb swings to the target
    d=np.diff(q,axis=0); L=np.linalg.norm(d,axis=1); u=d/L[:,None]; n=np.cross(u[0],u[2]); n/=np.linalg.norm(n); want=np.linalg.norm(g-q[0])
    def chain(a): e=[u[0],rodr(u[0],n,a),rodr(u[0],n,a*2.25)]; return np.cumsum(np.vstack([[0,0,0]]+[x*l for x,l in zip(e,L)]),0)
    lo_,hi_=np.radians(2),np.radians(85)
    for _ in range(40): m=(lo_+hi_)/2; lo_,hi_=(m,hi_) if np.linalg.norm(chain(m)[3])>want else (lo_,m)
    c=chain(lo_); a=c[3]/np.linalg.norm(c[3]); b=(g-q[0])/want; k=np.cross(a,b); sn=np.linalg.norm(k)
    return q[0]+(np.array([rodr(x,k/sn,np.arctan2(sn,a@b)) for x in c]) if sn>1e-9 else c)
R0=hand.pose('R')['thumb']; TH=np.array([reach(R0,tip(t)) for t in T]); err=np.abs(TH[:,3]-np.array([tip(t) for t in T])).max(); print('reach miss mm',round(err*1e3,2))
bend=lambda q:np.degrees(np.arccos(np.clip([(lambda a,b:a@b/np.linalg.norm(a)/np.linalg.norm(b))(q[i+1]-q[i],q[i+2]-q[i+1]) for i in(0,1)],-1,1))); print('bend rest',bend(R0).round(),'low',bend(TH[np.argmin(TH[:,3,2])]).round())
def nz(f,seed): g=np.random.default_rng(seed); return sum(np.sin(2*np.pi*f*g.uniform(.6,1.5)*T+g.uniform(0,6.28)) for _ in range(4))/2
touch=np.array([sum(np.exp(-((t-a-.10)/.10)**2) for a in START) for t in T]); grip=ss(4.35,4.75,T)
sway=np.stack([nz(.45,1)*.0011,nz(.35,2)*.0009,nz(.5,3)*.0010-.0012*touch-.004*ss(4.5,5.6,T)],1); rot=np.radians(np.stack([nz(.4,4)*.35-.8*touch+1.4*grip*(1-.5*ss(4.8,5.8,T)),nz(.35,5)*.45,nz(.3,6)*.35+.35*touch],1))
cam=np.stack([nz(.25,7)*.0016,.050*ss(4.15,5.9,T),nz(.22,8)*.0016+.0012*np.sin(2*np.pi*.27*T)],1)
v=np.load('hands.npz'); out={}
for s in 'R':                                                        # skin weights: which bone each point follows
    P=v['v'+s].astype(float); J=hand.pose(s); q=J['thumb']; W,E=J['wrist'],J['elbow']; Rr=hand.RAD['thumb']
    d=[hand.seg(P,q[i],q[i+1],Rr[i],Rr[i+1]) for i in range(3)]; b=hand.seg(P,E,W,.0385,.0235)
    for f in ('index','middle','ring','pinky'):
        b=np.minimum(b,hand.seg(P,W*.72+J[f][0]*.28,J[f][0],.0145,.011))
        for i in range(3): b=np.minimum(b,hand.seg(P,J[f][i],J[f][i+1],hand.RAD[f][i],hand.RAD[f][i+1]))
    D=np.stack([b]+d,1); w=np.exp(-(D-D.min(1,keepdims=True))/.0030); w/=w.sum(1,keepdims=True)
    wt=w[:,1:].sum(1); ln=lambda x:x/np.linalg.norm(x); u=lambda i:(P-q[i])@ln(ln(q[i]-q[i-1])+ln(q[i+1]-q[i]))   # along the thumb, from each joint
    f3=ss(-.0060,.0025,u(2)); f2=ss(-.0080,.0070,u(1)); w=np.stack([w[:,0],wt*(1-f3)*(1-f2),wt*(1-f3)*f2,wt*f3],1)     # skin shares two bones only close to a joint; the nail bed is stiff
    out['w'+s]=w.astype('f4')
nv=v['nvR']; dist=np.linalg.norm(nv-R0[3],axis=1); out['nailthumb']=dist<.0145
np.savez('act1.npz',T=T,S=S,TH=TH,R0=R0,sway=sway,rot=rot,cam=cam,**out); print('scroll per frame max',np.diff(S).max().round(1),'end',S[-1])
