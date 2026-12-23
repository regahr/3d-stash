"""Act A, 0 to 17.4 s, one unbroken look: scroll, tax post, sigh, memory, swipe, the laptop. Every curve per frame -> actA.npz"""
import numpy as np
from scipy.interpolate import PchipInterpolator
src=open('act1.py').read().split("def nz(f,seed)")[0]
for a,b in (("FPS,NF=30,180","FPS,NF=30,524"),("START=[.55,1.80,3.00]","START=[.30,1.15,2.00]"),("S[T>4.55]=2700; m=(T>4.0)&(T<=4.55)","S[T>3.35]=2700; m=(T>2.85)&(T<=3.35)"),("ss(4.0,4.55,T[m])","ss(2.85,3.35,T[m])"),("w=(v-.21)/.46","w=(v-.21)/.34")): assert src.count(a)==1,a; src=src.replace(a,b)
exec(compile(src,'act1','exec'))
def nz(f,seed): g=np.random.default_rng(seed); return sum(np.sin(2*np.pi*f*g.uniform(.6,1.5)*T+g.uniform(0,6.28)) for _ in range(4))/2
def K(*k): t=[a for a,_ in k]; v=np.array([b for _,b in k],float); return PchipInterpolator(t,v,axis=0)(np.clip(T,t[0],t[-1]))
E=lambda a,b:mj((T-a)/(b-a))
touch=np.array([sum(np.exp(-((t-a-.10)/.10)**2) for a in START) for t in T]); hah=3.96; td=np.clip(T-hah,0,None); jolt=np.exp(-td*5)*np.sin(2*np.pi*3.2*td)*ss(0,.10,td); grip=ss(3.4,3.9,T); low=E(7.55,8.75); lower=E(12.70,13.15)
beat=sum(np.exp(-((T-t)/.07)**2) for t in (6.33,6.88,7.35))                              # small shakes on udah, bikin emosi, aja
pos=np.stack([nz(.45,1)*.0011,nz(.35,2)*.0009+.10*low,nz(.5,3)*.0010-.0012*touch+.010*jolt-.004*beat-.235*low-.20*lower],1)
rot=np.radians(np.stack([nz(.4,4)*.35-.8*touch+1.6*grip+3.0*jolt+1.2*beat-49*low,nz(.35,5)*.45+1.0*jolt,nz(.3,6)*.35+.35*touch+3*low],1))
br=np.sin(2*np.pi*.27*T); inh=np.exp(-((T-7.55)/.45)**2)-.8*np.exp(-((T-8.75)/.55)**2)     # breath in, then the sigh
loc=K((0,(0,-.03,.012)),(3.5,(0,-.03,.012)),(4.6,(0,.005,.012)),(7.2,(0,.012,.012)),(8.7,(0,-.03,.030)),(13.0,(0,-.03,.030)),(13.6,(.004,-.034,.030)),(15.0,(0,-.02,.034)),(17.45,(.03,.10,.030)))
loc+=np.stack([nz(.25,7)*.0016,-.012*jolt,nz(.22,8)*.0014+.0013*br+.013*inh],1)
aim=K((0,(.004,.32,-.018)),(7.3,(.004,.33,-.012)),(8.75,(-.07,1.5,.13)),(9.6,(0,1.3,.075)),(12.9,(.01,1.3,.085)),(13.7,(-.04,1.4,.10)),(14.7,(-.06,1.6,.12)),(16.3,(.335,2.70,-.27)),(17.45,(.34,2.70,-.285)))
dist=np.linalg.norm(aim-loc,axis=1)[:,None]; aim+=np.stack([nz(.3,9)*.004,0*T,nz(.27,10)*.004],1)*dist
fov=K((0,47),(7.4,46),(8.8,58),(14.6,56),(16.4,33),(17.45,24)); foc=np.exp(K((0,np.log(.345)),(7.4,np.log(.32)),(8.6,np.log(2.7)),(9.4,np.log(.985)),(13.4,np.log(.97)),(14.3,np.log(2.9)),(17.45,np.log(2.6)))); fst=K((0,5),(7.4,5),(8.7,2.8),(9.4,4),(14.3,3),(17.45,2.4))
G=K((8.25,-2.4),(9.35,0),(17.4,0)); B=E(13.22,13.70); Dd=3.6*ss(13.35,14.45,T); drift=.05*T+1.1*E(13.2,14.6); scr=1.7-1.15*low
hand_=K((12.90,(.31,.32,-.44)),(13.18,(.215,.36,-.175)),(13.45,(.035,.37,-.125)),(13.72,(-.185,.36,-.175)),(14.02,(-.36,.32,-.47))); phi=np.radians(K((12.90,-22),(13.18,-8),(13.45,22),(13.72,52),(14.02,68)))
np.savez('actA.npz',T=T,S=S,TH=TH,R0=R0,pos=pos,rot=rot,loc=loc,aim=aim,fov=fov,foc=foc,fst=fst,G=G,B=B,Dd=Dd,drift=drift,scr=scr,hand=hand_,phi=phi)
q=np.diff(loc,2,axis=0); print('reach',err*1e3,'camera sharpest mm',np.abs(q).max()*1e3,'at',np.abs(q).max(1).argmax()/30)
