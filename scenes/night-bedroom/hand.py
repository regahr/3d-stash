"""Right hand gripping the phone, posed directly in camera space (metres; x right, y away, z up). Phone centre (0,.32,0).
Bones -> smooth-blended round cones -> marching cubes. Left hand = mirror with its own small pose offsets."""
import numpy as np, sys
from skimage.measure import marching_cubes
H=.0004
def seg(P,a,b,r0,r1):
    a,b=np.array(a),np.array(b); ab=b-a; t=np.clip(((P-a)@ab)/(ab@ab),0,1)
    return np.linalg.norm(P-a-t[...,None]*ab,axis=-1)-(r0+(r1-r0)*t)
def smin(a,b,k): h=np.clip(.5+.5*(b-a)/k,0,1); return b+(a-b)*h-k*h*(1-h)
def pose(side):
    v=0 if side=='R' else 1                     # left hand sits a little lower and reaches less
    dz=-.012*v
    J=dict(
     wrist=(.092,.322,-.108), elbow=(.185,.215,-.33),
     thumb=[(.0800,.326,-.088),(.0685,.3080,-.056),(.0530,.3020,-.0300),(.0345+.002*v,.3066,-.0125-.004*v)],
     index=[(.0800,.343,-.004),(.0640,.3530,.030),(.0430,.3440,.0400),(.0245,.3345,.0420)],
     middle=[(.0835,.347,-.0235),(.0660,.3580,.0075),(.0410,.3480,.0165),(.0200,.3350,.0185)],
     ring=[(.0830,.346,-.0430),(.0660,.3565,-.0155),(.0430,.3465,-.0075),(.0235,.3345,-.0060)],
     pinky=[(.0800,.341,-.0610),(.0660,.3490,-.0395),(.0480,.3415,-.0320),(.0320,.3340,-.0300)])
    o=np.array([0,0,dz]); return {k:(np.array(p)+o) for k,p in J.items()}
RAD=dict(thumb=(.0140,.0108,.0098,.0084),index=(.0102,.0087,.0077,.0066),middle=(.0104,.0089,.0079,.0067),ring=(.0100,.0084,.0074,.0063),pinky=(.0090,.0074,.0065,.0055))
def field(P,J):
    W,E=J['wrist'],J['elbow']
    d=seg(P,E,W,.0385,.0235)
    for f in ('index','middle','ring','pinky'):                       # palm rays
        d=smin(d,seg(P,W*.72+J[f][0]*.28,J[f][0],.0145,RAD[f][0]+.0012),.011)
    d=smin(d,seg(P,W,J['thumb'][0],.0185,.0150),.020)
    d=smin(d,seg(P,J['thumb'][0],J['index'][0],.0095,.0085),.014)       # web of the thumb
    d=smin(d,seg(P,J['pinky'][0],W,.0115,.0165),.012)                  # heel of the hand
    for f,R in RAD.items():
        q=J[f]; g=None
        for i in range(3):
            c=seg(P,q[i],q[i+1],R[i],R[i+1]); g=c if g is None else smin(g,c,.0022)
        # joints: a slight swelling; pad: fuller pulp on the palm side of the last bone
        for i in (1,2): g=smin(g,np.linalg.norm(P-q[i],axis=-1)-R[i]*(1.0 if f=='thumb' else 1.03),.003)
        for i,ofs in ((1,(-.0016,.0016)),(2,(-.0011,.0011))):              # skin folds across the back of each joint
            ax=q[i+1]-q[i-1]; ax=ax/np.linalg.norm(ax); u=(P-q[i])@ax
            for o in ofs: g=g+(.00018 if f=="thumb" else .0003)*np.exp(-((u-o)/.0008)**2)
        d=smin(d,g,.0052 if f!='thumb' else .008)
    return d
def nail(P,q,R,out):                                                   # shell of the last bone, on its back side
    ax=q[3]-q[2]; L=np.linalg.norm(ax); ax=ax/L; out=out-ax*(out@ax); out/=np.linalg.norm(out); w=np.cross(ax,out)
    r=P-q[3]; u=r@ax; s=r@w; n=r@out
    half=R[3]*.80; ulo,uhi=-L*.42,R[3]*.80
    prof=R[3]*1.035*np.sqrt(np.clip(1-(s/(R[3]*1.12))**2,0,1))-np.clip(u/R[3],0,1)**2*R[3]*.40
    slab=np.abs(n-prof)-.00042
    e=np.sqrt(np.clip(np.abs(s)/half,0,9)**4+np.clip(np.abs((u-(ulo+uhi)/2)/((uhi-ulo)/2)),0,9)**4)-1
    return np.maximum(slab,e*half*.6)
def mesh(f,lo,hi,h):
    g=[np.arange(a,b,h) for a,b in zip(lo,hi)]; V=np.empty([len(x) for x in g],np.float32)
    Y,Z=np.meshgrid(g[1],g[2],indexing='ij')
    for i,x in enumerate(g[0]): V[i]=f(np.stack([np.full_like(Y,x),Y,Z],-1))
    v,t,n,_=marching_cubes(V,0,spacing=(h,)*3); return v+np.array(lo),t[:,::-1],
def build(side):
    J=pose(side); s=1 if side=='R' else -1
    v,t=mesh(lambda P:field(P,J),(.005,.18,-.36),(.24,.38,.062),.0007); print(side,len(v),len(t))
    # tint: warmer at joints and finger ends
    warm=np.zeros(len(v))
    for f in RAD:
        for i,(rad,a) in enumerate(((.013,.5),(.010,.75),(.009,.6),(.011,1.))): warm=np.maximum(warm,a*np.exp(-(np.linalg.norm(v-J[f][i],axis=1)/rad)**4))
    nv,nt=[],[]; k=0
    for f in RAD:
        q=J[f]; o=np.array([.25,-1.,.18]) if f=='thumb' else np.array([.15,1.,.1])
        lo,hi=q[2:4].min(0)-.013,q[2:4].max(0)+.013; a,b=mesh(lambda P:nail(P,q,RAD[f],o),lo,hi,.00022); nv.append(a); nt.append(b+k); k+=len(a)
    nv=np.concatenate(nv); nt=np.concatenate(nt)
    if s<0: v=v*[-1,1,1]; t=t[:,::-1]; nv=nv*[-1,1,1]; nt=nt[:,::-1]
    return ({f'v{side}':v.astype('f4'),f't{side}':t.astype('i4'),f'w{side}':warm.astype('f4'),f'nv{side}':nv.astype('f4'),f'nt{side}':nt.astype('i4')})
if __name__=='__main__':
    from multiprocessing import Pool
    out={}
    with Pool(2) as p:
        for o in p.map(build,'RL'): out.update(o)
    np.savez('hands.npz',**out)
