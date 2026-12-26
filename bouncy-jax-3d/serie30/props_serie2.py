# utileria de los capitulos 11 en adelante
from mathutils import Matrix
def papel(f,w,h,p,cur=.05):                                    # hoja de papel con imagen
    m=bpy.data.materials.new(f); m.use_nodes=True; nt=m.node_tree; b=nt.nodes["Principled BSDF"]; im=nt.nodes.new("ShaderNodeTexImage"); im.image=bpy.data.images.load(os.path.abspath(f)); nt.links.new(im.outputs[0],b.inputs["Base Color"]); nt.links.new(im.outputs[1],b.inputs["Alpha"]); nt.links.new(im.outputs[0],b.inputs["Emission Color"]); b.inputs["Emission Strength"].default_value=.28; b.inputs["Roughness"].default_value=.9
    n=24; me=bpy.data.meshes.new("pa"); me.from_pydata([(w*(i/n-.5),cur*cos((i/n-.5)*2*pi)*1.0,h*(j-.5)) for j in(0,1) for i in range(n+1)],[],[(i,i+1,n+2+i,n+1+i) for i in range(n)]); uv=me.uv_layers.new()
    for l in me.loops: v=l.vertex_index; uv.data[l.index].uv=((v%(n+1))/n,v//(n+1))
    for q in me.polygons: q.use_smooth=True
    me.materials.append(m); o=bpy.data.objects.new("pa",me); sc.collection.objects.link(o); o.parent=p; return o
MAR=pr(); papel("mapa_roto.png",2.0,1.4,MAR); MAE=pr(); papel("mapa.png",2.0,1.4,MAE); PED=pr(); papel("pedazo.png",.80,.417,PED,.02)
FRM=mat("fresa","F0324B",.35); FRS=[]                         # fresas
for _ in range(4):
    e=pr(); FRS.append(e); bm=bmesh.new(); R0=[]
    for j in range(17):
        v=j/16; r_=max(.002,.30*(sin(pi*v**.72)**.75)*(1.0-.12*v)); R0.append([bm.verts.new((r_*cos(a),r_*sin(a),.62*v)) for a in[2*pi*i/28 for i in range(28)]])
    for A_1,B_1 in zip(R0,R0[1:]):
        for i in range(28): bm.faces.new((A_1[i],A_1[(i+1)%28],B_1[(i+1)%28],B_1[i]))
    me=bpy.data.meshes.new("fr"); bm.to_mesh(me); bm.free(); o=bpy.data.objects.new("fr",me); sc.collection.objects.link(o); fin(o,FRM,e)
    for i in range(26): v=.16+.66*(i/26); a=i*2.4; r_=.30*(sin(pi*v**.72)**.75)*(1.0-.12*v); ell((r_*cos(a),r_*sin(a),.62*v),(.017,.017,.026),AM,e,seg=6)
    for i in range(6): a=i*pi/3; mechon([(0,0,.60),(.13*cos(a),.13*sin(a),.64),(.25*cos(a),.25*sin(a),.56)],.055,HJ,e,.2)
    mechon([(0,0,.60),(.01,0,.70),(.05,0,.78)],.03,HJ,e,.6)
PST=pr()                                                       # manojo de pasto
for i in range(22): a=i*2.4; k=.03+.10*(i%5)/5; mechon([(k*cos(a)*.4,k*sin(a)*.4,-.18),(k*cos(a),k*sin(a),.18),(2.6*k*cos(a),2.6*k*sin(a),.42+.05*(i%3))],.026,HJ,PST,.1)
ell((0,0,-.02),(.075,.075,.05),ROJ,PST,seg=16)
CASA=pr(); PRC=mat("parC","FFD98A",.75); q=box((0,.9,1.65),(4.3,1.8,3.3),PRC,CASA,.0)       # casa con puerta por donde se cabe apenas
hu=melt([box((0,0,.70),(1.5,2.4,1.5),PRC,None,.0),cyl((0,-1.2,1.40),(0,1.2,1.40),.75,PRC)],PRC,.05,0)
for v in hu.data.vertices: v.co=hu.matrix_world@v.co
hu.matrix_world=Matrix.Identity(4); bpy.context.view_layer.update(); m_=q.modifiers.new("b","BOOLEAN"); m_.operation="DIFFERENCE"; m_.object=hu; m_.solver="EXACT"; hu.hide_render=True; hu.parent=CASA
MRC=mat("marco","B5653A",.6)
for a in range(13): t_=pi*a/12; u_=pi*(a+1)/12; (cyl((.80*cos(t_),-.02,1.40+.80*sin(t_)),(.80*cos(u_),-.02,1.40+.80*sin(u_)),.075,MRC,CASA,seg=12) if a<12 else None)
for s_ in(-1,1): cyl((s_*.80,-.02,0),(s_*.80,-.02,1.42),.075,MRC,CASA,seg=12); box((s_*1.48,-.03,1.75),(.62,.08,.75),VLU,CASA,.05); box((s_*1.48,-.06,1.75),(.07,.08,.75),MRC,CASA,.01); box((s_*1.48,-.06,1.75),(.62,.08,.07),MRC,CASA,.01)
bpy.ops.mesh.primitive_cone_add(vertices=4,radius1=3.4,radius2=.3,depth=1.7,location=(0,.9,4.1),rotation=(0,0,pi/4)); fin(bpy.context.object,mat("tejR","C9504C",.6),CASA,False)
box((0,1.6,1.5),(4,.1,3),mat("osc","3A2438",.9),CASA,0)
# arbol con puerta secreta
ARP=pr(); TR2=mat("tron2","9A6540",.85); 
bm=bmesh.new(); R0=[]
for j in range(21):
    v=j/20; z=5.2*v; r_=1.05+.75*(1-v)**5+.25*v**3
    R0.append([bm.verts.new((r_*(1+.045*cos(7*a)+.10*(1-v)**6*cos(5*a+1))*cos(a),r_*(1+.045*cos(7*a)+.10*(1-v)**6*cos(5*a+1))*sin(a),z-.05)) for a in[2*pi*i/70 for i in range(70)]])
for A_1,B_1 in zip(R0,R0[1:]):
    for i in range(70): bm.faces.new((A_1[i],A_1[(i+1)%70],B_1[(i+1)%70],B_1[i]))
me=bpy.data.meshes.new("tr"); bm.to_mesh(me); bm.free(); o=bpy.data.objects.new("tr",me); sc.collection.objects.link(o); fin(o,TR2,ARP)
for x,y,z,r_ in((0,0,5.6,1.9),(-1.7,.1,5.0,1.35),(1.7,.1,5.1,1.4),(-.8,-.6,4.7,1.1),(.9,-.6,4.8,1.1)): ell((x,y,z),(r_,)*3,mat("arbN","43B04E",.75) if x else mat("arbN2","67CC57",.75),ARP,seg=32)
def arco(w,h,y,g,m,p):                                         # lamina con forma de puerta redonda
    bm=bmesh.new(); L_=[(-w,0),(w,0)]+[(w*cos(a),h+w*sin(a)) for a in[pi*i/20 for i in range(21)]]; F=bm.faces.new([bm.verts.new((x,y,z)) for x,z in L_]); ex=bmesh.ops.extrude_face_region(bm,geom=[F]); bmesh.ops.translate(bm,verts=[v for v in ex["geom"] if isinstance(v,bmesh.types.BMVert)],vec=(0,g,0)); bmesh.ops.recalc_face_normals(bm,faces=bm.faces); me=bpy.data.meshes.new("ar"); bm.to_mesh(me); bm.free(); o=bpy.data.objects.new("ar",me); sc.collection.objects.link(o); return fin(o,m,p)
arco(.72,1.12,-1.50,.5,mat("mar2","6B4028",.8),ARP).data.polygons[0].use_smooth=False; LZP=mat("luzp","FFD98A",.9,em=1.6); arco(.60,1.10,-1.52,.3,LZP,ARP)
PTA=emp((-.60,-1.56,0),ARP); o=arco(.60,1.10,0,.08,mat("ptaM","C98A4B",.6),PTA); o.location=(.60,-.04,0)
for x in(-.3,0,.3): box((.60+x,-.055,.80),(.018,.02,1.5),mat("mar2","6B4028",.8),PTA,0)
ell((1.03,-.11,.82),(.06,.06,.06),AM,PTA,seg=16)
for z in(.35,1.25): box((.28,-.06,z),(.5,.03,.09),mat("hie","8C93A8",.4),PTA,.01)
def puerta(a): PTA.rotation_euler=(0,0,-1.95*a)
# interior del arbol
INT=pr(); MI=mat("intM","A5703F",.9); MI2=mat("intM2","8A5930",.9); PIS=mat("pisM","C79A63",.9)
bm=bmesh.new(); R0=[]
for j in range(25):
    v=j/24; r_=6.2*(1-.75*v**2.2); R0.append([bm.verts.new((r_*(1+.035*cos(17*a+v*2)+.02*cos(29*a))*cos(a),r_*(1+.035*cos(17*a+v*2)+.02*cos(29*a))*sin(a)*.75,8.5*v-.05)) for a in[2*pi*i/160 for i in range(160)]])
for A_1,B_1 in zip(R0,R0[1:]):
    for i in range(160): 
        if sin(2*pi*(i+.5)/160)>-.80: bm.faces.new((A_1[i],B_1[i],B_1[(i+1)%160],A_1[(i+1)%160]))
me=bpy.data.meshes.new("in"); bm.to_mesh(me); bm.free(); o=bpy.data.objects.new("in",me); sc.collection.objects.link(o); fin(o,MI,INT); o.visible_shadow=False
for i in range(8): r_=9.5-i*1.12; q=cyl((0,0,-.05+.004*i),(0,0,.010+.006*i),r_,PIS if i%2 else mat("pisM2","B98A55",.9),INT,seg=80); q.visible_shadow=False
HON=mat("hongo","FF8FC0",.5,em=.55); HO2=mat("hongo2","6FE3D2",.5,em=.55)
for i,(x,y,s_) in enumerate(((-4.4,2.0,1.1),(-3.7,2.5,.7),(-3.2,2.9,.9),(3.6,2.7,1.0),(4.3,2.1,.75),(2.9,3.0,.65),(-1.2,3.6,.55),(1.1,3.7,.7))): cyl((x,y,0),(x,y,.55*s_),.09*s_,mat("blc2","FFF3E0",.8),INT); ell((x,y,.58*s_),(.36*s_,.36*s_,.24*s_),(HON,HO2)[i%2],INT,seg=24); [ell((x+.2*s_*cos(k*1.3+3.6),y-.24*s_,.62*s_+.06*s_*sin(k*2)),(.05*s_,.04*s_,.05*s_),mat("blc2","FFF3E0",.8),INT,seg=10) for k in range(3)]
for x,a in((-5.0,.25),(-2.4,-.10),(2.2,.12),(5.1,-.25)): mechon([(x,3.6,0),(x+a,3.4,2.0),(x+a*3,2.9,4.2),(x+a*7,2.2,6.2)],.24,MI2,INT,.7)
LUI=bpy.data.lights.new("li","POINT"); LUI.energy=0; LUI.shadow_soft_size=1.2; LUI.color=(1,.80,.55); q=bpy.data.objects.new("li",LUI); sc.collection.objects.link(q); q.location=(0,-3.2,4.2)
def dentro(k,l=1):                                             # k: adentro; l: cuanta luz hay
    for o in COL: o.hide_render=k
    bg.inputs[1].default_value=.95 if not k else .30+.30*l; S1.energy=2.3 if not k else .35+.75*l; S2.energy=1.8 if not k else .3+.3*l; LUI.energy=0 if not k else 60+420*l; INT.location=(0,0,0) if k else (0,0,-80); 
    if k: SO.location=(0,0,-90)
# cofre
COF=pr(); MCF=mat("cofre","B5653A",.6); box((0,0,.36),(1.30,.86,.72),MCF,COF,.05); box((0,0,.70),(1.14,.70,.06),mat("osc","3A2438",.9),COF,0)
TAP=emp((0,.43,.72),COF); bm=bmesh.new(); L_=[(-.43*cos(a),.36*sin(a)) for a in[pi*i/16 for i in range(17)]]; V=[[bm.verts.new((x,-.43+y,z)) for y,z in L_] for x in(-.66,.66)]
for i in range(16): bm.faces.new((V[0][i],V[1][i],V[1][i+1],V[0][i+1]))
bm.faces.new(V[0]); bm.faces.new(V[1][::-1]); bm.faces.new((V[0][0],V[0][-1],V[1][-1],V[1][0])); bmesh.ops.recalc_face_normals(bm,faces=bm.faces); me=bpy.data.meshes.new("ta"); bm.to_mesh(me); bm.free(); o=bpy.data.objects.new("ta",me); sc.collection.objects.link(o); fin(o,MCF,TAP)
for x in(-.45,.45): box((x,-.44,.36),(.14,.04,.74),AM,COF,.01); [cyl((x-.07,-.43-.45*cos(pi*i/12),.37*sin(pi*i/12)),(x+.07,-.43-.45*cos(pi*i/12),.37*sin(pi*i/12)),.05,AM,TAP,seg=10) for i in range(13)]
box((0,-.47,.62),(.24,.07,.26),AM,COF,.03); ell((0,-.51,.62),(.04,.02,.055),mat("osc","3A2438",.9),COF,seg=12)
# pajarito, nido y techos
PJ=pr(); PJI=emp((0,0,.30),PJ); AZP=mat("pajA","4FA8FF",.6); o=melt([ell((0,0,0),(.27,.25,.27),AZP),ell((0,-.02,.27),(.23,.21,.21),AZP)],AZP,.02,8); PJO=[]
o.parent=PJI; ell((0,-.13,-.02),(.19,.15,.20),mat("pajP","FFF3E0",.7),PJI,seg=24); PJO=[ojito(PJI,(s_*.095,-.14,.32),.075,s_*.25,mo,AZP) for s_ in(-1,1)]
PIC=[]; 
for s_ in(1,-1): e=emp((0,-.20,.245),PJI); PIC.append(e); cyl((0,0,0),(0,-.14,-.012*s_),.058,mat("pico","FFB02E",.5),e,r2=.008,seg=16).scale=(1,1,1)
for a in(-.3,.1,.45): mechon([(0,0,.45),(a*.12,.02,.55),(a*.35,.05,.62)],.035,mat("pajB","2F7FE0",.6),PJI,.1)
PAL=[]
for s_ in(-1,1): e=emp((s_*.23,.02,.08),PJI); PAL.append(e); ell((s_*.05,.02,-.10),(.06,.13,.17),mat("pajB","2F7FE0",.6),e,(0,-s_*.15,0),20); ell((s_*.10,-.18,.18),(.035,.015,.025),RC,PJI,seg=10)
ell((0,.28,-.10),(.07,.18,.05),mat("pajB","2F7FE0",.6),PJI,(-.5,0,0),16)
def pajarito(t,x,y,z,rz=0,boca=0,ale=0,s=1,cab=0): PJ.location=(x,y,z); PJ.scale=(s,)*3; PJI.rotation_euler=(0,.05*sin(t*3)+cab,rz); cierra(PJO,ojo(t,.9)); PIC[0].rotation_euler=(-.5*boca,0,0); PIC[1].rotation_euler=(.6*boca,0,0); [setattr(PAL[i],"rotation_euler",(0,(1,-1)[i]*(.1+ale*(1.0+.7*sin(t*32))),0)) for i in(0,1)]
NIA=pr(); 
for i in range(46): a=i*2.4; rr=.42+.05*((i*7)%5)/5; z=.03*(i%7); cyl((rr*cos(a),rr*sin(a),z),(rr*cos(a+.8),rr*sin(a+.8),z+.04*((i*3)%4)-.04),.032,mat("paja"+str(i%2),("E3B65A","C9954A")[i%2],.9),NIA,seg=6)
ell((0,0,.0),(.40,.40,.10),mat("paja1","C9954A",.9),NIA,seg=24)
RAM=pr(); mechon([(0,.5,-.35),(-.6,.25,-.12),(-1.2,0,-.05),(-2.2,-.1,.10)],.13,TRN,RAM,.35)
TEC=pr()                                                       # techo nuevo: hojas y ramitas
for i in range(16): a=2*pi*i/16; ell((.40*cos(a),.40*sin(a),.17),(.34,.15,.028),(HJ,mat("arb2","55BB55",.7),mat("hojL","9BDD5A",.7))[i%3],TEC,(0,.62,a),16)
for i in range(9): a=2*pi*i/9+.2; ell((.16*cos(a),.16*sin(a),.38),(.27,.12,.026),(mat("hojL","9BDD5A",.7),HJ)[i%2],TEC,(0,.42,a),16)
for s_ in(-1,1): cyl((s_*.40,0,-.62),(s_*.40,0,.20),.035,TRN,TEC,seg=8)
ell((0,0,.50),(.07,.07,.07),mat("fFF7FB8","FF7FB8",.5),TEC,seg=16); [ell((.11*cos(a),.11*sin(a),.50),(.075,.075,.04),mat("fFF7FB8","FF7FB8",.5),TEC,seg=12) for a in[2*pi*i/6 for i in range(6)]]; ell((0,-.02,.53),(.055,.055,.055),AM,TEC,seg=12)
PIE=pr(); ell((0,0,.28),(.62,.45,.42),mat("piedra","A9B0C0",.9),PIE,seg=28); ell((.42,.05,.16),(.34,.30,.24),mat("piedra","A9B0C0",.9),PIE,seg=24)
def flota(t,l,rz=0,s=1,m=None): m=m or MAR; m.location=(l[0],l[1],l[2]+.03*sin(t*2.2)); m.rotation_euler=(-.05+.02*sin(t*1.7),.03*sin(t*1.9),rz); m.scale=(max(.001,s),)*3
PLU=pr(); ell((0,0,.34),(.10,.018,.30),mat("pluma","FFFFFF",.8),PLU,seg=20); ell((0,-.012,.40),(.05,.018,.17),mat("pluma2","FF9EC4",.8),PLU,seg=16); cyl((0,0,-.18),(0,0,.5),.012,mat("canon","E8C98A",.6),PLU,seg=8)
BA=lambda a,f=-.35:((f,a,0),(f,-a,0))                         # brazos de Copito o Chispa abiertos a los lados
def gira(t,a,b): u=ss(t,a,b); return 2*pi*u
def brinco(t,a,h,l): u=lo((t-a)/l); return 4*h*u*(1-u)
