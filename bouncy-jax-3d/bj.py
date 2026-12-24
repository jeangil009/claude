import bpy,math,random,sys
from mathutils import Vector
sin,cos,pi=math.sin,math.cos,math.pi
bpy.ops.wm.read_factory_settings(use_empty=True); sc=bpy.context.scene; M={}
def lin(h): 
    r=[int(h[i:i+2],16)/255 for i in(0,2,4)]; return [(c/12.92 if c<=.04045 else ((c+.055)/1.055)**2.4) for c in r]+[1]
def mat(n,h,r=.5,sss=0,em=0):
    if n in M: return M[n]
    m=bpy.data.materials.new(n); m.use_nodes=True; b=m.node_tree.nodes["Principled BSDF"]; b.inputs["Base Color"].default_value=lin(h); b.inputs["Roughness"].default_value=r
    if em: b.inputs["Emission Color"].default_value=lin(h); b.inputs["Emission Strength"].default_value=em
    M[n]=m; return m
def spots(n,sc_,thr):
    m=mat(n,"FFC528",.45); t=m.node_tree; b=t.nodes["Principled BSDF"]
    co=t.nodes.new("ShaderNodeTexCoord"); v=t.nodes.new("ShaderNodeTexVoronoi"); v.inputs["Scale"].default_value=sc_; v.inputs["Randomness"].default_value=.75
    r=t.nodes.new("ShaderNodeValToRGB"); r.color_ramp.elements[0].position=thr; r.color_ramp.elements[0].color=lin("A4561F"); r.color_ramp.elements[1].position=thr+.025; r.color_ramp.elements[1].color=lin("FFC528")
    t.links.new(co.outputs["Object"],v.inputs["Vector"]); t.links.new(v.outputs["Distance"],r.inputs[0]); t.links.new(r.outputs[0],b.inputs["Base Color"]); return m
def fin(o,m,p=None,sm=True):
    o.data.materials.append(m)
    if sm:
        for f in o.data.polygons: f.use_smooth=True
    if p: o.parent=p
    return o
def ell(l,r,m,p=None,rot=(0,0,0),seg=40):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=seg,ring_count=seg//2,location=l,rotation=rot); o=bpy.context.object; o.scale=r
    bpy.ops.object.transform_apply(location=False,rotation=False,scale=True); return fin(o,m,p)
def cyl(a,b,r,m,p=None,r2=None,seg=24):
    a,b=Vector(a),Vector(b); d=b-a; bpy.ops.mesh.primitive_cone_add(vertices=seg,radius1=r,radius2=r if r2 is None else r2,depth=d.length,location=(a+b)/2,rotation=d.to_track_quat('Z','Y').to_euler()); o=bpy.context.object
    return fin(o,m,p)
def box(l,s,m,p=None,bev=.05,rot=(0,0,0)):
    bpy.ops.mesh.primitive_cube_add(size=1,location=l,rotation=rot); o=bpy.context.object; o.scale=s; bpy.ops.object.transform_apply(location=False,rotation=False,scale=True)
    if bev: x=o.modifiers.new("b","BEVEL"); x.width=bev; x.segments=4
    return fin(o,m,p,bev>.03)
def emp(l,p=None):
    o=bpy.data.objects.new("e",None); sc.collection.objects.link(o); o.location=l; o.parent=p; return o
def melt(os_,m,v=.035,it=14):
    bpy.ops.object.select_all(action='DESELECT'); 
    for o in os_: o.select_set(True)
    o=os_[0]; bpy.context.view_layer.objects.active=o; bpy.ops.object.join(); o.data.materials.clear(); bpy.ops.object.transform_apply(location=True,rotation=True,scale=True)
    a=o.modifiers.new("r","REMESH"); a.mode='VOXEL'; a.voxel_size=v; a.use_smooth_shade=True; c=o.modifiers.new("s","SMOOTH"); c.iterations=it; c.factor=.5
    bpy.ops.object.modifier_apply(modifier="r"); bpy.ops.object.modifier_apply(modifier="s"); o.data.materials.append(m)
    for f in o.data.polygons: f.use_smooth=True
    return o
def heart(l,s,m,p,rot):
    P=[(16*sin(a)**3/17,(13*cos(a)-5*cos(2*a)-2*cos(3*a)-cos(4*a))/17) for a in [i*2*pi/48 for i in range(48)]]
    c=bpy.data.curves.new("h","CURVE"); c.dimensions="2D"; c.fill_mode="BOTH"; c.extrude=.12; c.bevel_depth=.05; q=c.splines.new("POLY"); q.points.add(47); q.use_cyclic_u=True
    for i,(x,y) in enumerate(P): q.points[i].co=(x,y,0,1)
    o=bpy.data.objects.new("h",c); sc.collection.objects.link(o); c.materials.append(m); o.location=l; o.rotation_euler=rot; o.scale=(s,)*3; o.parent=p; return o
# ---------- Bouncy ----------
Y=mat("y","FFC528",.45); SB=spots("sb",2.9,.33); SH=spots("sh",2.2,.24); BR=mat("br","5B2E16",.5); CR=mat("cr","FFE9B0",.5); MZ=mat("mz","FFA63A",.45); PK=mat("pk","FF9AA8",.5); WH=mat("wh","FFFFFF",.15); BL=mat("bl","2C9BE6",.15); BK=mat("bk","0B0B14",.08); PU=mat("pu","7A3FD0",.35); PD=mat("pd","4B2391",.4); WP=mat("wp","FF5FA8",.35); RD=mat("rd","FF3D6E",.35); MO=mat("mo","7A1524",.5); TG=mat("tg","FF6F7F",.4); BU=mat("blu","FF9E6B",.6); HL=mat("hl","FFFFFF",.2,em=1.5)
R=emp((0,0,0)); B=emp((0,0,.62),R)      # raíz y cuerpo
torso=melt([ell((0,0,.72),(.50,.42,.60),Y),cyl((0,0,1.0),(0,-.02,1.95),.30,Y,r2=.19)],SB); torso.parent=B
ell((0,-.13,.66),(.36,.345,.46),CR,B)
tail=[emp((0,.38,.55),B)]; 
TP=[(0,0,0),(0,.13,.03),(0,.24,-.02),(0,.31,-.13),(0,.34,-.25)]
for a,b in zip(TP,TP[1:]): cyl(a,b,.045,Y,tail[0]); ell(b,(.046,)*3,Y,tail[0],seg=16)
ell((0,.355,-.36),(.085,.085,.14),BR,tail[0],(.15,0,0))
LEG=[]
for s in(-1,1):
    L=emp((s*.25,0,.5),B); LEG.append(L); cyl((0,0,0),(0,0,-.58),.155,SB,L)
    F=emp((0,0,-1.12),L)      # patín: suelo = 0
    cyl((0,.02,.36),(0,.02,.66),.215,PU,F); bpy.ops.mesh.primitive_torus_add(location=(0,.02,.66),major_radius=.205,minor_radius=.05); fin(bpy.context.object,PD,F)
    ell((0,-.12,.36),(.225,.38,.19),PU,F); box((0,-.1,.23),(.40,.74,.08),PD,F,.035)
    for y in(-.36,.16):
        for x in(-.16,.16): bpy.ops.mesh.primitive_cylinder_add(radius=.12,depth=.13,location=(x,y,.12),rotation=(0,pi/2,0)); w=bpy.context.object; q=w.modifiers.new("b","BEVEL"); q.width=.03; q.segments=3; fin(w,WP,F); ell((x*1.42,y,.12),(.03,.045,.045),WH,F,seg=16)
    for k in range(3): cyl((-.11,-.2-.0*k+.03*k,.53+.0+.05*k-.0),(.11,-.2+.03*k,.53+.05*k),.018,WH,F,seg=10)
    heart((s*.215,.02,.47),.085,RD,F,(pi/2,0,s*pi/2))
ARM=[]
for s in(-1,1):
    A=emp((s*.36,-.04,1.12),B); ARM.append(A); a=melt([cyl((0,0,0),(0,0,-.55),.12,Y,r2=.095),ell((0,0,0),(.125,.125,.125),Y)],SB,.025,6); a.parent=A
    ell((0,0,-.62),(.145,.13,.15),BR,A); ell((-s*.12,-.05,-.58),(.055,.055,.08),BR,A,seg=20)
N=emp((0,-.02,1.85),B); N.scale=(1.1,)*3
from mathutils.bvhtree import BVHTree
def dostonos():
    m=SH; t=m.node_tree; b=t.nodes["Principled BSDF"]; old=b.inputs["Base Color"].links[0].from_socket
    co=t.nodes.new("ShaderNodeTexCoord"); sp=t.nodes.new("ShaderNodeSeparateXYZ"); r=t.nodes.new("ShaderNodeMapRange"); r.inputs[1].default_value=-.50; r.inputs[2].default_value=-.62; mx=t.nodes.new("ShaderNodeMix"); mx.data_type="RGBA"
    ad=t.nodes.new("ShaderNodeMath"); ad.operation="MULTIPLY_ADD"; ad.inputs[1].default_value=.45
    t.links.new(co.outputs["Object"],sp.inputs[0]); t.links.new(sp.outputs["Z"],ad.inputs[0]); t.links.new(sp.outputs["Y"],ad.inputs[2]); r.inputs[1].default_value=-.27; r.inputs[2].default_value=-.33
    t.links.new(ad.outputs[0],r.inputs[0]); t.links.new(r.outputs[0],mx.inputs[0]); t.links.new(old,mx.inputs[6]); mx.inputs[7].default_value=lin("FFA63A"); t.links.new(mx.outputs[2],b.inputs["Base Color"])
dostonos()
head=melt([ell((0,.02,.66),(.66,.60,.62),Y),ell((0,-.30,.50),(.46,.48,.40),Y),ell((0,-.56,.35),(.41,.42,.30),Y)],SH,.03,16)
T=BVHTree.FromPolygons([v.co.copy() for v in head.data.vertices],[tuple(p.vertices) for p in head.data.polygons]); head.parent=N
def ray(o,d=(0,1,0)):
    l,n,_,_=T.ray_cast(Vector(o),Vector(d).normalized()); return l,n
def pega(o,d,r,m,roll=0,out=0):
    l,n=ray(o,d); q=n.to_track_quat('-Y','Z').to_euler(); e=emp(l+n*out,N); e.rotation_euler=q; return ell((0,0,0),r,m,e,(0,roll,0),24)
def parche(m,nu=28,nv=8):
    me=bpy.data.meshes.new("p"); me.from_pydata([(0,0,0)]*((nu+1)*(nv+1)),[],[(a*(nv+1)+b,(a+1)*(nv+1)+b,(a+1)*(nv+1)+b+1,a*(nv+1)+b+1) for a in range(nu) for b in range(nv)]); me.materials.append(m)
    for f in me.polygons: f.use_smooth=True
    o=bpy.data.objects.new("p",me); sc.collection.objects.link(o); o.parent=N; return o,nu,nv
P=[parche(MO),parche(TG),parche(WH)]
def setmouth(k):
    d0=.03+.21*k; top=lambda u:.345+.085*u*u; bot=lambda u:top(u)-d0*max(0,1-u*u)**.5
    def z(i,u,v):
        if i==0: return top(u)+(bot(u)-top(u))*v
        if i==1: h=.5*d0*max(0,1-(u/.58)**2)**.5; return bot(u)+h*(1-v)
        return top(u)-min(.055,.3*d0)*max(0,1-(u/.72)**4)*v
    for i,(o,nu,nv) in enumerate(P):
        for a in range(nu+1):
            u=(2*a/nu-1)*(1,.58,.72)[i]
            for b in range(nv+1):
                l,n=ray((.27*u,-3,z(i,u,b/nv))); o.data.vertices[a*(nv+1)+b].co=l+n*(.006,.012,.012)[i]
        o.data.update()
setmouth(.6)
EAR=[];EYE=[];LID=[]
for s in(-1,1):
    pega((s*.135,-3,.52),(0,1,0),(.042,.02,.05),BR); pega((s*2,-1.3,.42),(-s*1.6,1.0,0),(.12,.022,.085),BU)
    pega((s*.29,-3,1.13),(0,1,0),(.125,.03,.036),BR,-s*.12,.012)
    ear=emp((s*.56,.12,.86),N); ear.rotation_euler=(0,s*1.2,s*.45); ell((0,0,.30),(.20,.09,.36),Y,ear); ell((0,-.05,.30),(.125,.06,.26),PK,ear); EAR.append(ear)
    cyl((s*.22,.05,1.15),(s*.27,.05,1.52),.075,Y,N,r2=.06); ell((s*.275,.05,1.58),(.125,.125,.12),BR,N)
    l,n=ray((s*.29,-3,.84)); 
    e=emp(l+n*-.035,N); e.rotation_euler=(-.12,0,s*.40); EYE.append(e)
    ell((0,0,0),(.205,.105,.255),WH,e); ell((-s*.045,-.055,-.01),(.145,.066,.18),BL,e); ell((-s*.05,-.082,-.01),(.093,.05,.122),BK,e); ell((-s*.05+.04,-.122,.055),(.032,.016,.04),HL,e,seg=16); ell((-s*.05-.035,-.122,-.055),(.016,.012,.02),HL,e,seg=16)
    le=emp(l+n*.0,N); le.rotation_euler=(-.12,0,s*.40); LID.append(ell((0,-.01,-.02),(.18,.035,.028),BR,le,(0,s*.12,0),24))
for x,y,z,rx,ry in[(0,-.10,1.27,.5,0),(-.09,-.03,1.29,.3,-.5),(.09,-.03,1.29,.3,.5)]: ell((x,y,z),(.09,.1,.19),BR,N,(rx,ry,0),24)
for k in range(5):      # crin: cabeza y cuello
    a=.25+k*.36; ell((0,.02+.60*sin(a),.66+.62*cos(a)),(.075,.10,.16),BR,N,(-a-.2,0,0),20)
for k in range(6):
    z=1.82-k*.135; ell((0,.185+.10*(1.9-z)/.9,z),(.07,.085,.125),BR,B,(-.35,0,0),20)
# ---------- pueblo de juguete ----------
random.seed(7); G=mat("g","5DBB3F",.8); G2=mat("g2","78CC52",.8); 
box((0,20,-.25),(90,60,.5),G,bev=0); box((0,-1.1,-.02),(60,3.8,.08),mat("ac","E9DCC4",.8),bev=.02); box((0,-4.5,-.015),(60,3.0,.08),mat("calle","3A4357",.8),bev=0); box((0,1.0,.05),(60,.22,.2),mat("bord","F6F1E6",.7),bev=.04)
for i in range(-8,9): box((i*2.2,-4.2,.03),(1,.12,.02),WH,bev=0)
for x,y,r in[(-15,34,11),(3,42,15),(19,34,12)]: ell((x,y,-3),(r,r*.7,r*.62),G2,seg=48)
VD=mat("vd","4FB4E8",.15); 
def casa(x,y,w,h,c,t,n):
    c=mat(c,c,.7); box((x,y,h/2),(w,2.6,h),c,bev=.05); box((x,y,h+.1),(w+.35,2.9,.25),mat(t,t,.6),bev=.06)
    k=max(2,int(w/1.1))
    for i in range(k):
        for j in range(n):
            X=x-w/2+w*(i+.5)/k; Z=1.55+j*1.35 
            if Z<h-.5: box((X,y-1.31,Z),(.62,.1,.78),WH,bev=.03); box((X,y-1.36,Z),(.46,.08,.62),VD,bev=.01)
    box((x,y-1.32,.45),(.6,.1,.9),mat("pta","A3502E",.6),bev=.03)
casa(-6.6,9,3.0,4.6,"FF8A5C","7A3FD0",3); casa(-3.3,10,2.8,3.4,"FFD25A","E2574C",2); casa(3.6,10,2.9,4.9,"6CC5E9","F5F0E6",3); casa(6.9,9,3.0,3.5,"F78FB3","5B6FD8",2); casa(.2,12,3.2,2.9,"9ADBA5","E2574C",1)
HO=mat("ho","2E9E4A",.6); TR=mat("tr","A8703A",.8)
def palma(x,y,h):
    p=None
    for i in range(8):
        a=(x+.05*i*i*.35,y,h*i/8); cyl(a,(x+.05*(i+1)**2*.35,y,h*(i+1)/8+.03),.2-.012*i,TR,r2=.15-.01*i,seg=14)
    tx=x+.05*64*.35
    for k in range(8):
        an=k*pi/4+.2
        for j in range(5): d=.3+j*.38; ell((tx+cos(an)*d,y+sin(an)*d,h+.2+.18*j-.1*j*j),(.3,.2-.02*j,.06),HO,rot=(0,.25*j-.2,an),seg=16)
palma(-3.4,2.6,4.6); palma(3.0,3.0,5.0)
for x,y,s in[(-5.4,4,1),(5.2,4.4,1.1),(-1.9,6,.8),(2.2,6.3,.75)]:
    cyl((x,y,0),(x,y,1.1*s),.16*s,TR)
    for dx,dz,r in[(0,1.7,.75),(-.45,1.4,.5),(.45,1.45,.52)]: ell((x+dx*s,y,dz*s),(r*s,)*3,G2 if dx else mat("ar","3FA548",.7),seg=24)
FL=[mat(c,c,.5) for c in("FF5FA8","FFD23F","FFFFFF","A66BFF")]
for i in range(46):
    x=random.uniform(-5,5); y=random.uniform(1.4,4.6)
    c=random.choice(FL); cyl((x,y,0),(x,y,.22),.018,HO,seg=6); ell((x,y,.26),(.085,.085,.05),c,seg=12)
NU=mat("nu","FFFFFF",.9,em=.12); CL=[]
for x,y,z,s in[(-4.6,16,10.5,1.1),(4.2,18,12.3,1.3),(-1.2,24,15.6,1.2),(7.5,22,9.0,1)]:
    c=emp((x,y,z)); CL.append(c)
    for dx,dz,r in[(0,.25,.8),(-.8,0,.6),(.8,.02,.62),(-1.4,-.12,.4),(1.4,-.1,.42)]: ell((dx*s,0,dz*s),(r*s,r*s*.8,r*s*.85),NU,c,seg=24)
# números 3D
NUM=[]; fnt=bpy.data.fonts.load("ArchivoBlack-Regular.ttf")
for i,c in enumerate(("FF4F7B","28B4F0","FF8A1E")):
    t=bpy.data.curves.new("n","FONT"); t.body=str(i+1); t.font=fnt; t.size=1.5; t.extrude=.14; t.bevel_depth=.05; t.bevel_resolution=3; t.align_x="CENTER"; t.materials.append(mat(c,c,.3)); o=bpy.data.objects.new("n",t); sc.collection.objects.link(o); o.rotation_euler=(pi/2,0,0); NUM.append(o)
# luz, cielo, cámara
w=bpy.data.worlds.new("w"); sc.world=w; w.use_nodes=True; t=w.node_tree; bg=t.nodes["Background"]; tc=t.nodes.new("ShaderNodeTexCoord"); sp=t.nodes.new("ShaderNodeSeparateXYZ"); r=t.nodes.new("ShaderNodeValToRGB"); r.color_ramp.elements[0].position=.02; r.color_ramp.elements[0].color=lin("CDEBFA"); r.color_ramp.elements[1].position=.48; r.color_ramp.elements[1].color=lin("2391E6")
t.links.new(tc.outputs["Generated"],sp.inputs[0]); t.links.new(sp.outputs["Z"],r.inputs[0]); t.links.new(r.outputs[0],bg.inputs[0]); bg.inputs[1].default_value=.85
s=bpy.data.lights.new("s","SUN"); s.energy=3.6; s.angle=.12; s.color=(1,.93,.8); so=bpy.data.objects.new("s",s); sc.collection.objects.link(so); so.rotation_euler=(math.radians(48),0,math.radians(-34))
c=bpy.data.cameras.new("c"); cam=bpy.data.objects.new("c",c); sc.collection.objects.link(cam); sc.camera=cam; c.lens=40; tgt=emp((0,0,1.9)); k=cam.constraints.new("TRACK_TO"); k.target=tgt; k.track_axis="TRACK_NEGATIVE_Z"; k.up_axis="UP_Y"
sc.render.engine="CYCLES"; sc.cycles.device="CPU"; sc.cycles.use_denoising=True; sc.cycles.max_bounces=4; sc.cycles.diffuse_bounces=2; sc.cycles.glossy_bounces=2; sc.cycles.use_adaptive_sampling=True; sc.cycles.adaptive_threshold=.05; sc.render.use_persistent_data=True; sc.view_settings.view_transform="Standard"; sc.render.image_settings.file_format="PNG"
