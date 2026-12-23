"""blender -b --factory-startup -P board.py -- SCENE OUT.png [SPP SCALE%]   One storyboard picture. Scenes: grip sigh memory cloud swipe laptop days1 days2 smile email call offer"""
import sys,os
D=os.path.dirname(os.path.abspath(__file__)); X=sys.argv[sys.argv.index('--')+1:]; SC,OUTP=X[0],os.path.abspath(X[1]); sp=X[2] if len(X)>2 else '40'; pc=X[3] if len(X)>3 else '50'
sys.argv=['x','--','/tmp/unused_board',sp,pc,'0:0:1']; src=open(D+'/shot1.py').read().split("fr=range(")[0]; __file__=D+'/shot1.py'; exec(compile(src,'shot1','exec'))
from mathutils import Matrix
O=bpy.data.objects; PHONE=[o for o in O if o.parent==g]
def cam(loc,aim,fov=47,focus=None,f=4.0):
    co.location=loc; co.rotation_quaternion=(Vector(aim)-Vector(loc)).to_track_quat('-Z','Y'); c.angle=math.radians(fov); c.dof.focus_distance=focus or (Vector(aim)-Vector(loc)).length; c.dof.aperture_fstop=f
def hide(os_): 
    for o in os_: o.hide_render=True
def puthand(n,loc,ex,ez,s=1.,mirror=False,mt=None):                 # ex: where the fingers point, ez: where the back of the hand faces
    q=np.load(f'{D}/poses/{n}.npz'); ex=Vector(ex).normalized(); ez=Vector(ez); ez=(ez-ex*ez.dot(ex)).normalized(); ey=ez.cross(ex); k=-1 if mirror else 1; M=Matrix((ex,ey*k,ez)).transposed().to_4x4(); r=[]
    for v,t,m in((q['v'],q['t'],mt or SK),(q['nv'],q['nt'],NL)):
        t=t[:,::-1] if mirror else t; me=raw(n,v,t)
        if m is not NL: a_=me.attributes.new('warm','FLOAT','POINT'); a_.data.foreach_set('value',q['w'])
        o=add(me,m,n); o.matrix_world=Matrix.Translation(loc)@M@Matrix.Scale(s,4); r.append(o)
        if m is not NL: z=o.modifiers.new('s','SMOOTH'); z.factor=.5; z.iterations=3
    return r
def img(name,file,s=1.0,alpha=None):
    m=bpy.data.materials.new(name); m.use_nodes=True; t=m.node_tree; t.nodes.clear(); i=t.nodes.new('ShaderNodeTexImage'); i.image=bpy.data.images.load(D+'/'+file); i.extension='CLIP'; e=t.nodes.new('ShaderNodeEmission'); e.inputs[1].default_value=s; o=t.nodes.new('ShaderNodeOutputMaterial'); t.links.new(i.outputs[0],e.inputs[0]); t.links.new(e.outputs[0],o.inputs[0]); return m,t,i,e,o
def plane(c,ux,uz,w,h,m):
    ux,uz=Vector(ux).normalized(),Vector(uz).normalized(); c=Vector(c); P=[c-ux*w/2-uz*h/2,c+ux*w/2-uz*h/2,c+ux*w/2+uz*h/2,c-ux*w/2+uz*h/2]; me=bpy.data.meshes.new('p'); me.from_pydata(P,[],[(0,1,2,3)]); uv=me.uv_layers.new()
    for l,q in zip(me.loops,((0,0),(1,0),(1,1),(0,1))): uv.data[l.index].uv=q
    return add(me,m,'p',False)
def phonescreen(file,s=1.7):
    for l in list(mx.inputs[0].links): t.links.remove(l)
    mx.inputs[0].default_value=1; hi.image=bpy.data.images.load(D+'/screens/'+file); e.inputs[1].default_value=s
def morning(k=1.):
    bpy.data.materials['sky'].node_tree.nodes['Emission'].inputs[0].default_value=(.62,.80,1,1); bpy.data.materials['sky'].node_tree.nodes['Emission'].inputs[1].default_value=2.6*k
    for m in bpy.data.materials:
        if m.name[0]=='c' and m.name[1:].isdigit(): m.node_tree.nodes['Emission'].inputs[1].default_value=0
    for o in O:
        if o.name.startswith('box') and o.data.materials and o.data.materials[0].name[0]=='c' and o.data.materials[0].name[1:].isdigit(): o.hide_render=True
    light('AREA',(-.2,WY-.12,.67),60*k,(1,.90,.76),.9,(.15,1.2,-.6)); w.node_tree.nodes['Background'].inputs[0].default_value=(.55,.65,.8,1); w.node_tree.nodes['Background'].inputs[1].default_value=.7*k; light('POINT',(.1,.4,1.3),6*k,(1,.95,.88),.6)
    b=bpy.data.materials['shade'].node_tree.nodes['Principled BSDF']; b.inputs['Emission Strength'].default_value=.05
    for o in O:
        if o.type=='LIGHT' and o.data.type=='POINT' and abs(o.data.energy-16)<.1: o.data.energy=0
def laptop(L_,file,s=1.25):
    x,y,z=L_; al=mat('alu',(.34,.35,.37),.35,Metallic=.7); box((x,y,z-.006),(.315,.215,.013),al,.004); kb=mat('keys',(.03,.03,.035),.5)
    for r_ in range(5):
        n=12 if r_ else 13
        for k in range(n): box((x-.135+.27*(k+.5)/n,y+.075-r_*.0185,z+.0015),(.27/n-.0035,.0150,.003),kb)
    box((x,y-.062,z+.0008),(.10,.060,.0008),mat('pad',(.27,.28,.30),.3,Metallic=.5)); a_=math.radians(17); uz=Vector((0,math.sin(a_),math.cos(a_))); h=Vector((x,y+.106,z+.002)); ct=h+uz*.105
    lid=box(ct+Vector((0,.0035,0)),(.315,.006,.212),al,.003); lid.rotation_euler=(-a_,0,0); bz=plane(ct-Vector((0,math.cos(a_),-math.sin(a_)))*.0008,(1,0,0),uz,.309,.206,mat('bezel',(.008,.008,.01),.3)); plane(ct-Vector((0,math.cos(a_),-math.sin(a_)))*.0014,(1,0,0),uz,.296,.185,img('lapscr',file,s)[0])
    light('AREA',ct-Vector((0,.05,0)),.55,(.75,.85,1),.25,(x,y-.35,z+.25))
def typing(L_,lift=0):
    x,y,z=L_; puthand('typeR',(x+.088,y-.150,z+.079+lift),(-.10,1,-.02),(.08,0,1)); puthand('typeL',(x-.086,y-.156,z+.079),(.12,1,-.02),(-.08,0,1),mirror=True)
def notes(n):
    r=np.random.default_rng(11); cols=[(.85,.70,.22),(.80,.42,.36),(.42,.66,.52),(.45,.58,.80),(.82,.78,.66)]; P=[(.315+.118*i,-.10+.118*j) for j in range(6) for i in range(5)]; r.shuffle(P); ink=mat('ink',(.06,.06,.07),.9)
    for k,(x,z) in enumerate(P[:n]):
        a_=r.normal(0,.07); u=Vector((math.cos(a_),0,math.sin(a_))); v=Vector((-math.sin(a_),0,math.cos(a_))); q=Vector((x+r.normal(0,.008),WY-.056,z+r.normal(0,.008))); plane(q,u,v,.10,.10,mat('note',cols[r.integers(5)],.9))
        for i in range(r.integers(2,5)): plane(q+v*(.028-i*.017)-u*.010+Vector((0,-.001,0)),u,v,float(r.uniform(.035,.070)),.0045,ink)
def cloudmat(broken=False):
    m,t,i,e,o=img('mem','board/memory.png',1.5); N=t.nodes; L=t.links.new; uv=N.new('ShaderNodeTexCoord'); sx=N.new('ShaderNodeSeparateXYZ'); L(uv.outputs['UV'],sx.inputs[0]); mp_=N.new('ShaderNodeMapping'); mp_.inputs['Scale'].default_value=(2.2,2.8,1) if not broken else (1.6,7,1); L(uv.outputs['UV'],mp_.inputs[0]); n=N.new('ShaderNodeTexNoise'); n.inputs['Detail'].default_value=5; n.inputs['Scale'].default_value=1.6; L(mp_.outputs[0],n.inputs[0])
    def mth(op,a_,b_): q=N.new('ShaderNodeMath'); q.operation=op; [L(v,q.inputs[k]) if hasattr(v,'links') else setattr(q.inputs[k],'default_value',v) for k,v in((0,a_),(1,b_))]; return q.outputs[0]
    dx=mth('MULTIPLY',mth('SUBTRACT',sx.outputs[0],.5),2.0); dy=mth('MULTIPLY',mth('SUBTRACT',sx.outputs[1],.5),2.0); r2=mth('ADD',mth('MULTIPLY',dx,dx),mth('MULTIPLY',dy,dy)); al=mth('SUBTRACT',mth('ADD',1.05,mth('MULTIPLY',mth('SUBTRACT',n.outputs[0],.5),1.7)),mth('MULTIPLY',r2,1.25))
    if broken: al=mth('SUBTRACT',mth('ADD',al,mth('MULTIPLY',mth('SUBTRACT',n.outputs[0],.5),3.4)),mth('MULTIPLY',sx.outputs[0],1.15))
    ra=N.new('ShaderNodeMapRange'); ra.inputs[1].default_value=.05; ra.inputs[2].default_value=.75; ra.interpolation_type='SMOOTHSTEP'; L(al,ra.inputs[0]); tr=N.new('ShaderNodeBsdfTransparent'); ms=N.new('ShaderNodeMixShader'); L(ra.outputs[0],ms.inputs[0]); L(tr.outputs[0],ms.inputs[1]); L(e.outputs[0],ms.inputs[2]); L(ms.outputs[0],o.inputs[0]); return m
def lowphone(z=-.235): g.location=piv+Vector((0,.10,z)); g.rotation_euler=Euler((math.radians(-48),0,math.radians(3))); feed(2700); e.inputs[1].default_value=.55
thumb(R0); LAP=(0,.50,-.36); DESK=(.34,2.60,-.392); closed=[o for o in O if o.name.startswith('box') and o.data.materials and o.data.materials[0].name=='lap']
if SC=='sigh': lowphone(); cam((0,-.03,.03),(-.10,1.5,.10),58,2.9,2.8)
if SC=='memory':                                                     # dad's hand rests over his small hand, on a sunny wooden table
    hide([o for o in O if o.type in('MESH','LIGHT')]); w.node_tree.nodes['Background'].inputs[0].default_value=(1,.70,.42,1); w.node_tree.nodes['Background'].inputs[1].default_value=.45
    dad=mat('dadskin',(.34,.165,.095),.6,Subsurface_Weight=.2,Subsurface_Scale=.005); tb=mat('table',(.42,.21,.10),.55); nt_=tb.node_tree; tn=nt_.nodes.new('ShaderNodeTexNoise'); tm=nt_.nodes.new('ShaderNodeMapping'); tc_=nt_.nodes.new('ShaderNodeTexCoord'); tm.inputs['Scale'].default_value=(3,55,1); nt_.links.new(tc_.outputs['Object'],tm.inputs[0]); nt_.links.new(tm.outputs[0],tn.inputs[0]); cr=nt_.nodes.new('ShaderNodeMix'); cr.data_type='RGBA'; cr.inputs[6].default_value=(.30,.135,.06,1); cr.inputs[7].default_value=(.56,.30,.14,1); nt_.links.new(tn.outputs[0],cr.inputs[0]); nt_.links.new(cr.outputs[2],nt_.nodes['Principled BSDF'].inputs[0])
    plane((0,.6,-.030),(1,0,0),(0,1,0),4,3,tb); puthand('child',(-.005,-.110,.000),(.06,1,.03),(0,0,1),.62)
    yaw=math.radians(48); fx=Vector((-math.cos(yaw),-math.sin(yaw),-.10)); puthand('typeR',Vector((.0,.005,.036))-fx*.088,fx,(0,0,1),1.16,mt=dad)
    light('AREA',(-.75,.55,.55),16,(1,.74,.42),.12,(0,0,0)); light('AREA',(.4,-.5,.7),2.0,(1,.86,.72),.6,(0,0,0)); cam((0,-.27,.34),(.004,.012,.005),42,None,4)
if SC in('cloud','swipe'):
    lowphone(); 
    if SC=='swipe': hide([O['handR'],O['nailR']])
    plane((0,.95,.13),(1,0,0),(0,0,1),.74,1.30,cloudmat(SC=='swipe')); light('AREA',(0,.80,.10),2.2,(1,.70,.38),.5,(0,.25,-.2)); cam((0,-.03,.03),(0,1.2,.06),58,.98,4)
    if SC=='swipe':
        hs=puthand('open',(.115,.36,-.150),(-.42,.10,1),(.42,-.9,.12)); sc.render.use_motion_blur=True; sc.render.motion_blur_shutter=.16; sc.frame_set(2); c.dof.focus_distance=.40
        for h_ in hs:
            b_=h_.location.copy()
            for f_,dx_ in((1,.05),(2,0),(3,-.05)): h_.location=b_+Vector((dx_,0,-abs(dx_)*.15)); h_.keyframe_insert('location',frame=f_)
        sc.frame_set(2)
if SC=='laptop': hide(PHONE); laptop(LAP,'halve-page.png'); typing(LAP); cam((0,-.02,.05),(0,.545,-.235),52,.62,5)
if SC in('days1','days2','call'):
    hide(PHONE+closed+[O['blanket']]); laptop(DESK,'call-page.png' if SC=='call' else 'halve-page.png')
    if SC!='call': typing(DESK)
    notes({'days1':3,'days2':24,'call':28}[SC]); x,y,z=DESK
    if SC!='days1': morning(1.)
    if SC=='call': cam((x,y-.60,z+.36),(x,y+.10,z+.15),50,.62,4)
    else: cam((x,y-.66,z+.50),(x+.03,y+.12,z+.20),62,.66,5)
if SC=='smile':
    hide(PHONE+closed+[O['blanket']]); m,t_,i_,e_,o_=img('refl','face.png',.50); tr=t_.nodes.new('ShaderNodeBsdfTransparent'); ad=t_.nodes.new('ShaderNodeAddShader'); mu=t_.nodes.new('ShaderNodeMixRGB'); mu.blend_type='MULTIPLY'; mu.inputs[0].default_value=1; t_.links.new(i_.outputs[0],mu.inputs[1]); t_.links.new(i_.outputs[1],mu.inputs[2]); t_.links.new(mu.outputs[0],e_.inputs[0]); t_.links.new(tr.outputs[0],ad.inputs[0]); t_.links.new(e_.outputs[0],ad.inputs[1]); t_.links.new(ad.outputs[0],o_.inputs[0])
    plane((.012,WY-.004,.4975),(1,0,0),(0,0,1),.46,.767,m); cam((.06,2.18,.56),(-.03,WY,.615),44,.925,1.3)
if SC in('email','offer'): morning(.8); phonescreen('scr-invite.png' if SC=='email' else 'scr-offer.png',1.9); cam((0,-.03,.012),(.004,.32,-.018),47 if SC=='email' else 42,.345,4)
sc.cycles.transparent_max_bounces=16; sc.render.filepath=OUTP; bpy.ops.render.render(write_still=True)
