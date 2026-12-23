"""blender -b --factory-startup -P still.py -- OUT.png SPP SCALE%   First-person: his hands, the phone with the tax post, the night room. Code only."""
import bpy, numpy as np, sys, os, math
from mathutils import Vector
A=sys.argv[sys.argv.index('--')+1:]; OUT=os.path.abspath(A[0]); SPP=int(A[1]); PCT=int(A[2]); CLAY=len(A)>3 and A[3]=='clay'
D=os.path.dirname(os.path.abspath(__file__)); bpy.ops.wm.read_factory_settings(use_empty=True); sc=bpy.context.scene
def mat(name,col,rough=.6,**k):
    m=bpy.data.materials.new(name); m.use_nodes=True; b=m.node_tree.nodes['Principled BSDF']; b.inputs['Base Color'].default_value=(*col,1); b.inputs['Roughness'].default_value=rough
    for a,v in k.items(): b.inputs[a.replace('_',' ')].default_value=v
    return m
def emis(name,col,s):
    m=bpy.data.materials.new(name); m.use_nodes=True; t=m.node_tree; t.nodes.clear(); e=t.nodes.new('ShaderNodeEmission'); e.inputs[0].default_value=(*col,1); e.inputs[1].default_value=s; o=t.nodes.new('ShaderNodeOutputMaterial'); t.links.new(e.outputs[0],o.inputs[0]); return m
def add(me,m,name='o',smooth=True):
    o=bpy.data.objects.new(name,me); sc.collection.objects.link(o)
    if m: me.materials.append(m)
    if smooth: me.shade_smooth()
    return o
def raw(name,v,f): me=bpy.data.meshes.new(name); me.from_pydata(v.tolist(),[],f.tolist()); me.update(); return me
def box(c,s,m,bev=.0,seg=4,name='box'):
    x,y,z=[q/2 for q in s]; v=np.array([[a*x,b*y,d*z] for a in(-1,1) for b in(-1,1) for d in(-1,1)]); f=np.array([[0,1,3,2],[4,6,7,5],[0,4,5,1],[2,3,7,6],[0,2,6,4],[1,5,7,3]])
    o=add(raw(name,v,f),m,name,False); o.location=c
    if bev: b=o.modifiers.new('b','BEVEL'); b.width=bev; b.segments=seg; o.data.shade_smooth()
    return o
# ---- skin
def skin():
    m=mat('skin',(.40,.205,.125),.48,Subsurface_Weight=.22,Subsurface_Scale=.006,Specular_IOR_Level=.38); m.node_tree.nodes['Principled BSDF'].inputs['Subsurface Radius'].default_value=(1,.32,.16)
    t=m.node_tree; N=t.nodes; L=t.links.new; b=N['Principled BSDF']; at=N.new('ShaderNodeAttribute'); at.attribute_name='warm'; tc=N.new('ShaderNodeTexCoord')
    mx=N.new('ShaderNodeMix'); mx.data_type='RGBA'; mx.inputs[6].default_value=(.40,.215,.130,1); mx.inputs[7].default_value=(.47,.185,.120,1); L(at.outputs['Fac'],mx.inputs[0])
    n=N.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=70; n.inputs['Detail'].default_value=4; L(tc.outputs['Object'],n.inputs['Vector']); h=N.new('ShaderNodeHueSaturation'); r=N.new('ShaderNodeMapRange'); r.inputs[3].default_value=.86; r.inputs[4].default_value=1.14; L(n.outputs[0],r.inputs[0]); L(r.outputs[0],h.inputs['Value']); L(mx.outputs[2],h.inputs['Color']); L(h.outputs[0],b.inputs['Base Color'])
    v=N.new('ShaderNodeTexVoronoi'); v.inputs['Scale'].default_value=1100; L(tc.outputs['Object'],v.inputs['Vector']); bp=N.new('ShaderNodeBump'); bp.inputs['Strength'].default_value=.10; bp.inputs['Distance'].default_value=.0004; L(v.outputs[0],bp.inputs['Height']); L(bp.outputs[0],b.inputs['Normal']); return m
SK=skin(); NL=mat('nail',(.52,.30,.225),.28,Subsurface_Weight=.2,Subsurface_Scale=.003)
d=np.load(D+'/hands.npz')
for s in 'RL':
    me=raw('hand'+s,d['v'+s],d['t'+s]); a=me.attributes.new('warm','FLOAT','POINT'); a.data.foreach_set('value',d['w'+s]); o=add(me,SK,'hand'+s); q=o.modifiers.new('s','SMOOTH'); q.factor=.5; q.iterations=3
    add(raw('nail'+s,d['nv'+s],d['nt'+s]),NL,'nail'+s)
# ---- phone
box((0,.3202,0),(.0745,.0080,.1535),mat('case',(.018,.02,.028),.35,Metallic=.3),.0035,5,'phone')
def screen():
    w,h=.0675,.0675*1160/540; r=.007; n=10; P=[]
    for cx,cz,a0 in ((w/2-r,h/2-r,0),(-w/2+r,h/2-r,90),(-w/2+r,-h/2+r,180),(w/2-r,-h/2+r,270)):
        for i in range(n+1): a=math.radians(a0+90*i/n); P.append((cx+r*math.cos(a),.31605,cz+r*math.sin(a)))
    me=bpy.data.meshes.new('scr'); me.from_pydata(P,[],[list(range(len(P)))]); uv=me.uv_layers.new()
    for l in me.loops: p=me.vertices[l.vertex_index].co; uv.data[l.index].uv=(p.x/w+.5,p.z/h+.5)
    m=bpy.data.materials.new('screen'); m.use_nodes=True; t=m.node_tree; t.nodes.clear(); im=t.nodes.new('ShaderNodeTexImage'); im.image=bpy.data.images.load(D+'/screens/scr-tax.png'); e=t.nodes.new('ShaderNodeEmission'); e.inputs[1].default_value=1.15; o=t.nodes.new('ShaderNodeOutputMaterial'); t.links.new(im.outputs[0],e.inputs[0]); t.links.new(e.outputs[0],o.inputs[0]); add(me,m,'screen',False)
screen()
# ---- room, camera at his eyes, looking across the bed to the desk and the window
wall=mat('wall',(.26,.265,.28),.9); wood=mat('wood',(.20,.095,.045),.5); cloth=mat('blanket',(.30,.33,.40),.95,Sheen_Weight=.3); WY=3.1
for c,s in (((-1.35,WY,0),(1.5,.1,3.4)),((.95,WY,0),(1.5,.1,3.4)),((-.2,WY,-.76),(.8,.1,1.86)),((-.2,WY,1.44),(.8,.1,.54))): box(c,s,wall)
box((-1.7,1.5,0),(.1,4,3.6),wall); box((2.1,1.5,0),(.1,4,3.6),wall); box((.2,1.5,1.72),(4,4,.1),wall); box((.2,1.5,-1.25),(4,4,.1),mat('floor',(.16,.13,.11),.4))
fr=mat('frame',(.10,.085,.075),.5)
for c,s in (((-.6,WY-.03,.67),(.05,.12,1.0)),((.2,WY-.03,.67),(.05,.12,1.0)),((-.2,WY-.03,.67),(.035,.08,1.0)),((-.2,WY-.03,.2),(.85,.14,.05)),((-.2,WY-.03,1.15),(.85,.12,.05))): box(c,s,fr)
box((-.2,WY+2.5,1.2),(9,.05,6),emis('sky',(.03,.06,.15),1.0)); g=np.random.default_rng(3)
for i in range(46):
    x,z=g.uniform(-1.6,1.0),g.uniform(-.1,1.05)**1.0; box((x,WY+2.3,z),(.035,.01,.045),emis(f'c{i}',[(1,.62,.28),(1,.8,.5),(.6,.8,1)][g.integers(3)],float(g.uniform(2,9))))
box((.62,2.65,-.42),(1.15,.6,.05),wood,.008); [box((x,y,-.85),(.05,.05,.8),wood) for x in(.1,1.14) for y in(2.4,2.9)]
box((.35,2.62,-.33),(.30,.02,.2),mat('lap',(.3,.31,.33),.4),.005)
def lathe(prof,c,m,n=48):
    v=np.array([[r*math.cos(2*math.pi*i/n),r*math.sin(2*math.pi*i/n),z] for r,z in prof for i in range(n)]); f=np.array([[j*n+i,j*n+(i+1)%n,(j+1)*n+(i+1)%n,(j+1)*n+i] for j in range(len(prof)-1) for i in range(n)]); o=add(raw('l',v,f),m,'lathe'); o.location=c; return o
LP=(.66,2.6,-.395); lathe([(0,0),(.085,0),(.085,.018),(.02,.035),(.013,.05),(.013,.30),(0,.30)],LP,wood); sh=mat('shade',(.85,.62,.36),.9); sh.node_tree.nodes['Principled BSDF'].inputs['Transmission Weight'].default_value=0
b=sh.node_tree.nodes['Principled BSDF']; b.inputs['Emission Color'].default_value=(1,.55,.20,1); b.inputs['Emission Strength'].default_value=3.2; lathe([(.15,.27),(.095,.47)],LP,sh)
def light(kind,loc,e,col,size=.1,to=None):
    l=bpy.data.lights.new('l',kind); l.energy=e; l.color=col; o=bpy.data.objects.new('l',l); sc.collection.objects.link(o); o.location=loc
    if kind=='AREA': l.size=size
    if kind=='POINT': l.shadow_soft_size=size
    if to is not None: o.rotation_mode='QUATERNION'; o.rotation_quaternion=(Vector(to)-Vector(loc)).to_track_quat('-Z','Y')
    return o
light('POINT',(LP[0],LP[1],LP[2]+.38),16,(1,.60,.28),.05)
light('AREA',(-.2,WY+.6,1.3),30,(.40,.55,1),.9,(0,.8,-.5))
light('AREA',(-.42,.02,.30),1.25,(.55,.70,1),.30,(0,.32,-.02))       # screen light bounced back off his face and shirt
light('AREA',(.55,.30,.30),1.9,(1,.62,.34),.22,(.05,.32,-.04))       # lamp light reaching the hands from the desk side
# blanket over his knees
n=170; X,Y=np.meshgrid(np.linspace(-1.1,1.1,n),np.linspace(.45,2.0,n)); r=np.random.default_rng(5)
Z=-.62+.27*np.exp(-((X+.20)/.17)**2-((Y-1.12)/.30)**2)+.25*np.exp(-((X-.21)/.17)**2-((Y-1.20)/.32)**2)
for i in range(26): a=r.uniform(0,6.28); f=r.uniform(6,26); Z+=.045/f**.62*np.abs(np.sin((X*math.cos(a)+Y*math.sin(a))*f+r.uniform(0,6)+1.2*np.sin(3*X+2*Y+i)))
Z-=.5*np.clip(np.abs(X)-.62,0,1)
f=np.array([[j*n+i,j*n+i+1,(j+1)*n+i+1,(j+1)*n+i] for j in range(n-1) for i in range(n-1)]); add(raw('bl',np.stack([X,Y,Z],-1).reshape(-1,3),f),cloth,'blanket')
# ---- camera and render
c=bpy.data.cameras.new('cam'); co=bpy.data.objects.new('cam',c); sc.collection.objects.link(co); sc.camera=co; co.location=(0,-.03,.012); co.rotation_mode='QUATERNION'; co.rotation_quaternion=(Vector((0.004,.32,-.018))-co.location).to_track_quat('-Z','Y')
c.sensor_fit='VERTICAL'; c.sensor_height=24; c.angle=math.radians(47); c.clip_start=.01; c.dof.use_dof=True; c.dof.focus_distance=.345; c.dof.aperture_fstop=5.0; c.dof.aperture_blades=0
w=bpy.data.worlds.new('w'); sc.world=w; w.use_nodes=True; w.node_tree.nodes['Background'].inputs[0].default_value=(.02,.03,.055,1); w.node_tree.nodes['Background'].inputs[1].default_value=.6
if CLAY:
    cm=mat('clay',(.6,.6,.6),.7); sc.view_layers[0].material_override=cm; w.node_tree.nodes['Background'].inputs[0].default_value=(1,1,1,1); w.node_tree.nodes['Background'].inputs[1].default_value=.5; c.dof.use_dof=False; light('AREA',(-.5,-.2,.6),6,(1,1,1),.2,(0,.32,0))
    if len(A)>4: 
        p=[float(x) for x in A[4].split(',')]; co.location=p[:3]; co.rotation_quaternion=(Vector(p[3:6])-co.location).to_track_quat('-Z','Y')
pr=bpy.context.preferences.addons['cycles'].preferences; pr.compute_device_type='METAL'; pr.get_devices()
for q in pr.devices: q.use=q.type=='METAL'
sc.render.engine='CYCLES'; sc.cycles.device='GPU'; sc.cycles.samples=SPP; sc.cycles.use_denoising=True; sc.cycles.denoiser='OPENIMAGEDENOISE'; sc.cycles.max_bounces=8; sc.cycles.sample_clamp_indirect=4
sc.render.resolution_x=1080; sc.render.resolution_y=1920; sc.render.resolution_percentage=PCT; sc.view_settings.view_transform='AgX'; sc.view_settings.look='AgX - Medium High Contrast'; sc.render.filepath=OUT; sc.render.image_settings.file_format='PNG'
bpy.ops.render.render(write_still=True)
