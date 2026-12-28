import bpy,json,math,sys,time;import numpy as np
sys.path.insert(0,'.');from mathutils import Vector as V,Matrix,Quaternion as Qn,Euler
t0=time.time();bpy.ops.wm.open_mainfile(filepath='me.blend');C=bpy.context;D=bpy.data;from rlib import colors
R=json.load(open('../sim/rig.json'));PT=json.load(open('parts.json'));A=Matrix(((1,0,0,0),(0,0,-1,0),(0,1,0,0),(0,0,0,1)));W=[Matrix(m) for m in R['W']];B=R['B']
o=D.objects['ME'];me=o.data
for x in list(D.objects):
    if x.type=='MESH' and x.name not in('ME','SMART','SCARF'):D.objects.remove(x)
# ---- 텍스처 굽기 (색 + 구석 그늘 + 위아래 은은한 색 차이)
colors();img=D.images.new('me_tex',1024,1024);s=C.scene;s.render.engine='CYCLES';s.cycles.samples=24;s.cycles.device='CPU'
for m in me.materials:
    nt=m.node_tree;N=nt.nodes;out=N['Material Output'];ao=N.new('ShaderNodeAmbientOcclusion');ao.samples=16;ao.inputs['Distance'].default_value=.16;ao.only_local=True;mx=N.new('ShaderNodeMix');mx.data_type='RGBA';c=m.diffuse_color;mx.inputs[6].default_value=(c[0]*.42,c[1]*.36,c[2]*.42,1);mx.inputs[7].default_value=c;em=N.new('ShaderNodeEmission');L=nt.links;L.new(ao.outputs['AO'],mx.inputs[0]);L.new(mx.outputs[2],em.inputs[0]);L.new(em.outputs[0],out.inputs[0]);t=N.new('ShaderNodeTexImage');t.image=img;N.active=t
bpy.ops.object.select_all(action='DESELECT');o.select_set(True);C.view_layer.objects.active=o
for x in D.objects:
    if x.type=='MESH':x.hide_render=x!=o
bpy.ops.object.bake(type='EMIT',margin=6,use_clear=True);img.filepath_raw='me_tex.png';img.file_format='PNG';img.save();print('BAKE',round(time.time()-t0))
mt=D.materials.new('나');mt.use_nodes=True;nt=mt.node_tree;t=nt.nodes.new('ShaderNodeTexImage');t.image=img;b=nt.nodes['Principled BSDF'];b.inputs['Roughness'].default_value=.65;nt.links.new(t.outputs[0],b.inputs['Base Color'])
mats=[m.name for m in me.materials];pm=[p.material_index for p in me.polygons];json.dump(mats,open('mats.json','w'));at=me.attributes.new('mat','INT','FACE')
for i,v in enumerate(pm):at.data[i].value=v
me.materials.clear();me.materials.append(mt)
# ---- 뼈대
ar=D.armatures.new('뼈대');ro=D.objects.new('뼈대',ar);C.collection.objects.link(ro);bpy.ops.object.select_all(action='DESELECT');ro.select_set(True);C.view_layer.objects.active=ro;bpy.ops.object.mode_set(mode='EDIT');eb=[]
ch={i:[j for j,b in enumerate(B) if b[1]==i] for i in range(len(B))}
for i,b in enumerate(B):
    e=ar.edit_bones.new(b[0]);L=max([ (W[j].translation-W[i].translation).length for j in ch[i]]+[0]) or .12;L=max(L,.05)
    if b[0]=='head':L=.6
    if b[0] in('Rig','root'):L=.2
    e.head=(0,0,0);e.tail=(0,L,0);e.matrix=A@W[i];eb.append(e)
    if b[1]>=0:e.parent=eb[b[1]]
bpy.ops.object.mode_set(mode='OBJECT');ar.display_type='STICK'
# ---- 가중치
cl=lambda x:max(0,min(1,x));ss=lambda a,b,x:(lambda t:t*t*(3-2*t))(cl((x-a)/(b-a)))
def torso(x,y,z):
    w={};s='l' if x>0 else 'r';ax=abs(x)
    a=ss(.17,.30,ax)*max(ss(.96,1.04,y),ss(.33,.38,ax)*ss(.8,.86,y));lo=ss(.40,.51,ax)*a;w['upperarm.'+s]=a-lo;w['lowerarm.'+s]=lo;r=1-a
    c=ss(.82,1.0,y);sp=ss(.55,.70,y);w['chest']=r*c;w['spine']=r*(sp-min(sp,c)) if sp>c else 0;hp=max(0,1-max(sp,c))*r;lg=.62*ss(.54,.40,y)*ss(.02,.14,ax);w['hips']=hp*(1-lg);w['upperleg.'+s]=hp*lg;return w
def wt(b,x,y,z):
    s='l' if x>0 else 'r';ax=abs(x)
    if b in('head','chest','hips'):return {b:1}
    if b in('tunic','torso','hem'):return torso(x,y,z)
    if b=='arm':return {'lowerarm.'+s:1}
    if b=='legs':
        u=ss(.52,.43,y)*ss(.0,.10,ax);k=ss(.33,.25,y)*u;return {'hips':1-u,'upperleg.'+s:u-k,'lowerleg.'+s:k}
    if b=='shin':return {'lowerleg.'+s:1}
    if b in('boots','foot'):
        f=ss(.17,.11,y) if b=='boots' else 1;t=ss(.12,.2,z)*f;return {'lowerleg.'+s:1-f,'foot.'+s:f-t,'toes.'+s:t}
    if b=='hand':
        h=ss(.69,.77,ax);return {'lowerarm.'+s:1-h,'hand.'+s:h}
vg={g.index:g.name[2:] for g in o.vertex_groups};bn=[]
for v in me.vertices:
    n=max(v.groups,key=lambda q:q.weight).group;bn.append(PT[vg[n]][1])
o.vertex_groups.clear();G={b[0]:o.vertex_groups.new(name=b[0]) for b in B[1:]}
for v,b in zip(me.vertices,bn):
    x,y,z=v.co.x,v.co.z,-v.co.y;w={k:q for k,q in wt(b,x,y,z).items() if q>.004};t=sum(w.values())
    for k,q in w.items():G[k].add([v.index],q/t,'REPLACE')
m=o.modifiers.new('뼈대','ARMATURE');m.object=ro;o.parent=ro
sc=D.objects['SCARF'];sc.vertex_groups.clear();g1=sc.vertex_groups.new(name='chest');g1.add(range(len(sc.data.vertices)),1,'REPLACE');m=sc.modifiers.new('뼈대','ARMATURE');m.object=ro;sc.parent=ro
# ---- 동작
fps=30;s.render.fps=fps;pb=ro.pose.bones;RQ=[Qn((b[8],b[5],b[6],b[7])) for b in B];RP=[V(b[2:5]) for b in B];WQ=[w.to_quaternion() for w in W];ID={b[0]:i for i,b in enumerate(B)}
for p in pb:p.rotation_mode='QUATERNION'
ro.animation_data_create()
def newact(n):
    a=D.actions.new(n);a.use_fake_user=True;ro.animation_data.action=a
    for p in pb:p.rotation_quaternion=(1,0,0,0);p.location=(0,0,0);p.scale=(1,1,1)
    return a
CL=json.load(open('clips.json'))
for k,n in(('idle','대기'),('run','달리기'),('sl1','베기')):
    c=CL[k];newact(n);pv={}
    for f in range(c['f']):
        fr=1+f/(c['f']-1)*c['d']*fps
        for i,b in enumerate(c['rb']):
            q=c['r'][f][i];z=RQ[b].inverted()@Qn((q[3],q[0],q[1],q[2]))
            if b in pv and pv[b].dot(z)<0:z.negate()
            pv[b]=z.copy();p=pb[B[b][0]];p.rotation_quaternion=z;p.keyframe_insert('rotation_quaternion',frame=fr)
        for i,b in enumerate(c['pb']):
            p=pb[B[b][0]];p.location=RQ[b].inverted().to_matrix()@(V(c['p'][f][i])-RP[b]);p.keyframe_insert('location',frame=fr)
# 직접 만든 동작: (뼈, 게임 좌표 기준 회전 xyz 도) 를 시간마다 적음
def key(t,rot,hy=0,hz=0,sc=None):
    fr=1+t*fps
    for n in BU:
        e=rot.get(n,(0,0,0));i=ID[n];d=Euler([math.radians(q) for q in e],'XYZ').to_quaternion();p=pb[n];p.rotation_quaternion=WQ[i].inverted()@d@WQ[i];p.keyframe_insert('rotation_quaternion',frame=fr)
    p=pb['hips'];p.location=(0,hy,hz);p.keyframe_insert('location',frame=fr);p=pb['root'];p.scale=sc or(1,1,1);p.keyframe_insert('scale',frame=fr)
BU=['hips','spine','chest','head','upperarm.l','lowerarm.l','hand.l','upperarm.r','lowerarm.r','hand.r','upperleg.l','lowerleg.l','foot.l','upperleg.r','lowerleg.r','foot.r']
dn=dict([('upperarm.l',(0,0,-62)),('upperarm.r',(0,0,62)),('lowerarm.l',(-22,0,-8)),('lowerarm.r',(-22,0,8))]);M=lambda **k:{**dn,**{a.replace('_','.'):b for a,b in k.items()}}
newact('인사')
for i in range(9):
    t=i*.2;w=18 if i%2 else -22;key(t,M(upperarm_r=(0,14,-14),lowerarm_r=(0,10,-52+w),hand_r=(0,0,w*.7),head=(0,0,-7+(2 if i%2 else -2)),chest=(0,0,-3),spine=(0,5,0),hips=(0,0,2)),hy=-.008*(i%2))
newact('승리')
cr=dict(hips=(18,0,0),upperleg_l=(-52,0,0),lowerleg_l=(74,0,0),foot_l=(-28,0,0),upperleg_r=(-52,0,0),lowerleg_r=(74,0,0),foot_r=(-28,0,0));up=lambda a:dict(upperarm_r=(0,16,-34+a),lowerarm_r=(0,8,-24),upperarm_l=(0,0,-38),lowerarm_l=(-10,0,-74))
key(0,M());key(.28,M(**cr,upperarm_l=(38,0,-50),upperarm_r=(38,0,50),head=(14,0,0)),-.13,0,(1.07,.86,1.07));key(.36,M(**cr,upperarm_l=(42,0,-50),upperarm_r=(42,0,50),head=(16,0,0)),-.14,0,(1.08,.84,1.08))
key(.5,M(**up(0),upperleg_l=(12,0,0),lowerleg_l=(18,0,0),upperleg_r=(-8,0,0),lowerleg_r=(10,0,0),foot_l=(30,0,0),foot_r=(30,0,0),head=(-12,0,0),chest=(-8,0,0)),.24,0,(.92,1.17,.92))
key(.7,M(**up(4),upperleg_l=(-50,0,0),lowerleg_l=(88,0,0),upperleg_r=(6,0,0),lowerleg_r=(26,0,0),head=(-14,0,6),chest=(-10,-10,0)),.52,0,(1,1,1))
key(.9,M(**up(2),upperleg_l=(-14,0,0),lowerleg_l=(20,0,0),upperleg_r=(-8,0,0),lowerleg_r=(12,0,0),head=(-6,0,4)),.2,0,(.95,1.09,.95))
key(1.0,M(**{**cr,**up(10)},head=(12,0,0)),-.11,0,(1.13,.76,1.13));key(1.14,M(**up(-4),head=(-8,0,6),chest=(-6,-6,0)),.01,0,(.97,1.05,.97));key(1.28,M(**up(3),head=(-6,0,6),chest=(-4,-6,0)),0)
for i in range(1,5):key(1.28+i*.28,M(**up(3+(7 if i%2 else 0)),head=(-6+(3 if i%2 else 0),0,6),chest=(-4,-6,0)),-.012*(i%2))
key(2.75,M())
ro.animation_data.action=None
for p in pb:p.rotation_quaternion=(1,0,0,0);p.location=(0,0,0);p.scale=(1,1,1)
bpy.ops.wm.save_as_mainfile(filepath='rigged.blend');print('RIG',round(time.time()-t0),[ (a.name,tuple(a.frame_range)) for a in D.actions])
# ---- 게임용 내보내기: 삼각형, 점마다 색 (텍스처에서 읽음)
me.calc_loop_triangles();px=np.array(img.pixels[:]).reshape(1024,1024,4);uv=me.uv_layers.active.data;nm=me.corner_normals;S2=lambda c:np.where(c<=.0031308,c*12.92,1.055*np.maximum(c,1e-9)**(1/2.4)-.055)
gi={g.index:g.name for g in o.vertex_groups};J=R['J'];jn=[B[j][0] for j in J];key_={};P=[];Nn=[];Cc=[];Ji=[];Wi=[];I=[];att=me.attributes['mat'].data
import struct
flat={m.name:m.diffuse_color[:] for m in D.materials}
for tr in me.loop_triangles:
    c=sum((V(uv[l].uv) for l in tr.loops),V((0,0)))/3;mi=att[tr.polygon_index].value
    for l,vi in zip(tr.loops,tr.vertices):
        u=V(uv[l].uv).lerp(c,.12);col=px[min(1023,max(0,int(u.y*1024))),min(1023,max(0,int(u.x*1024))),:3]
        k=(vi,mi)
        if k in key_:
            e=key_[k];Cc[e]=Cc[e]+col;Nn[e]=Nn[e]+np.array(nm[l].vector);cnt[e]+=1
        else:
            if not key_:cnt=[]
            e=key_[k]=len(P);P.append(me.vertices[vi].co[:]);Cc.append(np.array(col));Nn.append(np.array(nm[l].vector));cnt.append(1);w=sorted(((q.weight,jn.index(gi[q.group])) for q in me.vertices[vi].groups),reverse=True)[:4];t=sum(q[0] for q in w);w=[(int(round(q[0]/t*255)),q[1]) for q in w];w[0]=(255-sum(q[0] for q in w[1:]),w[0][1]);w+= [(0,0)]*(4-len(w));Wi.append([q[0] for q in w]);Ji.append([q[1] for q in w])
        I.append(e)
P=np.array(P);N=np.array(Nn);N/=np.linalg.norm(N,axis=1,keepdims=True)+1e-9;tg=lambda a:np.stack([a[:,0],a[:,2],-a[:,1]],1);P=tg(P);N=tg(N);Cc=np.clip(np.array(Cc)/np.array(cnt)[:,None],0,1)
np.savez('game.npz',p=P,n=N,c=Cc,j=np.array(Ji),w=np.array(Wi),i=np.array(I));print('GAME verts',len(P),'tris',len(I)//3,'bounds',P.min(0),P.max(0))
# ---- GLB (뷰어·보관용)
bpy.ops.object.select_all(action='DESELECT');D.objects['SMART'].hide_viewport=True
for x in(o,ro,sc):x.select_set(True)
bpy.ops.export_scene.gltf(filepath='me.glb',use_selection=True,export_animations=True,export_animation_mode='ACTIONS',export_image_format='JPEG',export_jpeg_quality=88,export_yup=True,export_force_sampling=True);print('ALL',round(time.time()-t0))
