PROPS=[]
def pr(p=None): e=emp((0,0,0),p); PROPS.append(e); return e
# chicle
CHI=mat("chicle","FF6FB5",.12,em=.12); CHI.node_tree.nodes["Principled BSDF"].inputs["Coat Weight"].default_value=.6
GOM=pr(); ell((0,0,0),(1,1,1),CHI,GOM,seg=56); ell((-.42,-.78,.46),(.13,.06,.17),HL,GOM,(-.4,0,-.4),18)
HIL=pr(); cyl((0,0,0),(1,0,0),.07,CHI,HIL)                  # hilo pegajoso, se estira en X
PEG=[]                                                       # manchas pegadas: 0 Bouncy, 1 Copito
for p_,L_ in((N,((-.25,-.52,1.12,.15),(.33,-.42,1.16,.12),(.05,-.90,.47,.10),(-.52,-.30,.55,.13),(.0,-.30,1.38,.14))),(CN,((.05,-.36,.56,.11),(-.30,-.22,.30,.09),(.24,-.20,.62,.09),(0,-.40,.25,.06)))):
    e=emp((0,0,0),p_); PEG.append(e)
    for x,y,z,r_ in L_: ell((x,y,z),(r_,r_*.6,r_*1.15),CHI,e,seg=18); ell((x+.02,y,z-r_*1.1),(r_*.35,r_*.3,r_*.7),CHI,e,seg=12)
# zanahoria, lupa y gorra de detective
NAR=mat("naranja","FF8A2B",.5); HJ=mat("hojaz","3FB04A",.6); CRE=mat("crema","FFC58A",.7)
def zanahoria(mord):
    e=pr(); bm=bmesh.new(); R0=[]
    for j in range(25):
        v=j/24; r_=.44*(1-(1-v)**2.2)**.55*(1-.0*v) if v<.9 else .44*(1-((v-.9)/.1)**2)**.5; r_=max(.01,r_*(1+.03*sin(v*40))); R0.append([bm.verts.new((r_*cos(a),r_*sin(a),1.75*v)) for a in [2*pi*i/40 for i in range(40)]])
    for A_1,B_1 in zip(R0,R0[1:]):
        for i in range(40): bm.faces.new((A_1[i],A_1[(i+1)%40],B_1[(i+1)%40],B_1[i]))
    bm.faces.new(R0[0][::-1]); bm.faces.new(R0[-1]); me=bpy.data.meshes.new("z"); bm.to_mesh(me); bm.free(); o=bpy.data.objects.new("z",me); sc.collection.objects.link(o); fin(o,NAR,None)
    if mord:
        me.materials.append(CRE)
        for l,r_ in(((.42,-.26,1.45),.24),((.52,-.12,1.12),.22),((.28,-.40,1.18),.17)):
            c_=ell(l,(r_,)*3,CRE,None,seg=24); q=o.modifiers.new("b","BOOLEAN"); q.operation="DIFFERENCE"; q.object=c_; q.solver="EXACT"; bpy.context.view_layer.update(); dg=bpy.context.evaluated_depsgraph_get(); m2=bpy.data.meshes.new_from_object(o.evaluated_get(dg)); o.modifiers.clear(); o.data=m2; bpy.data.objects.remove(c_)
    o.parent=e
    for a,x in((-.45,-.1),(0,0),(.45,.1),(.2,.02)): mechon([(x,0,1.70),(x+a*.25,.02,2.0),(x+a*.75,.03,2.35)],.11,HJ,e,.3)
    return e
ZA=zanahoria(False); ZB=zanahoria(True); MIG=[ell((0,0,-90),(.07,.06,.05),NAR,None,seg=10) for _ in range(16)]
LUP=pr(); bpy.ops.mesh.primitive_torus_add(location=(0,0,.36),rotation=(pi/2,0,0),major_radius=.27,minor_radius=.045); fin(bpy.context.object,mat("oro","FFC93C",.25),LUP); cyl((0,0,.10),(0,0,-.28),.05,mat("mango","8A4B2A",.5),LUP); ell((0,0,.36),(.25,.02,.25),mat("vidrio","D8F2FF",.05),LUP)
GOR=emp((0,.02,1.36),N); GT=mat("gorra","B5835A",.8); ell((0,0,-.04),(.50,.50,.30),GT,GOR,seg=36); ell((0,-.42,-.10),(.34,.26,.045),mat("gorra2","8F6140",.8),GOR,seg=28); ell((0,0,.26),(.07,.07,.05),mat("gorra2","8F6140",.8),GOR,seg=14)
# nubecita con cara y arcoiris
NUC=pr(); NUI=emp((0,0,0),NUC); NBM=mat("nubi","FFFFFF",.9,em=.12); NBG=mat("nubg","B9C6DA",.9,em=.05); NCU=[]
for m_ in(NBM,NBG): o=melt([ell(l,r_,m_) for l,r_ in(((0,0,0),(.62,.40,.42)),((-.52,0,-.08),(.40,.32,.32)),((.52,0,-.08),(.40,.32,.32)),((-.24,.02,.30),(.38,.32,.32)),((.26,.02,.26),(.34,.30,.30)))],m_,.035,6); o.parent=NUI; NCU.append(o)
NBO=bocon(NCU[0],NUI,.11,.14,-.10,.14); NOJ=[ojito(NUI,(s_*.20,-.33,.10),.105,s_*.18,mo,NBM,1.2) for s_ in(-1,1)]
for s_ in(-1,1): ell((s_*.40,-.29,-.07),(.075,.03,.05),RC,NUI,(0,0,s_*.4),16)
def nubecita(x,y,z,rz=0,boca=.1,feliz=1,ojos=1,ris=0,gris=0,sq=0,ry=0,s=1):
    NUC.location=(x,y,z); NUC.scale=(s,)*3; NUI.rotation_euler=(0,ry,rz); NUI.scale=(1+sq*.5,1,1-sq); NBO(boca,feliz); cierra(NOJ,ojos,ris); NCU[0].hide_render=gris>.5; NCU[1].hide_render=gris<=.5
ARC=pr()
for i,c_ in enumerate(("FF5A5A","FFA23C","FFE04A","5FD96B","4FB4FF","9B6BFF")): bpy.ops.mesh.primitive_torus_add(location=(0,0,0),rotation=(pi/2,0,0),major_radius=15.5-i*.85,minor_radius=.45,major_segments=96); fin(bpy.context.object,mat("arc"+c_,c_,.8,em=.35),ARC)
GOT+= [ell((0,0,-90),(.055,.045,.075),AGU,None,seg=10) for _ in range(30)]
# pelota de playa
PEL=pr(); o=ell((0,0,0),(.42,)*3,mat("p1","FF4F6D",.3),PEL,seg=48)
for c_ in("FFFFFF","3C8DF0","FFD23F"): o.data.materials.append(mat("p"+c_,c_,.3))
for f in o.data.polygons: q=f.center; f.material_index=int((math.atan2(q[1],q[0])+pi)/(pi/3))%6%4 if abs(q[2])<.93*(.42 if max(abs(v.co.z) for v in o.data.vertices)<.6 else 1) else 1
# arbol de primer plano para esconderse
ARL=pr(); cyl((0,0,0),(0,0,1.9),.24,TRN,ARL); 
for dx,dz,r_ in((0,2.9,1.05),(-.75,2.4,.72),(.75,2.45,.74)): ell((dx,.1*abs(dx),dz),(r_,)*3,mat("arbN","43B04E",.75) if dx else mat("arbN2","67CC57",.75),ARL,seg=28)

# arbusto grande
ARU=pr()
for x,y,z,r_ in((0,0,.55,.68),(-.66,.05,.40,.52),(.66,.05,.42,.54),(-.30,-.30,.34,.44),(.34,-.30,.32,.44),(0,.2,.72,.52)): ell((x,y,z),(r_,r_,r_*.88),mat("arbu","3DA24E",.7) if x<=0 else mat("arb2","55BB55",.7),ARU,seg=28)
for k_ in range(9): a=k_*2.4; ell((.66*cos(a),-.55+.10*sin(a*2)-.12*(k_%2),.30+.07*k_),(.055,)*3,mat("baya","FF5FA8",.4),ARU,seg=12)
# camita, manta y zzz
CAM=pr(); MDC=mat("cama","E8A25E",.6); box((0,.62,.62),(1.75,.14,1.25),MDC,CAM,.06); box((0,-.95,.30),(1.75,.12,.55),MDC,CAM,.05); box((0,-.15,.28),(1.60,1.50,.26),mat("colch","FFF6E8",.9),CAM,.08)
ell((0,.40,.62),(.62,.22,.34),mat("almo","FFFFFF",.9),CAM); MNT=mat("manta","5A8DEE",.85)
o=melt([ell((x,-.38,.46),(.50,.62,.26),MNT) for x in(-.40,0,.40)],MNT,.04,6); o.parent=CAM
for x,y,z in((-.5,-.72,.66),(.1,-.80,.68),(.55,-.62,.68),(-.15,-.55,.72)): ell((x,y,z),(.07,.05,.05),mat("lun2","FFE27A",.5,em=.4),CAM,seg=14)
MA2=pr(); o=melt([ell(l,r_,mat("manta2","FF9EC4",.85)) for l,r_ in(((0,0,.28),(.72,.42,.34)),((-.42,-.05,.16),(.42,.42,.24)),((.42,-.05,.16),(.42,.42,.24)))],mat("manta2","FF9EC4",.85),.04,6); o.parent=MA2
ZZZ=[]
for i in range(3):
    cu=bpy.data.curves.new("z","FONT"); cu.body="Z"; cu.extrude=.06; cu.bevel_depth=.02; cu.align_x="CENTER"; cu.font=bpy.data.fonts.load(os.path.abspath("../ab.ttf")); cu.materials.append(mat("zz","BFE3FF",.4,em=.7)); o=bpy.data.objects.new("z",cu); sc.collection.objects.link(o); o.rotation_euler=(pi/2,0,0); e=pr(); o.parent=e; ZZZ.append(e)
EST=[]                                                       # estrellas que se encienden al contarlas
def estre(r_):
    bm=bmesh.new(); V=[]
    for y in(-.12*r_,.12*r_): V.append([bm.verts.new(((r_ if k%2==0 else r_*.52)*sin(k*pi/5),y,(r_ if k%2==0 else r_*.52)*cos(k*pi/5))) for k in range(10)])
    bm.faces.new(V[0]); bm.faces.new(V[1][::-1])
    for k in range(10): bm.faces.new((V[0][k],V[1][k],V[1][(k+1)%10],V[0][(k+1)%10]))
    me=bpy.data.meshes.new("e"); bmesh.ops.recalc_face_normals(bm,faces=bm.faces); bm.to_mesh(me); bm.free(); o=bpy.data.objects.new("e",me); sc.collection.objects.link(o); q=o.modifiers.new("b","BEVEL"); q.width=.10*r_; q.segments=4; fin(o,mat("estG","FFD84A",.4,em=.9),None); return o
for i in range(3): e=pr(); estre(1.0).parent=e; EST.append(e)
