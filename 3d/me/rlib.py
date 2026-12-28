import bpy,math
from mathutils import Vector as V
C=bpy.context;D=bpy.data
def setup(w,h,samples=24,bg=(.80,.84,.90)):
    s=C.scene;s.render.engine='CYCLES';s.cycles.device='CPU';s.cycles.samples=samples;s.cycles.use_denoising=True;s.render.resolution_x=w;s.render.resolution_y=h;s.render.film_transparent=True;s.view_settings.view_transform='Standard';s.cycles.max_bounces=3;s.render.threads_mode='AUTO';s.render.use_persistent_data=True
    wd=D.worlds.new('w');s.world=wd;wd.use_nodes=True;n=wd.node_tree.nodes['Background'];n.inputs[0].default_value=(.75,.82,1,1);n.inputs[1].default_value=.75
    for nm,p,e,c,sz in(('k',(-2.5,-4,4.5),260,(1,.95,.86),2.5),('f',(4,-3,2),70,(.8,.88,1),3),('r',(1,4,4),190,(.85,.92,1),2)):
        l=D.lights.new(nm,'AREA');l.energy=e;l.color=c;l.size=sz;o=D.objects.new(nm,l);C.collection.objects.link(o);o.location=p;o.rotation_euler=(V((0,0,1.1))-V(p)).to_track_quat('-Z','Y').to_euler()
    c=D.cameras.new('c');c.type='ORTHO';o=D.objects.new('c',c);C.collection.objects.link(o);s.camera=o;return o
def view(cam,yaw,el,tgt=(0,0,1.22),sc=2.75,d=8):
    y,e=math.radians(yaw),math.radians(el);p=V(tgt)+V((math.sin(y)*math.cos(e),-math.cos(y)*math.cos(e),math.sin(e)))*d;cam.location=p;q=(V(tgt)-p).to_track_quat('-Z','Y');cam.rotation_euler=q.to_euler();cam.data.ortho_scale=sc
def colors():
    import json
    def s(h):
        c=[int(h[i:i+2],16)/255 for i in(1,3,5)];return[x/12.92 if x<=.04045 else((x+.055)/1.055)**2.4 for x in c]
    for m in D.materials:
        if m.node_tree and m.node_tree.nodes.get('Principled BSDF'):
            b=m.node_tree.nodes['Principled BSDF'];b.inputs['Base Color'].default_value=m.diffuse_color;b.inputs['Roughness'].default_value=.35 if m.name=='gold' else .62;b.inputs['Metallic'].default_value=.5 if m.name=='gold' else 0
            if m.name=='shine':b.inputs['Emission Color'].default_value=(1,1,1,1);b.inputs['Emission Strength'].default_value=1
def only(n):
    for o in D.objects:
        if o.type=='MESH':o.hide_render=o.name not in n
def shot(f):C.scene.render.filepath=f;bpy.ops.render.render(write_still=True)
