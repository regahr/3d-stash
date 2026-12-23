"""Posable right hand: joint angles -> bones -> the same smooth skin as hand.py. Frame: wrist at 0, fingers +x, back of hand +z, thumb side +y (metres). -> poses/<name>.npz"""
import numpy as np, sys, os, hand
R=np.radians
MCP=dict(index=(.092,.026,0),middle=(.095,.004,.002),ring=(.089,-.0170,0),pinky=(.078,-.0350,-.004)); LEN=dict(index=(.045,.026,.022),middle=(.050,.030,.023),ring=(.046,.028,.023),pinky=(.036,.021,.020))
def d(yaw,pitch): return np.array([np.cos(R(yaw))*np.cos(R(pitch)),np.sin(R(yaw))*np.cos(R(pitch)),np.sin(R(pitch))])
def pose(flex,spread,thumb):                                         # flex: 4x3 degrees, spread: 4 yaws, thumb: three (yaw,pitch)
    J=dict(wrist=np.zeros(3),elbow=np.array([-.36,0,.004])); N={}
    for f,fl,sp in zip(('index','middle','ring','pinky'),flex,spread):
        p=np.array(MCP[f]); q=[p]; a=0
        for L,x in zip(LEN[f],fl): a+=x; p=p+d(sp,-a)*L; q.append(p)
        J[f]=np.array(q); N[f]=np.array([np.sin(R(a))*np.cos(R(sp)),np.sin(R(a))*np.sin(R(sp)),np.cos(R(a))])
    p=np.array([.024,.026,-.010]); q=[p]
    for L,(y,t) in zip((.040,.031,.026),thumb): p=p+d(y,t)*L; q.append(p)
    J['thumb']=np.array(q); a=d(*thumb[2]); side=np.cross(a,[0,0,1.]); N['thumb']=np.cross(side,a)*.55+np.array([-a[1],a[0],0])*.85; return J,N
rnd=lambda b,j:[[b[k]+j[i][k] for k in range(3)] for i in range(4)]
P=dict(
 typeR=(rnd((24,38,22),[(2,4,0),(-6,-2,0),(0,4,2),(6,4,0)]),(5,1,-4,-10),((38,-22),(22,-18),(10,-12))),
 typeL=(rnd((24,38,22),[(-8,0,0),(4,6,2),(-2,-4,0),(4,8,0)]),(6,1,-4,-11),((40,-20),(24,-20),(14,-14))),
 open=(rnd((6,12,8),[(-4,-2,0),(0,0,0),(3,3,2),(4,6,3)]),(13,3,-8,-21),((58,-10),(47,-4),(38,2))),
 cup=(rnd((26,30,20),[(-6,0,0),(0,2,0),(3,4,0),(6,6,0)]),(6,1,-4,-9),((52,-42),(34,-50),(14,-40))),
 child=(rnd((14,26,16),[(-2,0,0),(0,0,0),(2,4,0),(6,4,0)]),(9,1,-6,-15),((48,-16),(36,-10),(26,-6))))
def build(n):
    J,N=pose(*P[n]); v,t=hand.mesh(lambda X:hand.field(X,J),(-.34,-.075,-.115),(.205,.10,.052),.00105); warm=np.zeros(len(v))
    for f in hand.RAD:
        for i,(rad,a) in enumerate(((.013,.5),(.010,.75),(.009,.6),(.011,1.))): warm=np.maximum(warm,a*np.exp(-(np.linalg.norm(v-J[f][i],axis=1)/rad)**4))
    nv,nt,k=[],[],0
    for f in hand.RAD:
        q=J[f]; lo,hi=q[2:4].min(0)-.013,q[2:4].max(0)+.013; a,b=hand.mesh(lambda X:hand.nail(X,q,hand.RAD[f],N[f]),lo,hi,.0003); nv.append(a); nt.append(b+k); k+=len(a)
    Fs=('index','middle','ring','pinky'); D=[np.min([hand.seg(v,J[f][i],J[f][i+1],hand.RAD[f][i],hand.RAD[f][i+1]) for i in range(3)],0) for f in Fs]; D.append(np.minimum(hand.seg(v,J['wrist'],J['middle'][0],.03,.036),np.min([hand.seg(v,J['thumb'][i],J['thumb'][i+1],hand.RAD['thumb'][i],hand.RAD['thumb'][i+1]) for i in range(3)],0))); D=np.stack(D,1)
    fw=np.exp(-(D-D.min(1,keepdims=True))/.0022); fw/=fw.sum(1,keepdims=True); fw=fw[:,:4]; ax=[]
    for i,f in enumerate(Fs): q=J[f]; a_=(q[1]-q[0])/np.linalg.norm(q[1]-q[0]); u=(v-q[0])@a_; t_=np.clip((u+.006)/.016,0,1); fw[:,i]*=t_*t_*(3-2*t_); h_=a_*[1,1,0]; h_/=np.linalg.norm(h_); ax.append([-h_[1],h_[0],0])
    NV=np.concatenate(nv); nf=np.argmin([np.linalg.norm(NV-J[f][3],axis=1) for f in Fs]+[np.linalg.norm(NV-J['thumb'][3],axis=1)],0); extra=dict(fw=fw.astype('f4'),nf=nf,mcp=np.array([J[f][0] for f in Fs]),ax=np.array(ax))
    np.savez(f'poses/{n}.npz',**extra,v=v.astype('f4'),t=t.astype('i4'),w=warm.astype('f4'),nv=np.concatenate(nv).astype('f4'),nt=np.concatenate(nt).astype('i4')); return n,len(v)
if __name__=='__main__':
    os.makedirs('poses',exist_ok=True); from multiprocessing import Pool
    with Pool(5) as p: print(p.map(build,sys.argv[1:] or list(P)))
