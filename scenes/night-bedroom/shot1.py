"""blender -b --factory-startup -P shot1.py -- OUTDIR SPP SCALE% FRAMES(a:b:step or list) [clay cam]   Renders shot 1. Finished frames are skipped, so it can be stopped and resumed."""
import sys,os
D=os.path.dirname(os.path.abspath(__file__)); AA=sys.argv[sys.argv.index('--')+1:]; FR=AA[3]
sys.argv=['x','--','/tmp/unused.png',AA[1],AA[2]]+AA[4:]
exec(compile(open(D+'/still.py').read().rsplit('bpy.ops.render.render',1)[0].replace('__file__',repr(D+'/still.py')),'still','exec'))
from mathutils import Euler,Quaternion
a=np.load(D+'/act1.npz'); os.makedirs(AA[0],exist_ok=True)
# the feed slides under a fixed header
o=bpy.data.objects['screen']; t=o.data.materials[0].node_tree; t.nodes.clear(); N=t.nodes; L=t.links.new
tc=N.new('ShaderNodeTexCoord'); sx=N.new('ShaderNodeSeparateXYZ'); L(tc.outputs['UV'],sx.inputs[0]); mp=N.new('ShaderNodeMapping'); LEN=3860.; HD=119/1160
fi=N.new('ShaderNodeTexImage'); fi.image=bpy.data.images.load(D+'/feed.png'); hi=N.new('ShaderNodeTexImage'); hi.image=bpy.data.images.load(D+'/head.png'); mp.inputs['Scale'].default_value=(1,1160/LEN,1); L(tc.outputs['UV'],mp.inputs[0]); L(mp.outputs[0],fi.inputs[0]); L(tc.outputs['UV'],hi.inputs[0])
gt=N.new('ShaderNodeMath'); gt.operation='GREATER_THAN'; gt.inputs[1].default_value=1-HD; L(sx.outputs[1],gt.inputs[0]); mx=N.new('ShaderNodeMix'); mx.data_type='RGBA'; L(gt.outputs[0],mx.inputs[0]); L(fi.outputs[0],mx.inputs[6]); L(hi.outputs[0],mx.inputs[7]); e=N.new('ShaderNodeEmission'); e.inputs[1].default_value=1.7; L(mx.outputs[2],e.inputs[0]); ou=N.new('ShaderNodeOutputMaterial'); L(e.outputs[0],ou.inputs[0])
def feed(s): mp.inputs['Location'].default_value=(0,1-(1160-119+119+s)/LEN+0*HD-0-(-119)/LEN*1.0,0)      # top of the strip sits right under the header at s=0
# phone and both hands move as one, around the wrists
piv=Vector((0,.33,-.09)); g=bpy.data.objects.new('grip',None); sc.collection.objects.link(g); g.location=piv; bpy.context.view_layer.update()
for n in ('phone','screen','handR','handL','nailR','nailL'):
    q=bpy.data.objects[n]; q.parent=g; q.matrix_parent_inverse=g.matrix_world.inverted()
HR,NR=bpy.data.objects['handR'].data,bpy.data.objects['nailR'].data; vR,nR,wR,nt=d['vR'].astype(float),d['nvR'].astype(float),a['wR'].astype(float),a['nailthumb']; R0=a['R0']
def rot(u,w):
    u=Vector(u).normalized(); return np.array(u.rotation_difference(Vector(w).normalized()).to_matrix())
def thumb(q):
    M=[rot(R0[i+1]-R0[i],q[i+1]-q[i]) for i in range(3)]; out=vR*wR[:,:1]
    for i in range(3): out+=((vR-R0[i])@M[i].T+q[i])*wR[:,i+1:i+2]
    HR.vertices.foreach_set('co',out.astype('f4').ravel()); HR.update(); m=nR.copy(); m[nt]=(nR[nt]-R0[2])@M[2].T+q[2]; NR.vertices.foreach_set('co',m.astype('f4').ravel()); NR.update()
C0=co.location.copy(); aim=Vector((0.004,.32,-.018)); sc.render.use_persistent_data=True; sc.cycles.denoising_use_gpu=True; sc.cycles.use_animated_seed=False
fr=range(*[int(x) for x in FR.split(':')]) if ':' in FR else [int(x) for x in FR.split(',')]
import time
for i in fr:
    p=f'{AA[0]}/f{i:04d}.png'
    if os.path.exists(p): continue
    t0=time.time(); feed(float(a['S'][i])); thumb(a['TH'][i]); g.location=piv+Vector(a['sway'][i]); g.rotation_euler=Euler(a['rot'][i])
    if not CLAY: c0=C0+Vector(a['cam'][i]); co.location=c0; co.rotation_quaternion=(aim+Vector((0,0,.010))*float(a['cam'][i][1]/.05)-c0).to_track_quat('-Z','Y'); c.dof.focus_distance=.345-float(a['cam'][i][1])
    sc.render.filepath=os.path.abspath(p)+'.part.png'; bpy.ops.render.render(write_still=True); os.replace(os.path.abspath(p)+'.part.png',p); print(f'@@ {i} {time.time()-t0:.1f}s',flush=True)
