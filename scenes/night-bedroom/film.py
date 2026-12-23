"""blender -b --factory-startup -P film.py -- SCENE OUTDIR SPP SCALE% [every N-th frame]
Renders one scene of the film into OUTDIR/f####.png (film frame numbers). Finished frames are skipped, so it can stop and resume.
Scenes: mem bed lap day1 day14 day37 day60 smile email call offer"""
import sys,os
D=os.path.dirname(os.path.abspath(__file__)); X=sys.argv[sys.argv.index('--')+1:]; SCN,OD,SPP_,PCT_=X[0],os.path.abspath(X[1]),X[2],X[3]; NTH=int(X[4]) if len(X)>4 else 1
MAP=dict(mem='memory',bed='-',lap='laptop',day1='days1',day14='days2',day37='days1',day60='days1',smile='smile',email='email',call='call',offer='offer')
sys.argv=['x','--',MAP[SCN],'/tmp/unused.png',SPP_,PCT_]; src=open(D+'/board.py').read().rsplit('sc.render.filepath=OUTP',1)[0]
def sub(a,b):
    global src; assert src.count(a)==1,(src.count(a),a); src=src.replace(a,b)
sub("def typing(L_,lift=0):\n    x,y,z=L_; puthand(","def typing(L_,lift=0):\n    x,y,z=L_; global TR,TL; TR=puthand("); sub("; puthand('typeL'","; TL=puthand('typeL'")
sub("puthand('child',(-.005,-.110,.000),(.06,1,.03),(0,0,1),.62)","CH=puthand('child',(-.005,-.110,.000),(.06,1,.03),(0,0,1),.62)"); sub("yaw=math.radians(48); fx=Vector((-math.cos(yaw),-math.sin(yaw),-.10)); puthand(","yaw=math.radians(48); fx=Vector((-math.cos(yaw),-math.sin(yaw),-.10)); DH=puthand(")
sub("{'days1':3,'days2':24,'call':28}[SC]",repr({'day1':3,'day14':9,'day37':17,'day60':24,'call':26}.get(SCN,3)))
sub("lid=box(ct+","light_=0; lid=box(ct+"); sub("light('AREA',ct-Vector((0,.05,0)),.55","light('AREA',ct-Vector((0,.05,0)),.62")
exec(compile(src,'board','exec')); os.makedirs(OD,exist_ok=True); import time
def pics(names): return [bpy.data.images.load(f'{D}/app/{n}') for n in names]
def greener():                                                       # the film look washes out strong colours; put Halve's green back on the laptop
    m_=bpy.data.materials.get('lapscr')
    if m_:
        t=m_.node_tree; i_=[n for n in t.nodes if n.type=='TEX_IMAGE'][0]; e_=[n for n in t.nodes if n.type=='EMISSION'][0]; h_=t.nodes.new('ShaderNodeHueSaturation'); h_.inputs['Saturation'].default_value=1.0 if SCN=='call' else 1.32; t.links.new(i_.outputs[0],h_.inputs['Color']); gm=t.nodes.new('ShaderNodeGamma'); gm.inputs[1].default_value=1.0; t.links.new(h_.outputs[0],gm.inputs[0]); t.links.new(gm.outputs[0],e_.inputs[0])
def lapnode(): t=bpy.data.materials['lapscr'].node_tree; return [n for n in t.nodes if n.type=='TEX_IMAGE'][0]
def sm(a,b,x): x=min(1,max(0,(x-a)/(b-a))); return x*x*(3-2*x)
def wob(i,f,s,A): r=np.random.default_rng(s); return A*sum(math.sin(2*math.pi*f*r.uniform(.6,1.5)*i/30+r.uniform(0,6.28)) for _ in range(3))/1.7
def look(l,a_,fv,fo,fs): cam(l,a_,fv,fo,fs)
class Fingers:                                                       # tapping: each finger bends at its knuckle
    def __init__(s,hs,n,mirror,seed):
        q=np.load(f'{D}/poses/{n}.npz'); s.v,s.nv,s.w,s.nf,s.m,s.a=q['v'].astype(float),q['nv'].astype(float),q['fw'].astype(float),q['nf'],q['mcp'],q['ax']; s.hs=hs; r=np.random.default_rng(seed); s.ev=[]; t=.05
        while t<5: s.ev.append((t,int(r.choice(4,p=(.36,.30,.20,.14))))); t+=float(r.uniform(.10,.24))
        s.base=[o.matrix_world.copy() for o in hs]; s.sd=seed
    def set(s,t,i,quiet=0.,extra=()):
        th=np.full(4,-9.)
        for te,f in list(s.ev)+list(extra): th[f]+=16*math.exp(-((t-te)/.048)**2)*(1-quiet)
        out=s.v.copy(); no=s.nv.copy()
        for f in range(4):
            k=Vector(s.a[f]).normalized(); Rm=np.array(Matrix.Rotation(math.radians(th[f]),3,k)); out+=((s.v-s.m[f])@Rm.T+s.m[f]-s.v)*s.w[:,f:f+1]; j=s.nf==f; no[j]=(s.nv[j]-s.m[f])@Rm.T+s.m[f]
        for o,c_ in zip(s.hs,(out,no)): o.data.vertices.foreach_set('co',c_.astype('f4').ravel()); o.data.update()
        d_=Vector((wob(i,.5,s.sd,.0022),wob(i,.4,s.sd+1,.0020),abs(wob(i,.6,s.sd+2,.0018))))
        for o,b_ in zip(s.hs,s.base): o.matrix_world=Matrix.Translation(d_)@b_
def shoot(lo,hi_,fn,blur=None):
    greener()
    sc.render.use_motion_blur=bool(blur); sc.render.motion_blur_shutter=blur or .5
    for i in ([int(v) for v in os.environ['ONLY'].split(',')] if os.environ.get('ONLY') else range(lo,hi_,NTH)):
        p=f'{OD}/f{i:04d}.png'
        if os.path.exists(p): continue
        t0=time.time(); sc.frame_set(i+1); fn(i,(i-lo)/30); sc.render.filepath=p+'.part.png'; bpy.ops.render.render(write_still=True); os.replace(p+'.part.png',p); print(f'@@ {SCN} {i} {time.time()-t0:.1f}s',flush=True)
if SCN=='mem':                                                       # 90 pictures, every 2nd film frame from 8.3 s: dad's hand comes down, stays, gives a small squeeze
    B0=[o.matrix_world.copy() for o in DH]; C1=[o.matrix_world.copy() for o in CH]
    def fn(i,t):
        t=8.3+i/15; u=sm(8.6,9.7,t); sq=math.exp(-((t-11.75)/.22)**2)+.6*math.exp(-((t-12.35)/.2)**2); M_=Matrix.Translation(Vector((.05*(1-u),.055*(1-u),.075*(1-u)-.0022*sq)))@Matrix.Rotation(math.radians(-10*(1-u)+1.6*sq),4,'Y')
        for o,b_ in zip(DH,B0): o.matrix_world=M_@b_
        for o,b_ in zip(CH,C1): o.matrix_world=Matrix.Translation((0,wob(i*2,.3,3,.0012),0))@b_
        look((.012*math.sin(t*.5),-.27+.010*(t-8.3)/3,.345-.012*(t-8.3)/3),(.004,.012,.005),41,None,4)
    shoot(0,90,fn)
if SCN=='bed':
    hide(closed); laptop(DESK,'app/scr/g000.png'); LE=[n for n in bpy.data.materials['lapscr'].node_tree.nodes if n.type=='EMISSION'][0]; LG=[o for o in O if o.type=='LIGHT' and abs(o.data.energy-.62)<1e-3][0]
    A_=np.load(D+'/actA.npz'); mm=cloudmat(False); t2=mm.node_tree; N2=t2.nodes; L2=t2.links.new; ms=[n for n in N2 if n.type=='MIX_SHADER'][0]; ra=[n for n in N2 if n.type=='MAP_RANGE'][0]; al0=ra.inputs[0].links[0].from_socket; im=[n for n in N2 if n.type=='TEX_IMAGE'][0]; mp1=[n for n in N2 if n.type=='MAPPING'][0]; sx2=[n for n in N2 if n.type=='SEPXYZ'][0]; uvn=[n for n in N2 if n.type=='TEX_COORD'][0]
    def mth(op,a_,b_):
        q=N2.new('ShaderNodeMath'); q.operation=op
        for k,v in((0,a_),(1,b_)):
            if hasattr(v,'links'): L2(v,q.inputs[k])
            else: q.inputs[k].default_value=v
        return q.outputs[0]
    vG,vB,vD=[N2.new('ShaderNodeValue') for _ in range(3)]; mp3=N2.new('ShaderNodeMapping'); mp3.inputs['Scale'].default_value=(1.6,7,1); L2(uvn.outputs['UV'],mp3.inputs[0]); n3=N2.new('ShaderNodeTexNoise'); n3.inputs['Detail'].default_value=5; n3.inputs['Scale'].default_value=1.6; L2(mp3.outputs[0],n3.inputs[0])
    brk=mth('MULTIPLY',vB.outputs[0],mth('SUBTRACT',mth('MULTIPLY',mth('SUBTRACT',n3.outputs[0],.5),3.6),mth('MULTIPLY',sx2.outputs[0],1.15))); L2(mth('SUBTRACT',mth('ADD',mth('ADD',al0,vG.outputs[0]),brk),vD.outputs[0]),ra.inputs[0])
    CP=plane((0,.95,.13),(1,0,0),(0,0,1),.74,1.30,mm); CL_=light('AREA',(0,.80,.10),2.2,(1,.70,.38),.5,(0,.25,-.2)); HS=puthand('open',(0,0,0),(0,0,1),(0,-1,0)); BM=[o.matrix_world.copy() for o in HS]; sc.frame_start=1; sc.frame_end=530; prev=None
    for i in range(524):                                             # camera, phone and swipe hand are laid down first, so fast moves blur like a real eye
        f_=i+1; l_,a_=Vector(A_['loc'][i]),Vector(A_['aim'][i]); q=(a_-l_).to_track_quat('-Z','Y'); 
        if prev and q.dot(prev)<0: q.negate()
        prev=q.copy(); co.location=l_; co.rotation_quaternion=q; co.keyframe_insert('location',frame=f_); co.keyframe_insert('rotation_quaternion',frame=f_); g.location=piv+Vector(A_['pos'][i]); g.rotation_euler=Euler(A_['rot'][i]); g.keyframe_insert('location',frame=f_); g.keyframe_insert('rotation_euler',frame=f_)
        if 384<=i<=424:
            ph=float(A_['phi'][i]); ex=Vector((-math.sin(ph),.10,math.cos(ph))).normalized(); ez=Vector((.42*math.cos(ph)+.1,-.9,.42*math.sin(ph))); ez=(ez-ex*ez.dot(ex)).normalized(); ey=ez.cross(ex); M_=Matrix.Translation(Vector(A_['hand'][i]))@Matrix((ex,ey,ez)).transposed().to_4x4()
            for o in HS: o.rotation_mode='QUATERNION'; o.matrix_world=M_; o.keyframe_insert('location',frame=f_); o.keyframe_insert('rotation_quaternion',frame=f_)
    last=[None]
    def fn(i,t):
        t=i/30; feed(float(A_['S'][i])); thumb(A_['TH'][i]); e.inputs[1].default_value=float(A_['scr'][i]); c.angle=math.radians(float(A_['fov'][i])); c.dof.focus_distance=float(A_['foc'][i]); c.dof.aperture_fstop=float(A_['fst'][i])
        on=8.25<=t<14.6; CP.hide_render=not on; CL_.hide_render=not on
        if on:
            j=min(89,max(0,int((t-8.3)*15))); 
            if last[0]!=j: old=im.image; im.image=bpy.data.images.load(f'{D}/film/memhi/f{j:04d}.png'); last[0]=j; bpy.data.images.remove(old)
            vG.outputs[0].default_value=float(A_['G'][i]); vB.outputs[0].default_value=float(A_['B'][i]); vD.outputs[0].default_value=float(A_['Dd'][i]); mp1.inputs['Location'].default_value=(float(A_['drift'][i])*.5,-.12*t,0); mp3.inputs['Location'].default_value=(float(A_['drift'][i]),0,.2*t)
            CL_.data.energy=2.2*sm(8.4,9.4,t)*(1-sm(13.35,14.2,t))
        on2=sm(15.75,16.35,t); LE.inputs[1].default_value=.004+1.5*on2; LG.data.energy=.9*on2
        sw=12.93<=t<=14.0; [setattr(o,'hide_render',not sw) for o in HS]; [setattr(O[n_],'hide_render',t>12.93) for n_ in('handR','nailR')]
    shoot(0,522,fn,.32)
if SCN=='lap':
    hide(closed)
    TAPS=(.75,2.0,3.1); im_=pics(['scr/h0-00.png']+[f'scr/h{q}-{k:02d}.png' for q in(1,2,3) for k in range(28)]); nd=lapnode(); FRt=Fingers(TR,'typeR',0,21); FLt=Fingers(TL,'typeL',1,22); x,y,z=LAP
    def fn(i,t):
        k=0
        for q,tp in enumerate(TAPS):
            if t>=tp: k=1+28*q+min(27,int((t-tp)*30))
        nd.image=im_[k]; FRt.ev=[(tp-.03,0) for tp in TAPS]; FLt.ev=[(1.30,1),(1.48,0),(2.55,2),(2.72,1)]; FRt.set(t,i); FLt.set(t,i); u=sm(0,3.4,t); look((.002-.010*u+wob(i,.3,7,.002),-.02+.095*u,.05-.018*u+wob(i,.25,8,.002)),(.006-.012*u,.548,-.235+.020*u),52-5*u,.62-.085*u,5)
    shoot(522,648,fn)
if SCN.startswith('day'):
    d_=int(SCN[3:]); lo,hi_={1:(648,696),14:(696,744),37:(744,792),60:(792,858)}[d_]; im_=pics([f'scr/d{d_}-{k}.png' for k in range(4)]); nd=lapnode(); FRt=Fingers(TR,'typeR',0,d_); FLt=Fingers(TL,'typeL',1,d_+50); x,y,z=DESK
    def fn(i,t):
        L_=(hi_-lo)/30; k=(0 if t<.38 else 1 if t<.80 else 2 if (t<1.22 or d_!=60) else 3); nd.image=im_[k]; quiet=sm(1.26,1.42,t) if d_==60 else 0; FRt.set(t+.3,i,quiet); FLt.set(t+.3,i,quiet); u=t/L_; k0={1:0,14:.25,37:.5,60:.75}[d_]+.25*u
        look((x+wob(i,.4,3,.003),y-.60+.12*k0,z+.46-.07*k0+wob(i,.35,4,.003)),(x+.03-.03*k0,y+.12,z+.20-.05*k0),56-9*k0,.66,5)
    shoot(lo,hi_,fn)
if SCN=='smile':
    im_=pics([f'face/f{k:02d}.png' for k in range(13)]); nd=[n for n in bpy.data.materials['refl'].node_tree.nodes if n.type=='TEX_IMAGE'][0]
    def fn(i,t): nd.image=im_[int(round(12*sm(.45,1.5,t)))]; u=sm(0,2.4,t); look((.06+wob(i,.3,5,.003),2.16+.07*u,.55+wob(i,.3,6,.003)),(-.028,WY,.612-.02*u),44,.94-.07*u,1.3)
    shoot(858,930,fn)
if SCN in('email','offer'):
    lo,hi_=(930,996) if SCN=='email' else (1056,1122)
    def fn(i,t):
        up=1-sm(0,.42,t); joy=sm(.42,.62,t)*(1 if SCN=='offer' else 0); sh=joy*math.sin(2*math.pi*4.2*t)*math.exp(-max(0,t-.5)*1.1); g.location=piv+Vector((wob(i,.6,2,.0012),.03*up,-.085*up+.0075*sh)); g.rotation_euler=Euler((math.radians(-24*up+2.2*sh),math.radians(wob(i,.5,3,.4)),math.radians(wob(i,.5,4,.4)))); thumb(a['TH'][170]); u=sm(.3,2.1,t); look((wob(i,.3,5,.0015),-.03+.030*u,.012+wob(i,.3,6,.0015)),(.004,.32,-.012),46-3*u,.345-.03*u,4)
    shoot(lo,hi_,fn)
if SCN=='call':
    im_=pics([f'scr/call{k}.png' for k in range(8)]); nd=lapnode(); x,y,z=DESK
    def fn(i,t): nd.image=im_[(i//3)%8]; nod=math.exp(-((t-.65)/.12)**2)+.8*math.exp(-((t-1.02)/.12)**2); u=sm(0,2.0,t); look((x+wob(i,.3,5,.002),y-.56+.05*u,z+.32-.006*nod),(x+.002,y+.10,z+.135-.045*nod),43,.60-.05*u,4)
    shoot(996,1056,fn)
