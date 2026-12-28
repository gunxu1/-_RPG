# 내 캐릭터 만들기 (블렌더 5.3). 게임 좌표(x, y위, z앞) → 블렌더(x, -z, y)
import bpy,bmesh,math,json,sys,time
from mathutils import Vector as V,Matrix,Euler,Quaternion
t0=time.time()
bpy.ops.wm.read_factory_settings(use_empty=True);C=bpy.context;D=bpy.data
g=lambda x,y,z:V((x,-z,y))
def link(me,n):
    o=D.objects.new(n,me);C.collection.objects.link(o);return o
def ell(c,r,rot=(0,0,0),seg=24):
    bm=bmesh.new();bmesh.ops.create_uvsphere(bm,u_segments=seg,v_segments=seg//2,radius=1);M=Matrix.Translation(g(*c))@Euler((-rot[0],-rot[2],rot[1])).to_matrix().to_4x4()@Matrix.Diagonal((r[0],r[2],r[1],1));bm.transform(M);me=D.meshes.new('e');bm.to_mesh(me);bm.free();return link(me,'e')
def tube(P,R,flat=1.0,res=8):
    cu=D.curves.new('t','CURVE');cu.dimensions='3D';cu.bevel_depth=1;cu.bevel_resolution=4;cu.use_fill_caps=True;cu.resolution_u=res;s=cu.splines.new('NURBS');s.points.add(len(P)-1)
    for i,p in enumerate(P):
        q=g(*p);s.points[i].co=(*q,1);s.points[i].radius=R[i]
    s.use_endpoint_u=True;s.order_u=min(4,len(P));o=D.objects.new('t',cu);C.collection.objects.link(o);dg=C.evaluated_depsgraph_get();me=D.meshes.new_from_object(o.evaluated_get(dg));D.objects.remove(o);return link(me,'t')
def lathe(pr,sx=1,sz=1,c=(0,0),seg=40,wob=None):
    bm=bmesh.new();rings=[]
    for i,(r,y) in enumerate(pr):
        L=[]
        for k in range(seg):
            a=k/seg*2*math.pi;yy=y+(wob(a,i) if wob else 0);L.append(bm.verts.new(g(c[0]+math.sin(a)*r*sx,yy,c[1]+math.cos(a)*r*sz)))
        rings.append(L)
    for a,b in zip(rings,rings[1:]):
        for k in range(seg):bm.faces.new((a[k],a[(k+1)%seg],b[(k+1)%seg],b[k]))
    bm.faces.new(rings[0][::-1]);bm.faces.new(rings[-1]);bmesh.ops.recalc_face_normals(bm,faces=bm.faces);me=D.meshes.new('l');bm.to_mesh(me);bm.free();return link(me,'l')
def box(c,s,rot=(0,0,0),bev=.012):
    bm=bmesh.new();bmesh.ops.create_cube(bm,size=1);bm.transform(Matrix.Diagonal((s[0],s[2],s[1],1)))
    if bev:bmesh.ops.bevel(bm,geom=bm.edges[:],offset=bev,segments=1,affect='EDGES')
    bm.transform(Matrix.Translation(g(*c))@Euler((-rot[0],-rot[2],rot[1])).to_matrix().to_4x4());me=D.meshes.new('b');bm.to_mesh(me);bm.free();return link(me,'b')
def act(o):
    bpy.ops.object.select_all(action='DESELECT');o.select_set(True);C.view_layer.objects.active=o
def join(L,n):
    bpy.ops.object.select_all(action='DESELECT')
    for o in L:o.select_set(True)
    C.view_layer.objects.active=L[0]
    if len(L)>1:bpy.ops.object.join()
    o=C.object;o.name=n;return o
def mod(o,t,**k):
    act(o);m=o.modifiers.new('m',t)
    for a,b in k.items():setattr(m,a,b)
    bpy.ops.object.modifier_apply(modifier=m.name)
def fuse(L,n,vs=.02,sm=6,cut=None):
    o=join(L,n);mod(o,'REMESH',mode='VOXEL',voxel_size=vs)
    for c in cut or []:
        mod(o,'BOOLEAN',operation='DIFFERENCE',object=c,solver='EXACT');D.objects.remove(c)
    if cut:mod(o,'REMESH',mode='VOXEL',voxel_size=vs)
    if sm:mod(o,'SMOOTH',iterations=sm,factor=.5)
    return o
SK,HR,TU,TR,GO,PA,BO,LE,DK,WH,BL,MO,SC='skin hair tunic trim gold pants boot leather dark white blush mouth scarf'.split()
COL={SK:'#f2bf98',HR:'#6b3f22',TU:'#2f55b8',TR:'#e8b23a',GO:'#e8b23a',PA:'#3b3152',BO:'#7a4520',LE:'#8d5a30',DK:'#241a20',WH:'#ffffff',BL:'#ee8d7c',MO:'#8a3a34',SC:'#d8343f'}
P={} # 이름: (물체, 재질, 목표 면수, 뼈)
def part(n,o,m,q,b):P[n]=(o,m,q,b)
# --- 머리
hd=fuse([ell((0,1.71,0),(.5,.47,.47)),ell((0,1.58,.08),(.41,.32,.38)),ell((.49,1.62,-.01),(.07,.115,.085)),ell((-.49,1.62,-.01),(.07,.115,.085)),ell((0,1.575,.475),(.04,.032,.045)),tube([(0,1.18,0),(0,1.4,-.02)],[.13,.15])],'head',.02,5)
part('head',hd,SK,620,'head')
# --- 머리카락: 껍데기에서 얼굴 자리를 파내고 가닥을 붙임
sh=[ell((0,1.765,-.045),(.55,.52,.535))];cut=[ell((0,1.40,.42),(.485,.47,.47)),ell((0,1.17,0),(.7,.27,.8)),ell((.5,1.6,.05),(.16,.16,.13)),ell((-.5,1.6,.05),(.16,.16,.13))]
lk=tube
def lock(P_,w,t=.02):
    n=len(P_);return tube(P_,[w*.8,w,w*.72,t][:n] if n==4 else [w*.8,w*1.02,w*.9,w*.55,t])
B=[lock([(.16,2.2,.2),(.2,2.12,.47),(.1,1.96,.585),(-.03,1.82,.59),(-.12,1.72,.555)],.125),
 lock([(-.02,2.23,.18),(-.14,2.14,.44),(-.27,1.97,.52),(-.37,1.8,.48),(-.43,1.66,.4)],.125),
 lock([(.26,2.18,.17),(.36,2.07,.42),(.36,1.91,.5),(.3,1.78,.525)],.115),
 lock([(.36,2.1,.1),(.52,1.95,.27),(.55,1.76,.27),(.5,1.52,.27)],.105),
 lock([(-.32,2.12,.1),(-.5,1.97,.27),(-.55,1.76,.25),(-.51,1.5,.25)],.105),
 lock([(.04,2.18,-.02),(.12,2.36,-.02),(.05,2.5,.06),(-.1,2.53,.15)],.1),
 lock([(-.08,2.16,-.1),(-.16,2.32,-.16),(-.3,2.38,-.18),(-.44,2.33,-.14)],.09),
 lock([(.12,2.14,-.16),(.25,2.28,-.24),(.38,2.29,-.27),(.48,2.21,-.26)],.085)]
for i in range(7):
    a=(i-3)*.46;q,c=math.sin(a),math.cos(a);u=.06*(i%2);B.append(lock([(q*.44,1.9,-c*.44-.04),(q*.555,1.68,-c*.555-.03),(q*.56,1.48+u*.4,-c*.57-.03),(q*.63,1.32+u,-c*.68-.05)],.125))
for i in range(6):
    a=(i-2.5)*.6;q,c=math.sin(a),math.cos(a);B.append(lock([(q*.2,2.2,-c*.2-.05),(q*.42,2.1,-c*.42-.05),(q*.56,1.9,-c*.57-.05),(q*.64,1.72,-c*.68-.06)],.13))
hr=fuse(sh,'hair',.024,2,cut);hr=fuse([hr]+B,'hair',.0135,1)
part('hair',hr,HR,1500,'head')
# --- 얼굴
def onface(x,y,z,o=.0):
    dg=C.evaluated_depsgraph_get();h,l,n,_=hd.ray_cast(g(x,y,1.2),V((0,1,0)));p=l if h else g(x,y,z);return (x,y,-p.y+o)
E=[];W=[];BR=[];BLU=[]
for s in(-1,1):
    e=onface(s*.185,1.645,.44);E.append(ell((e[0],e[1],e[2]-.012),(.08,.122,.036),(-.06,s*.33,0),12));W.append(ell((e[0]-.026,e[1]+.045,e[2]+.018),(.026,.034,.012),(-.06,s*.33,0),10));W.append(ell((e[0]+.022,e[1]-.045,e[2]+.02),(.014,.016,.01),(0,s*.33,0),8))
    b=onface(s*.205,1.80,.42);BR.append(box((b[0],b[1],b[2]+.006),(.155,.04,.05),(0,s*.36,s*.16),.012))
    k=onface(s*.315,1.525,.36);BLU.append(ell((k[0],k[1],k[2]-.008),(.06,.034,.014),(0,s*.7,0),12))
part('eyes',join(E,'eyes'),DK,0,'head');part('shine',join(W,'shine'),WH,0,'head');part('brow',join(BR,'brow'),HR,0,'head');part('blush',join(BLU,'blush'),BL,0,'head')
m=onface(0,1.475,.42);part('mouth',tube([(-.055,m[1]+.012,m[2]-.002),(0,m[1]-.012,m[2]+.006),(.055,m[1]+.012,m[2]-.002)],[.011,.014,.011],res=4),MO,0,'head')
# --- 옷
tor=[(.02,.385),(.37,.385),(.385,.41),(.34,.49),(.29,.56),(.285,.62),(.315,.8),(.335,.95),(.31,1.08),(.235,1.18),(.15,1.225),(.02,1.23)]
rad=lambda y:next((a[0]+(b[0]-a[0])*(y-a[1])/max(1e-6,b[1]-a[1]) for a,b in zip(tor[1:],tor[2:]) if a[1]<=y<=b[1]),.3)
tu=fuse([lathe(tor,1,.84,wob=lambda a,i:(-.022*math.cos(a*8) if i in(1,2) else 0))]+[tube([(s*.17,1.1,0),(s*.3,1.13,0),(s*.44,1.107,0),(s*.6,1.105,0)],[.13,.15,.135,.15]) for s in(-1,1)],'tunic',.02,4)
part('tunic',tu,TU,820,'tunic')
part('hem',lathe([(.37,.368),(.403,.38),(.395,.425),(.36,.43)],1,.845,seg=26,wob=lambda a,i:-.022*math.cos(a*8)),TR,0,'hem')
part('cuff',join([tube([(s*.585,1.105,0),(s*.64,1.105,0)],[.166,.166]) for s in(-1,1)],'cuff'),TR,0,'arm')
part('collar',lathe([(.17,1.19),(.215,1.2),(.2,1.255),(.15,1.262)],1,.9,seg=22),TR,0,'chest')
part('belt',lathe([(.285,.545),(.318,.55),(.316,.625),(.285,.63)],1,.86,seg=28),LE,0,'hips')
part('buckle',join([box((0,.587,.283),(.135,.115,.045)),],'bk'),GO,0,'hips');part('buckle2',box((0,.587,.303),(.07,.052,.03),bev=.006),LE,0,'hips')
part('pouch',join([box((.27,.5,.13),(.13,.14,.09),(0,.95,0),.02),],'po'),LE,0,'hips');part('pouch2',box((.297,.545,.152),(.135,.06,.075),(0,.95,0),.012),BO,0,'hips')
# 가슴을 가로지르는 끈
def band(n=34,w=.036):
    bm=bmesh.new();R=[]
    for k in range(n):
        a=k/n*2*math.pi;y=.86+.215*math.sin(a);L=[]
        for dy,o in((-w,-.012),(-w,.02),(w,.02),(w,-.012)):
            yy=y+dy;dr=V((math.sin(a),-math.cos(a)*.86,0)).normalized();h,l,_,_=tu.ray_cast(V((0,0,yy)),dr);r=(l-V((0,0,yy))).length if h else rad(yy);r=min(r,rad(yy)*1.06);L.append(bm.verts.new(V((0,0,yy))+dr*(r+o)))
        R.append(L)
    for k in range(n):
        A,B_=R[k],R[(k+1)%n]
        for j in range(4):bm.faces.new((A[j],B_[j],B_[(j+1)%4],A[(j+1)%4]))
    bmesh.ops.recalc_face_normals(bm,faces=bm.faces);me=D.meshes.new('bd');bm.to_mesh(me);bm.free();return link(me,'band')
part('strap',band(),LE,0,'torso');z=rad(.93)*.86;part('badge',join([ell((0,.862,.312),(.062,.062,.026),seg=12)],'bg'),GO,0,'torso')
# --- 바지·장화·장갑
part('pants',fuse([ell((0,.47,0),(.27,.12,.22))]+[tube([(s*.14,.5,0),(s*.165,.38,0),(s*.17,.22,0)],[.15,.148,.13]) for s in(-1,1)],'pants',.018,3),PA,330,'legs')
part('boots',fuse([tube([(s*.171,.265,0),(s*.171,.18,0),(s*.171,.08,-.01)],[.15,.142,.13]) for s in(-1,1)]+[ell((s*.173,.095,.075),(.13,.1,.215)) for s in(-1,1)],'boots',.018,3,[box((0,-.07,0),(2,.18,2),bev=0)]),BO,420,'boots')
part('bcuff',join([lathe([(.12,.235),(.168,.237),(.172,.29),(.12,.295)],1,1,(s*.171,0),20) for s in(-1,1)],'bc'),LE,0,'shin')
part('sole',join([lathe([(.02,.0),(.142,.0),(.15,.018),(.146,.042),(.02,.044)],.95,1.62,(s*.173,.05),22) for s in(-1,1)],'so'),DK,0,'foot')
part('gloves',fuse([tube([(s*.63,1.106,0),(s*.7,1.106,0),(s*.78,1.1,0)],[.118,.1,.095]) for s in(-1,1)]+[ell((s*.845,1.085,0),(.115,.092,.105)) for s in(-1,1)]+[tube([(s*.79,1.1,.05),(s*.82,1.1,.13),(s*.87,1.09,.15)],[.045,.042,.034]) for s in(-1,1)],'gloves',.016,3),LE,360,'hand')
scf=fuse([lathe([(.2,1.17),(.3,1.2),(.31,1.27),(.21,1.31)],1,.95,seg=24)]+[tube([(s*.06+.12,1.24,-.22),(s*.1+.16,1.12,-.36),(s*.13+.18,.95,-.42),(s*.2+.2,.76-.05*s,-.5)],[.06,.075,.085,.06]) for s in(-1,1)],'SCARF',.018,4)
print('SCULPT',round(time.time()-t0),{k:len(v[0].data.polygons) for k,v in P.items()})
def srgb(h):
    c=[int(h[i:i+2],16)/255 for i in(1,3,5)];return [x/12.92 if x<=.04045 else ((x+.055)/1.055)**2.4 for x in c]
MT={}
for k,h in COL.items():
    m=D.materials.new(k);m.use_nodes=True;m.diffuse_color=(*srgb(h),1);MT[k]=m
def setmat(o,k):
    if o is None:return
    o.data.materials.clear();o.data.materials.append(MT[k])
    for p in o.data.polygons:p.material_index=0
smart=[];final=[]
for n,(o,mk,q,b) in P.items():
    setmat(o,mk);o['bone']=b;o['part']=n
    if q:
        s=o.copy();s.data=o.data.copy();C.collection.objects.link(s);s.name='S_'+n;tr=q*2;mod(s,'TRIANGULATE');mod(s,'DECIMATE',ratio=min(1,tr/len(s.data.polygons)));smart.append(s)
        r=o.copy();r.data=o.data.copy();C.collection.objects.link(r);r.name='R_'+n;act(r)
        ok=bpy.ops.object.quadriflow_remesh(target_faces=q,use_mesh_symmetry=False,use_preserve_sharp=False,use_preserve_boundary=False,smooth_normals=True,seed=1)
        # 원래 모양에 다시 붙이기
        m=r.modifiers.new('s','SHRINKWRAP');m.target=o;m.wrap_method='NEAREST_SURFACEPOINT';bpy.ops.object.modifier_apply(modifier='s')
        print(n,ok,len(o.data.polygons),'->',len(r.data.polygons),'quads',sum(len(p.vertices)==4 for p in r.data.polygons));setmat(r,mk);final.append(r)
    else:
        for pre,L in(('S_',smart),('R_',final)):
            r=o.copy();r.data=o.data.copy();C.collection.objects.link(r);r.name=pre+n
            if pre=='S_':mod(r,'TRIANGULATE')
            L.append(r)
    o.hide_render=True
for L in(smart,final):
    for o in L:
        for p in o.data.polygons:p.use_smooth=True
        a=o.data.attributes.new('part','INT','FACE');i=list(P).index(o['part'])
        for k in range(len(a.data)):a.data[k].value=i
        vg=o.vertex_groups.new(name='P_'+o['part']);vg.add(range(len(o.data.vertices)),1,'REPLACE')
setmat(scf,SC);mod(scf,'DECIMATE',ratio=.25)
for p in scf.data.polygons:p.use_smooth=True
S=join(smart,'SMART');F=join(final,'ME')
print('TRI smart',sum(len(p.vertices)-2 for p in S.data.polygons),'retopo quads',len(F.data.polygons),'tri',sum(len(p.vertices)-2 for p in F.data.polygons),round(time.time()-t0))
for o in(S,F):
    act(o);bpy.ops.object.mode_set(mode='EDIT');bpy.ops.mesh.select_all(action='SELECT');bpy.ops.uv.smart_project(angle_limit=math.radians(66),island_margin=.004,area_weight=.3,scale_to_bounds=False);bpy.ops.uv.pack_islands(margin=.004,rotate=True);bpy.ops.object.mode_set(mode='OBJECT')
json.dump({n:[v[1],v[3]] for n,v in P.items()},open('parts.json','w'))
bpy.ops.wm.save_as_mainfile(filepath='me.blend');print('DONE',round(time.time()-t0))
