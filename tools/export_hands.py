"""blender -b --factory-startup -P export_hands.py -- SRC_DIR GLB_DIR PNG_DIR   Skin from the posed hands -> one GLB and one preview picture per hand."""
import bpy, numpy as np, sys, os, math
from mathutils import Vector
SRC,GLB,PNG=[os.path.abspath(p) for p in sys.argv[sys.argv.index('--')+1:]][:3]
for d in (GLB,PNG): os.makedirs(d,exist_ok=True)
h=np.load(SRC+'/hands.npz'); S={}
for s,n in (('R','grip-right'),('L','grip-left')): S[n]=(h['v'+s],h['t'+s],h['w'+s],h['nv'+s],h['nt'+s])
for f,n in (('typeR','typing-right'),('typeL','typing-left'),('open','open'),('cup','cupped'),('child','child')):
    q=np.load(f'{SRC}/poses/{f}.npz'); S[n]=(q['v'],q['t'],q['w'],q['nv'],q['nt'])
q=S['typing-left']; S['typing-left']=(q[0]*[1,-1,1],q[1][:,::-1],q[2],q[3]*[1,-1,1],q[4][:,::-1])       # built as a right hand, mirrored in the film
for n,(v,t,w,nv,nt) in S.items():
    bpy.ops.wm.read_factory_settings(use_empty=True); sc=bpy.context.scene; obs=[]
    def mat(name,col,r,sss):
        m=bpy.data.materials.new(name); m.use_nodes=True; b=m.node_tree.nodes['Principled BSDF']; b.inputs['Base Color'].default_value=(*col,1); b.inputs['Roughness'].default_value=r; b.inputs['Subsurface Weight'].default_value=sss; b.inputs['Subsurface Scale'].default_value=.005; return m,b
    c=(v.min(0)+v.max(0))/2
    for name,V,T,ratio,(m,b) in (('skin',v,t,.12,mat('skin',(.42,.215,.13),.5,.2)),('nails',nv,nt,.10,mat('nails',(.55,.32,.24),.3,.1))):
        me=bpy.data.meshes.new(name); me.from_pydata((V-c).tolist(),[],T.tolist()); me.update()
        if name=='skin':
            a=me.color_attributes.new('Color','FLOAT_COLOR','POINT'); k=w[:,None]; col=np.concatenate([np.array([.40,.215,.13])*(1-k)+np.array([.47,.185,.12])*k,np.ones((len(w),1))],1); a.data.foreach_set('color',col.astype('f4').ravel())
            N=m.node_tree.nodes.new('ShaderNodeVertexColor'); N.layer_name='Color'; m.node_tree.links.new(N.outputs[0],b.inputs['Base Color'])
        o=bpy.data.objects.new(n+'-'+name,me); sc.collection.objects.link(o); me.materials.append(m); d=o.modifiers.new('d','DECIMATE'); d.ratio=ratio; bpy.context.view_layer.objects.active=o; o.select_set(True); bpy.ops.object.modifier_apply(modifier='d'); o.data.shade_smooth(); obs.append(o)
    bpy.ops.export_scene.gltf(filepath=f'{GLB}/{n}.glb',export_format='GLB',use_selection=True,export_yup=True); print('GLB',n,sum(len(o.data.polygons) for o in obs))
    # preview: three soft lights on a dark ground
    size=float(np.linalg.norm(v.max(0)-v.min(0))); grip=n.startswith('grip'); tgt=Vector((0,0,0)) if grip else Vector((float(v.max(0)[0]-c[0])-.10,0,0))
    if grip: tgt=Vector((0,0,float(v.max(0)[2]-c[2])-.075))
    dirs=Vector((-.75,-1,.35)) if n=='grip-right' else Vector((.75,-1,.35)) if grip else Vector((.45,.55 if n!='typing-left' else -.55,1.1)); R=.52
    cd=bpy.data.cameras.new('c'); co=bpy.data.objects.new('c',cd); sc.collection.objects.link(co); sc.camera=co; co.location=tgt+dirs.normalized()*R; co.rotation_euler=(tgt-co.location).to_track_quat('-Z','Y').to_euler(); cd.angle=math.radians(32); cd.clip_start=.01
    for off,e,col,sz in ((Vector((.5,-.3,.7)),5,(1,.86,.70),.25),(Vector((-.6,.1,.3)),2.2,(.6,.75,1),.4),(Vector((.1,.6,.2)),2,(1,.75,.5),.2)):
        l=bpy.data.lights.new('l','AREA'); l.energy=e; l.color=col; l.size=sz; lo=bpy.data.objects.new('l',l); sc.collection.objects.link(lo); lo.location=tgt+off; lo.rotation_euler=(-off).to_track_quat('-Z','Y').to_euler()
    W=bpy.data.worlds.new('w'); sc.world=W; W.use_nodes=True; W.node_tree.nodes['Background'].inputs[0].default_value=(.035,.04,.05,1)
    pr=bpy.context.preferences.addons['cycles'].preferences; pr.compute_device_type='METAL'; pr.get_devices(); [setattr(x,'use',x.type=='METAL') for x in pr.devices]
    sc.render.engine='CYCLES'; sc.cycles.device='GPU'; sc.cycles.samples=64; sc.cycles.use_denoising=True; sc.render.resolution_x=sc.render.resolution_y=640; sc.view_settings.view_transform='AgX'; sc.render.filepath=f'{PNG}/{n}.png'; bpy.ops.render.render(write_still=True)
