import bpy,sys,math;sys.path.insert(0,'.');bpy.ops.wm.open_mainfile(filepath='rigged.blend');from rlib import *;from mathutils import Quaternion as Qn,Euler
import json
K=sys.argv[-1];o=D.objects['ME'];ro=D.objects['뼈대'];s=C.scene
R=json.load(open('../sim/rig.json'));from mathutils import Matrix;WQ={b[0]:Matrix(m).to_quaternion() for b,m in zip(R['B'],R['W'])}
def rest(dn=1):
    ro.animation_data.action=None
    for p in ro.pose.bones:p.rotation_quaternion=(1,0,0,0);p.location=(0,0,0);p.scale=(1,1,1)
    if dn:
        for n,e in(('upperarm.l',(0,0,-55)),('upperarm.r',(0,0,55)),('lowerarm.l',(-10,0,-6)),('lowerarm.r',(-10,0,6))):
            d=Euler([math.radians(q) for q in e]).to_quaternion();ro.pose.bones[n].rotation_quaternion=WQ[n].inverted()@d@WQ[n]
def wire(src,quads,arm):
    w=src.copy();w.data=src.data.copy();C.collection.objects.link(w);w.name='WIRE_'+src.name;m=D.materials.new('wire');m.use_nodes=True;n=m.node_tree;e=n.nodes.new('ShaderNodeEmission');e.inputs[0].default_value=(.02,.03,.08,1);n.links.new(e.outputs[0],n.nodes['Material Output'].inputs[0]);w.data.materials.clear();w.data.materials.append(m)
    for p in w.data.polygons:p.material_index=0
    q=w.modifiers.new('w','WIREFRAME');q.thickness=.0065;q.use_replace=True;q.use_even_offset=False;q.offset=.6;return w
if K=='turn':
    cam=setup(640,760,40);rest();only(['ME','SCARF'])
    for i,(y,e) in enumerate([(0,3),(90,3),(40,14),(180,3),(0,89.9),(0,-89.9)]):
        view(cam,y,e,(0,0,1.22) if abs(e)<80 else (0,.03,1.2),2.72 if abs(e)<80 else 2.0);shot(f'/tmp/claude-0/s/130292540809/scratchpad/me/t{i}.png')
elif K=='mesh':
    cam=setup(640,760,24);rest(0);colors();sm=D.objects['SMART'];sm.hide_viewport=False
    for p in sm.data.polygons:p.use_smooth=False
    a=wire(sm,0,0);b=wire(o,1,1)
    for n,L in(('s',['SMART',a.name]),('r',['ME',b.name])):
        only(L)
        for i,(y,e) in enumerate([(28,8),(205,8)]):view(cam,y,e,(0,0,1.25),2.72);shot(f'/tmp/claude-0/s/130292540809/scratchpad/me/{n}{i}.png')
    for n,ob in(('s',sm),('r',o)):
        u=ob.data.uv_layers.active.data;json.dump([[list(u[l].uv) for l in p.loop_indices] for p in ob.data.polygons],open(f'uv_{n}.json','w'))
    col=[]
    for p in sm.data.polygons:c=sm.data.materials[p.material_index].diffuse_color;col.append(c[:3])
    json.dump([list(c) for c in col],open('uvc_s.json','w'))
else:
    cam=setup(300,360,12);only(['ME','SCARF'])
    for n in('승리','인사','베기','달리기'):
        ro.animation_data.action=D.actions[n]
        try:ro.animation_data.action_slot=D.actions[n].slots[0]
        except Exception as e:print(e)
        a,b=D.actions[n].frame_range;k=8
        for i in range(k):
            f=(1+[.0,.32,.5,.66,.86,1.0,1.28,1.7][i]*30) if n=='승리' else a+(b-a)*i/k;s.frame_set(int(f),subframe=f%1);view(cam,-24 if n in('승리','인사') else 28,8,(0,0,1.45),3.5);shot(f'/tmp/claude-0/s/130292540809/scratchpad/me/m_{n}{i}.png')
