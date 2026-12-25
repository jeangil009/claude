# personajes y escenarios de "La estrellita perdida"
def bvh(o): return BVHTree.FromPolygons([v.co.copy() for v in o.data.vertices],[tuple(p.vertices) for p in o.data.polygons])
def bocon(o,p,W0,D0,z0,cur=.10,lengua=True,ms=None):      # boca pegada a la superficie; devuelve funcion(k,feliz)
    T_=bvh(o); Q=[]
    for m in (ms or (MO,TG)):
        me=bpy.data.meshes.new("p"); me.from_pydata([(0,0,0)]*(25*8),[],[(a*8+b,(a+1)*8+b,(a+1)*8+b+1,a*8+b+1) for a in range(24) for b in range(7)]); me.materials.append(m)
        for f in me.polygons: f.use_smooth=True
        q=bpy.data.objects.new("p",me); sc.collection.objects.link(q); q.parent=p; Q.append(q)
    def f(k,feliz=1.0):
        d0=D0*(.10+.9*k); w=W0*(1-.18*k); top=lambda u:z0+cur*feliz*W0*2.2*u*u; bot=lambda u:top(u)-d0*max(0,1-abs(u)**2.2)**.6
        for i,q in enumerate(Q):
            for a in range(25):
                u=(2*a/24-1)*(1,.6)[i]
                for b in range(8):
                    v=b/7; z=top(u)+(bot(u)-top(u))*v if i==0 else bot(u)+.5*d0*max(0,1-(u/.6)**2)**.5*(1-v)
                    l,n,_,_=T_.ray_cast(Vector((w*u,-5,z)),Vector((0,1,0))); q.data.vertices[a*8+b].co=(l+n*(.008,.013)[i]) if l else (0,0,z)
            q.data.update()
    f(.3); return f
def ojito(p,l,r,rz,mt,lp,alto=1.15):                     # reusa el ojo de Bouncy a otra escala
    e=emp(l,p); e.rotation_euler=(-.04,0,rz); k=r/OR; e.scale=(k,k,k*alto); g_=ell((0,0,0),(OR,)*3,mt,e,seg=40)
    ell((-.055,-.200,.085),(.044,.016,.048),HL,e,(-.4,0,-.3),14); ell((.055,-.212,-.065),(.022,.010,.024),HL,e,seg=12)
    a=emp((0,0,0),e); tapa(a,OR+.012,lp,.0); b=emp((0,0,0),e); tapa(b,OR+.008,lp,.0,False); return g_,a,b
def cierra(ps,k,feliz=0):
    for _,a,b in ps: a.rotation_euler=(-(.98*k-.12),0,0); b.rotation_euler=(1.15*k-.70*feliz,0,0)
def tinte(m,n,cols):
    q=m.copy(); q.name=n
    for x in q.node_tree.nodes:
        if x.type=="VALTORGB":
            for e,c in zip([e for e in x.color_ramp.elements],cols): 
                if c: e.color=lin(c)
    return q
# ---------- Copito ----------
BL=mat("blanco","FFF6EF",.6); BL.node_tree.nodes["Principled BSDF"].inputs["Subsurface Weight"].default_value=.15; RO=mat("rosita","FF9FB0",.6); RC=mat("rcach","FFB7BC",.7)
MOV=tinte(mo,"ojo2",[None,None,"5A2A9E","8E55E0","B98BFF","4A2380","4A2380"])
CR=emp((0,0,0)); CB=emp((0,0,.30),CR)
o=melt([ell((0,0,.22),(.30,.27,.30),BL),ell((0,0,.45),(.20,.19,.2),BL)],BL,.025,12); o.parent=CB; ell((0,-.225,.24),(.17,.07,.21),mat("panza","FFFFFF",.7),CB); ell((0,.29,.12),(.12,.12,.12),BL,CB)
CN=emp((0,-.01,.55),CB); chead=melt([ell((0,0,.34),(.42,.37,.37),BL),ell((.17,-.12,.20),(.22,.22,.17),BL),ell((-.17,-.12,.20),(.22,.22,.17),BL),ell((0,-.26,.22),(.14,.13,.11),BL)],BL,.022,16)
CBOCA=bocon(chead,CN,.115,.15,.155,.12); chead.parent=CN; ell((0,-.385,.275),(.042,.03,.03),RO,CN,seg=18)
COJ=[ojito(CN,(s*.165,-.245,.40),.128,s*.24,MOV,BL) for s in(-1,1)]
for s in(-1,1): ell((s*.29,-.225,.225),(.075,.03,.05),RC,CN,(0,0,s*.75),18)
COR=[]
for s in(-1,1):
    e=emp((s*.15,.02,.62),CN); COR.append(e); o=melt([ell((0,0,.30),(.105,.06,.36),BL),ell((0,0,.02),(.07,.055,.1),BL)],BL,.018,6); o.parent=e; ell((0,-.036,.31),(.06,.035,.27),RO,e,seg=24)
for a,x in((-.3,-.04),(.1,0),(.5,.05)): mechon([(x,-.1,.68),(x+a*.08,-.13,.78),(x+a*.22,-.17,.80)],.05,BL,CN)
CBR=[];CPI=[]
for s in(-1,1):
    e=emp((s*.19,-.04,.44),CB); CBR.append(e); o=melt([ell((0,0,0),(.075,.075,.075),BL),cyl((0,0,0),(0,0,-.2),.07,BL,r2=.065),ell((0,-.01,-.24),(.085,.08,.085),BL)],BL,.016,5); o.parent=e
    e=emp((s*.15,0,.06),CB); CPI.append(e); o=melt([cyl((0,0,0),(0,0,-.24),.10,BL),ell((0,-.09,-.29),(.115,.21,.085),BL)],BL,.018,6); o.parent=e; ell((0,-.27,-.29),(.05,.025,.04),RO,e,seg=14)
def copito(x,y=0,z=0,rz=0,boca=.1,feliz=1,ojos=1,cab=(0,0,0),orej=(0,0),br=((0,.3,0),(0,-.3,0)),sq=0,rx=0,ry=0,ris=0,pi_=(0,0)):
    CR.location=(x,y,z); CR.rotation_euler=(rx,ry,rz); CB.scale=(1+sq*.5,1+sq*.5,1-sq); CB.location=(0,0,.30*(1-sq*.7)); CN.rotation_euler=cab; CBOCA(boca,feliz); cierra(COJ,ojos,ris)
    for i,s in enumerate((-1,1)): COR[i].rotation_euler=(orej[i],s*.16,0); CBR[i].rotation_euler=br[i]; CPI[i].rotation_euler=(pi_[i],0,0)
# ---------- estrellita ----------
ES=mat("estre","FFC62E",.35,em=.32); ESL=mat("estre2","FFE27A",.5,em=.3); EM=mat("bocae","7A2A18",.6)
def estrella(R_=.42,r=.215,g_=.15,m=ES,vox=.02,it=14):
    os_=[ell((0,0,0),(r*1.05,g_*1.15,r*1.05),m)]
    for k in range(5): a=pi/2+k*2*pi/5; os_.append(cyl((0,0,0),(cos(a)*R_*.93,0,sin(a)*R_*.93),r*.80,m,r2=.06)); os_.append(ell((cos(a)*R_*.9,0,sin(a)*R_*.9),(.075,.075,.075),m))
    for o in os_: o.data.transform(__import__("mathutils").Matrix.Identity(4))
    return melt(os_,m,vox,it)
SR_=emp((0,0,0)); SB=emp((0,0,0),SR_); sb=estrella(); ECUER=bvh(sb); SBOCA=bocon(sb,SB,.085,.11,-.045,.14,ms=(EM,TG)); sb.parent=SB
SOJ=[ojito(SB,(s*.10,-.155,.045),.070,s*.16,mo,ES,1.25) for s in(-1,1)]
for s in(-1,1): ell((s*.185,-.150,-.035),(.036,.02,.024),mat("cachE","FF8A5A",.6,em=.3),SB,seg=14)
SL=bpy.data.lights.new("sl","POINT"); SL.energy=22; SL.color=(1,.82,.40); SL.shadow_soft_size=.35; slo=bpy.data.objects.new("sl",SL); sc.collection.objects.link(slo); slo.parent=SR_; slo.location=(0,-1.0,-.15)
LAG=[ell((0,0,0),(.022,.018,.030),mat("lagr","9BDCFF",.05,em=.35),SB,seg=12) for _ in range(2)]
def lucero(x,y,z,rz=0,ry=0,rx=0,boca=.1,feliz=1,ojos=1,s=1,sq=0,ris=0,llora=-1,luz=22):
    SR_.location=(x,y,z); SR_.scale=(s,)*3; SB.rotation_euler=(rx,ry,rz); SB.scale=(1+sq*.5,1,1-sq); SBOCA(boca,feliz); cierra(SOJ,ojos,ris); SL.energy=luz*.8
    for i,l in enumerate(LAG): u=(llora*.9+i*.5)%1; l.location=((-1)**i*(.12+.02*u),-.215+.02*u,-.02-.22*u) if llora>=0 else (0,0,0); l.scale=(1,)*3 if llora>=0 else (.01,)*3
# ---------- utileria ----------
ROJ=mat("rojo","F0433F",.3); AZ=mat("azul","3C8DF0",.3); AM=mat("amar","FFC93C",.35); MAD=mat("madera","C98A4B",.7); BLC=mat("blc","FFF8EA",.35); GR=mat("gris","B9C2D6",.35)
SUB=emp((0,0,0)); cyl((0,-.32,.36),(0,.32,.36),.10,AZ,SUB); 
for y in(-.26,.26): cyl((-.30,y,0),(0,y,.40),.05,AZ,SUB); cyl((.30,y,0),(0,y,.40),.05,AZ,SUB)
TAB=emp((0,0,.46),SUB); box((0,0,.03),(3.6,.55,.10),ROJ,TAB,.04)
for x in(-1.62,1.62): box((x,0,.09),(.36,.56,.05),AM,TAB,.02)
ARB=emp((0,0,0))
for x,y,z,r in((0,0,.45,.62),(-.6,.1,.32,.48),(.6,.1,.34,.5),(-.25,-.35,.28,.42),(.32,-.32,.26,.42),(0,.3,.62,.5)): ell((x,y,z),(r,r,r*.88),mat("arbu","3DA24E",.7) if x<=0 else mat("arb2","55BB55",.7),ARB,seg=24)
for k in range(9): a=k*2.4; ell((.62*cos(a),-.42+.12*sin(a*2)-.18*(k%2),.30+.07*k),(.055,)*3,mat("baya","FF5FA8",.4),ARB,seg=12)
HOJ=[ell((0,0,0),(.09,.035,.05),mat("arb2","55BB55",.7),None,seg=12) for _ in range(12)]
CO1=emp((0,0,0)); CO2=emp((0,0,0),CO1)      # cohete convertible, punta hacia +X
import bmesh
def torno(perf,m,p,seg=48):
    bm=bmesh.new(); R0=[[bm.verts.new((x,r*cos(a),r*sin(a))) for a in [2*pi*k/seg for k in range(seg)]] for x,r in perf]
    for A,B_ in zip(R0,R0[1:]):
        for k in range(seg): bm.faces.new((A[k],A[(k+1)%seg],B_[(k+1)%seg],B_[k]))
    me=bpy.data.meshes.new("t"); bm.normal_update(); bm.to_mesh(me); bm.free(); o=bpy.data.objects.new("t",me); sc.collection.objects.link(o); return fin(o,m,p)
def rc(x): return .92*max(0,1-(abs(x-.0)/2.45)**2.3)**.62
PF=[(-2.0+3.35*k/24,rc(-2.0+3.35*k/24)) for k in range(25)]; torno(PF,BLC,CO2); PN=[(1.35+1.08*k/14,rc(1.35+1.08*k/14)) for k in range(15)]; torno(PN,ROJ,CO2); torno([(1.28,rc(1.28)+.02),(1.33,rc(1.33)+.045),(1.38,rc(1.38)+.02)],AM,CO2); torno([(-2.45,.50),(-2.3,.56),(-2.0,.48),(-1.95,.2)],GR,CO2); ell((2.47,0,0),(.09,.09,.09),AM,CO2)
for x in(-.98,.62):
    bpy.ops.mesh.primitive_torus_add(location=(x,0,rc(x)-.06),major_radius=.50 if x>0 else .42,minor_radius=.085); fin(bpy.context.object,AM,CO2)
for a in(0,2.09,-2.09):
    e=emp((0,0,0),CO2); e.rotation_euler=(a,0,0); bm=bmesh.new(); P_=[(-1.05,.62),(-1.75,.45),(-2.55,1.35),(-2.15,1.42)]; f=bm.faces.new([bm.verts.new((x,0,z)) for x,z in P_]); me=bpy.data.meshes.new("al"); bm.to_mesh(me); bm.free(); o=bpy.data.objects.new("al",me); sc.collection.objects.link(o); q=o.modifiers.new("s","SOLIDIFY"); q.thickness=.14; q.offset=0; q=o.modifiers.new("b","BEVEL"); q.width=.05; q.segments=3; fin(o,ROJ,e)
for x in(-.2,): bpy.ops.mesh.primitive_torus_add(location=(x,-.88,.06),rotation=(pi/2,0,0),major_radius=.24,minor_radius=.05); fin(bpy.context.object,AM,CO2); ell((x,-.86,.06),(.22,.05,.22),mat("vid","6FCBFF",.08,em=.25),CO2)
heart((-1.35,-.80,0),.16,ROJ,CO2,(pi/2,0,0)); 
FUE=emp((-2.45,0,0),CO2); ell((-.55,0,0),(.75,.36,.36),mat("fu1","FF7A1F",.5,em=2.4),FUE); ell((-.40,0,0),(.52,.24,.24),mat("fu2","FFE05A",.5,em=3.6),FUE)
FL_=bpy.data.lights.new("fl","POINT"); FL_.energy=0; FL_.color=(1,.55,.2); FL_.shadow_soft_size=.4; q=bpy.data.objects.new("fl",FL_); sc.collection.objects.link(q); q.parent=CO2; q.location=(-3.2,-.3,0)
HUM=[ell((0,0,-50),(1,1,1),mat("humo","FFF4E6",.9,em=.10),None,seg=20) for _ in range(26)]
# ---------- colina de noche ----------
random.seed(5); COL=[]
ini=set(bpy.data.objects)
VC=mat("cesp","4FA35A",.85); VC2=mat("cesp2","3F8F63",.9); VC3=mat("cesp3","35786A",.95)
box((0,14,-.25),(80,46,.5),VC,bev=0)
for x,y,r in((-13,30,10),(4,36,13),(18,31,11)): ell((x,y,-2.5),(r,r*.7,r*.50),VC2,seg=40)
for x,y,r in((-24,46,14),(-4,50,17),(22,48,15)): ell((x,y,-3),(r,r*.6,r*.62),VC3,seg=40)
VLU=mat("vluz","FFD66B",.4,em=2.2)
for x,y,w,h,c,t_ in((-11.5,20,2.6,2.6,"E98A6A","5E3FB0"),(-8.4,22,2.4,3.4,"F2C46A","C9504C"),(8.8,21,2.5,3.2,"7DB9E0","4C5FC0"),(11.9,20,2.6,2.4,"E48CB0","5E3FB0")):
    box((x,y,h/2),(w,2.2,h),mat(c,c,.7),bev=.06); bpy.ops.mesh.primitive_cone_add(vertices=4,radius1=w*.92,radius2=.05,depth=1.3,location=(x,y,h+.6),rotation=(0,0,pi/4)); fin(bpy.context.object,mat(t_,t_,.6),None,False)
    for i in(-.5,.5):
        for j in range(int(h/1.2)): box((x+i*w*.5,y-1.12,.95+j*1.15),(.52,.08,.62),VLU,bev=.04)
VDC=mat("arbN","3B9A5C",.75); TRN=mat("tronN","8A5A3A",.85)
for x,y,s in((-6.6,5.5,1.35),(6.9,6,1.5),(-10,9,1.5),(10.4,9.5,1.4),(-4.6,14,1.2),(3.9,15,1.2)):
    cyl((x,y,0),(x,y,1.2*s),.17*s,TRN)
    for dx,dz,r in((0,1.85,.8),(-.5,1.45,.55),(.5,1.5,.56)): ell((x+dx*s,y,dz*s),(r*s,)*3,VDC if dx else mat("arbN2","52B268",.75),seg=24)
for i in range(70):
    x=random.uniform(-8,8); y=random.uniform(1.3,7); c=random.choice(("FF7FB8","FFD85A","FFFFFF","B58BFF")); cyl((x,y,0),(x,y,.20),.018,VDC,seg=6); ell((x,y,.24),(.085,.085,.05),mat("f"+c,c,.5),seg=10)
for i in range(120):
    x=random.uniform(-8,8); y=random.uniform(-2.2,5); 
    for d in(-.05,0,.05): cyl((x+d,y,-.02),(x+d*2.2,y,.13+random.random()*.05),.016,mat("arbN2","52B268",.75),r2=.002,seg=5)
def junta(os_):                                            # une lo que no se mueve: mucho mas rapido por cuadro
    os_=[o for o in os_ if o.type=="MESH" and o.parent is None]; dg=bpy.context.evaluated_depsgraph_get(); bm=bmesh.new(); mats=[]
    for o in os_:
        e=o.evaluated_get(dg); me=e.to_mesh(); me.transform(o.matrix_world); n0=len(bm.faces); bm.from_mesh(me); bm.faces.ensure_lookup_table(); m_=o.data.materials[0]
        if m_ not in mats: mats.append(m_)
        for f in bm.faces[n0:]: f.material_index=mats.index(m_)
        e.to_mesh_clear()
    me=bpy.data.meshes.new("junto"); bm.to_mesh(me); bm.free(); q=bpy.data.objects.new("junto",me); sc.collection.objects.link(q)
    for m_ in mats: me.materials.append(m_)
    for o in os_: bpy.data.objects.remove(o)
    return q
bpy.context.view_layer.update(); junta([o for o in bpy.data.objects if o not in ini])
# ---------- cielo ----------
MES=mat("estF","FFF3C4",.5,em=3.0)
def campo(n,fn,rmin,rmax,sd):
    rr=random.Random(sd); bm=bmesh.new()
    for _ in range(n):
        l=fn(rr); r=rr.uniform(rmin,rmax); t_=rr.random()
        c=[bm.verts.new((l[0]+(r if k%2==0 else r*.42)*sin(k*pi/5+t_*.4),l[1],l[2]+(r if k%2==0 else r*.42)*cos(k*pi/5+t_*.4))) for k in range(10)]; bm.faces.new(c)
    me=bpy.data.meshes.new("c"); bm.to_mesh(me); bm.free(); o=bpy.data.objects.new("c",me); sc.collection.objects.link(o); me.materials.append(MES); return o
campo(110,lambda r:(r.uniform(-48,48),62,r.uniform(9,42)),.10,.28,3)
LUN=mat("luna","FFEBB0",.8,em=.55); LUM=mat("lunaC","F2D48A",.8,em=.45)
def luna(l,r,cara=False):
    e=emp(l); e.scale=(r,)*3; b=ell((0,0,0),(1,1,1),LUN,e,seg=64)
    for x,z,q in((-.52,.55,.17),(.58,.50,.12),(-.70,-.10,.10),(.30,.78,.09),(.66,-.42,.15),(-.42,-.72,.12)): y=-math.sqrt(max(0,1-x*x-z*z)); ell((x*.99,y*.99,z*.99),(q,q*.35,q),LUM,e,rot=Vector((x,y,z)).to_track_quat('-Y','Z').to_euler(),seg=24)
    return e,b
L1,_=luna((13,58,25),4.2); COL=[o for o in bpy.data.objects if o not in ini]
# ---------- espacio (centro x=300) ----------
ini=set(bpy.data.objects); EX=300
campo(420,lambda r:(EX+r.uniform(-70,110),60,r.uniform(-34,46)),.09,.34,8)
LE,lb=luna((EX+9,16,4.2),4.6); lb2=lb; LBO=bocon(lb,LE,.26,.24,-.20,.10,ms=(EM,TG)); LOJ=[ojito(LE,(s*.29,-.90,.12),.135,s*.28,mo,LUN,1.2) for s in(-1,1)]
for s in(-1,1): ell((s*.52,-.82,-.12),(.11,.04,.075),mat("cachL","FFB48A",.7,em=.35),LE,rot=(0,0,s*.55),seg=20)
for l,r,c,an in(((EX-13,30,9),2.6,"FF8FB8",True),((EX+30,34,-6),3.4,"6FD0E8",False),((EX+48,30,10),2.2,"B58BFF",True),((EX-4,36,-9),1.7,"FFB45A",False)):
    e=emp(l); e.rotation_euler=(.35,.35,0); ell((0,0,0),(r,)*3,mat("pl"+c,c,.7,em=.18),e,seg=40)
    if an: bpy.ops.mesh.primitive_torus_add(location=(0,0,0),major_radius=r*1.55,minor_radius=r*.13); o=bpy.context.object; o.scale=(1,1,.25); fin(o,mat("anillo","FFE2A0",.6,em=.25),e)
FAM=[]                                                       # familia de estrellas
FX=EX+40
for x,z,s,c in((0,.4,2.3,0),(-2.6,-.5,1.6,1),(2.7,-.3,1.7,1),(-1.6,2.3,1.1,1),(1.9,2.5,1.15,1),(-4.3,1.4,1.0,1),(4.4,1.7,1.05,1)):
    e=emp((FX+x,4+abs(x)*.25,z)); b_=emp((0,0,0),e); o=bpy.data.objects.new("fs",sb.data); sc.collection.objects.link(o); o.parent=b_; e.scale=(s,)*3
    oj=[ojito(b_,(q*.10,-.155,.045),.070,q*.16,mo,ES,1.25) for q in(-1,1)]; T0=BVHTree
    bf=bocon(sb,b_,.085,.11,-.045,.14,ms=(EM,TG))
    for q in(-1,1): ell((q*.185,-.150,-.035),(.036,.02,.024),mat("cachE","FF8A5A",.6,em=.3),b_,seg=14)
    if c==0:
        for a in(-.5,0,.5): ell((a*.26,-.02,.50-.10*abs(a)),(.045,)*3,mat("coron","FF7FB8",.3,em=.4),b_,seg=14)   # coronita de mama
    FAM.append((e,b_,oj,bf,(FX+x,4+abs(x)*.25,z)))
ESP=[o for o in bpy.data.objects if o not in ini]
# nubes que se cruzan en el despegue
NUB=[]; NM=mat("nubN","F3EAFB",.95,em=.10)
for i in range(7):
    e=emp((0,0,-60)); NUB.append(e)
    for dx,dz,r in((0,.25,.8),(-.8,0,.6),(.8,.02,.62),(-1.4,-.12,.4),(1.4,-.1,.42)): ell((dx,0,dz),(r,r*.8,r*.85),NM,e,seg=22)
# ---------- mundo, luces, camara ----------
w=bpy.data.worlds.new("w"); sc.world=w; w.use_nodes=True; t=w.node_tree; bg=t.nodes["Background"]; tc=t.nodes.new("ShaderNodeTexCoord"); sp=t.nodes.new("ShaderNodeSeparateXYZ"); t.links.new(tc.outputs["Generated"],sp.inputs[0])
def rampa(ps):
    r=t.nodes.new("ShaderNodeValToRGB"); e=r.color_ramp.elements; e[0].position=ps[0][0]; e[0].color=lin(ps[0][1]); e[1].position=ps[-1][0]; e[1].color=lin(ps[-1][1])
    for p_,c in ps[1:-1]: q=e.new(p_); q.color=lin(c)
    return r
r1=rampa([(0,"FFB07A"),(.10,"F58FA0"),(.24,"9A6CC8"),(.45,"4B4BA8"),(.8,"2B2F7A")]); r2=rampa([(0,"1B1550"),(.35,"3B2380"),(.55,"5A2F9A"),(.75,"2C2272"),(1,"15124A")]); t.links.new(sp.outputs["Z"],r1.inputs[0])
ma=t.nodes.new("ShaderNodeMapRange"); ma.inputs[1].default_value=-.6; ma.inputs[2].default_value=.6; t.links.new(sp.outputs["Z"],ma.inputs[0]); t.links.new(ma.outputs[0],r2.inputs[0])
MX=t.nodes.new("ShaderNodeMix"); MX.data_type="RGBA"; t.links.new(r1.outputs[0],MX.inputs[6]); t.links.new(r2.outputs[0],MX.inputs[7]); t.links.new(MX.outputs[2],bg.inputs[0]); bg.inputs[1].default_value=.95
def sol(e,col,rot,ang): s=bpy.data.lights.new("s","SUN"); s.energy=e; s.angle=ang; s.color=col; o=bpy.data.objects.new("s",s); sc.collection.objects.link(o); o.rotation_euler=[math.radians(q) for q in rot]; return s
S1=sol(2.3,(1,.86,.72),(52,0,-32),.12); S2=sol(1.8,(.62,.68,1),(-58,0,25),.1); S3=sol(.6,(1,.7,.85),(70,0,50),.4)
c=bpy.data.cameras.new("c"); cam=bpy.data.objects.new("c",c); sc.collection.objects.link(cam); sc.camera=cam; c.lens=42; tgt=emp((0,0,1.5)); k=cam.constraints.new("TRACK_TO"); k.target=tgt; k.track_axis="TRACK_NEGATIVE_Z"; k.up_axis="UP_Y"; c.clip_end=400
sc.render.engine="CYCLES"; sc.cycles.device="CPU"; sc.cycles.use_denoising=True; sc.cycles.denoising_prefilter='FAST'; sc.cycles.denoising_quality='FAST'; sc.cycles.max_bounces=4; sc.cycles.diffuse_bounces=2; sc.cycles.use_adaptive_sampling=True; sc.cycles.adaptive_threshold=.06; sc.render.use_persistent_data=True; sc.view_settings.view_transform="Standard"; sc.render.image_settings.file_format="PNG"
# ---------- control de Bouncy ----------
def bouncy(x,y=0,z=0,rz=0,rx=0,ry=0,boca=.15,ojos=1,ris=0,mira=(0,0),cab=(0,0,0),br=((-.1,.25,0),(-.1,-.25,0)),co=((-.5,0,0),(-.5,0,0)),pie=(0,0),rod=(0,0),abre=.08,sq=0,cej=0,orej=0,cuerpo=(0,0,0),sin_piernas=False,ancho=1,p=None):
    R.parent=p; R.location=(x,y,z); R.rotation_euler=(rx,ry,rz); B.rotation_euler=cuerpo; B.scale=(1+sq*.45,1+sq*.45,1-sq); B.location=(0,0,.74*(1-sq*.6)); N.rotation_euler=cab; setmouth(boca,ancho); parpado(ojos,ris)
    for i,s in enumerate((-1,1)):
        OJO[i].rotation_euler=(mira[1],0,mira[0]); CEJ[i].location=(0,-.02*max(0,cej),.05*cej); CEJ[i].rotation_euler=(0,0,0); EAR[i].rotation_euler=(0,s*(1.22+orej),s*.30); BRA[i].rotation_euler=br[i]; ANT[i].rotation_euler=co[i]
        LEG[i].rotation_euler=(pie[i],-s*abre,0); ROD[i].rotation_euler=(rod[i],s*abre,0); LEG[i].scale=(.02,)*3 if sin_piernas else (1,)*3
def fondo(e):                           # 0 colina, 1 espacio
    MX.inputs[0].default_value=e; S1.energy=2.3+.5*e; S2.energy=1.8+.6*e
    for o in COL: o.hide_render=e>.98
    for o in ESP: o.hide_render=e<.5
