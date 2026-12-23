"""blender -b --factory-startup -P preview_props.py -- PROPS_DIR PNG_DIR   One preview picture per GLTF prop."""
import bpy,sys,os,glob,math
from mathutils import Vector
A,OUT=[os.path.abspath(p) for p in sys.argv[sys.argv.index('--')+1:]]; os.makedirs(OUT,exist_ok=True)
for p in sorted(glob.glob(A+'/*/*.gltf')):
    bpy.ops.wm.read_factory_settings(use_empty=True); sc=bpy.context.scene; bpy.ops.import_scene.gltf(filepath=p); bpy.context.view_layer.update()
    C=[o.matrix_world@Vector(c) for o in sc.objects if o.type=='MESH' for c in o.bound_box]; lo=Vector([min(c[i] for c in C) for i in range(3)]); hi=Vector([max(c[i] for c in C) for i in range(3)]); m=(lo+hi)/2; r=(hi-lo).length/2
    cd=bpy.data.cameras.new('c'); co=bpy.data.objects.new('c',cd); sc.collection.objects.link(co); sc.camera=co; cd.angle=math.radians(35); d=Vector((.7,-1,.55)).normalized(); co.location=m+d*r/math.sin(math.radians(17.5)); co.rotation_euler=(-d).to_track_quat('-Z','Y').to_euler(); cd.clip_start=.001; cd.clip_end=100
    for off,e in ((Vector((1.5,-1.5,2.5)),120),(Vector((-2,-1,1)),45),(Vector((0,2,2)),60)):
        l=bpy.data.lights.new('l','AREA'); l.size=1.5*r; l.energy=e*r*r; o=bpy.data.objects.new('l',l); sc.collection.objects.link(o); o.location=m+off*r; o.rotation_euler=(-off).to_track_quat('-Z','Y').to_euler()
    w=bpy.data.worlds.new('w'); sc.world=w; w.use_nodes=True; w.node_tree.nodes['Background'].inputs[0].default_value=(.10,.11,.13,1)
    q=bpy.context.preferences.addons['cycles'].preferences; q.compute_device_type='METAL'; q.get_devices(); [setattr(x,'use',x.type=='METAL') for x in q.devices]
    sc.render.engine='CYCLES'; sc.cycles.device='GPU'; sc.cycles.samples=32; sc.cycles.use_denoising=True; sc.render.resolution_x=sc.render.resolution_y=400; sc.render.filepath=f'{OUT}/{os.path.basename(os.path.dirname(p))}.png'; bpy.ops.render.render(write_still=True)
