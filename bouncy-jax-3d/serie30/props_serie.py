# ---------- huevo misterioso ----------
HU=pr(); HUI=emp((0,0,0),HU); HC=mat("cascara","FFF1D6",.35,em=.03); HCI=mat("cascIn","FFE3EC",.7); HK=mat("grieta","5A3B63",.8)
def hr(v): return .62*max(0,1-(2*v-1)**2)**.5*(1.13-.30*v)            # perfil: v de 0 (base) a 1 (punta)
HZ=1.62; HV=.56; NS=60; zig=lambda i:.045*(1 if (i//3)%2 else -1)     # borde en zigzag
def hp(v,a,k=1.0): return (k*hr(v)*cos(a),k*hr(v)*sin(a),HZ*v)
def media(arriba):
    bm=bmesh.new(); R0=[]
    for j in range(19):
        f=j/18; V=[]
        for i in range(NS): z=zig(i); v=(HV+z)+(1-.0008-(HV+z))*f if arriba else (.0008)+(HV+z-.0008)*f; V.append(bm.verts.new(hp(v,2*pi*i/NS)))
        R0.append(V)
    for A1,B1 in zip(R0,R0[1:]):
        for i in range(NS): bm.faces.new((A1[i],A1[(i+1)%NS],B1[(i+1)%NS],B1[i]))
    bm.faces.new(R0[-1] if arriba else R0[0][::-1]); me=bpy.data.meshes.new("h"); bm.to_mesh(me); bm.free(); o=bpy.data.objects.new("h",me); sc.collection.objects.link(o); me.materials.append(HC); me.materials.append(HCI)
    q=o.modifiers.new("s","SOLIDIFY"); q.thickness=.035; q.offset=-1; q.material_offset=1; q.material_offset_rim=1
    for f in me.polygons: f.use_smooth=True
    return o
def entera():
    bm=bmesh.new(); R0=[[bm.verts.new(hp(.0008+.9984*j/40,2*pi*i/NS)) for i in range(NS)] for j in range(41)]
    for A1,B1 in zip(R0,R0[1:]):
        for i in range(NS): bm.faces.new((A1[i],A1[(i+1)%NS],B1[(i+1)%NS],B1[i]))
    me=bpy.data.meshes.new("h"); bm.to_mesh(me); bm.free(); o=bpy.data.objects.new("h",me); sc.collection.objects.link(o); return fin(o,HC,HUI)
HEN=entera(); HMI=[]
HA=emp((0,0,0),HUI); HB_=emp((0,0,0),HUI); q=media(True); q.parent=HA; HMI.append(q); q=media(False); q.parent=HB_; HMI.append(q); HMA=[]
for v,a,r_,c_ in((.80,-1.2,.13,"FF7FB0"),(.70,-2.15,.10,"FFC93C"),(.88,-2.0,.07,"4FC9C0"),(.33,-1.75,.17,"4FC9C0"),(.38,-.80,.13,"FFC93C"),(.20,-1.15,.11,"FF7FB0"),(.40,-2.75,.12,"FF7FB0"),(.18,-2.35,.10,"9B7BFF"),(.72,-.35,.11,"9B7BFF"),(.36,.1,.13,"4FC9C0"),(.74,.7,.13,"FF7FB0"),(.34,1.2,.16,"FFC93C"),(.40,2.3,.15,"9B7BFF"),(.76,2.0,.13,"4FC9C0"),(.20,.6,.10,"FF7FB0")):
    p=Vector(hp(v,a)); n=(Vector(hp(v,a))-Vector((0,0,HZ*.47))).normalized(); e=1e-3; du=(Vector(hp(v+e,a))-p); dv=(Vector(hp(v,a+e))-p); n=dv.cross(du).normalized(); n=-n if n.dot(p-Vector((0,0,HZ*.47)))<0 else n
    m_=mat("man"+c_,c_,.35,em=.06); HMA.append(m_); ell(tuple(p-n*.010),(r_,r_*1.1,.030),m_,HA if v>HV else HB_,n.to_track_quat('Z','Y').to_euler(),24)
GRI=[]                                                       # tres grietas que crecen
for pts in(((.60,-1.45),(.64,-1.60),(.61,-1.72),(.67,-1.86),(.64,-1.98)),((.60,-1.45),(.55,-1.32),(.60,-1.20),(.55,-1.06),(.59,-.92)),((.64,-1.60),(.71,-1.55),(.75,-1.66),(.82,-1.58),(.86,-1.66))):
    S=[]
    for (v0,a0),(v1,a1) in zip(pts,pts[1:]): S.append(cyl(hp(v0,a0,1.004),hp(v1,a1,1.004),.016,HK,HUI,seg=8))
    GRI.append(S)
HL_=bpy.data.lights.new("hl","POINT"); HL_.energy=0; HL_.shadow_soft_size=.5; q=bpy.data.objects.new("hl",HL_); sc.collection.objects.link(q); q.parent=HU; q.location=(0,-1.3,.9)
HCN=HC.node_tree.nodes["Principled BSDF"]
def huevo(x,y=0,z=0,rx=0,ry=0,rz=0,sq=0,s=1,brillo=0,color="FFE27A",grieta=0,abre=0,vuela=0,tin=0):
    HCN.inputs["Base Color"].default_value=tuple(a+(b-a)*tin for a,b in zip(lin("FFF1D6"),lin(color)))
    HU.location=(x,y,z); HU.scale=(s,)*3; HUI.rotation_euler=(rx,ry,rz); HUI.scale=(1+sq*.5,1+sq*.5,1-sq); HL_.energy=90*brillo; HL_.color=lin(color)[:3]
    HCN.inputs["Emission Color"].default_value=lin(color); HCN.inputs["Emission Strength"].default_value=.03+.55*brillo
    HEN.hide_render=abre>.02
    for o in HMI: o.hide_render=abre<=.02
    n=0
    for S in GRI:
        for o in S: o.hide_render=not(grieta*12>n) or abre>.02; n+=1
    HA.location=(.55*abre+1.6*vuela,.0,.35*abre+2.2*vuela-1.0*vuela*vuela); HA.rotation_euler=(0,.7*abre+3*vuela,0)
# ---------- Chispa, el dragoncito ----------
VD=mat("dragon","4CCB8F",.5); VD.node_tree.nodes["Principled BSDF"].inputs["Subsurface Weight"].default_value=.10; VP=mat("dpanza","FFF0B8",.65); NRJ=mat("dpuas","FF9A3D",.5); LIL=mat("dalas","B79BFF",.55); CDR=mat("dcach","FF9FA8",.7)
OJD=tinte(mo,"ojo3",[None,None,"8A4A10","E08A1E","FFD25A","5A2F0A","5A2F0A"])
DR=pr(); DB=emp((0,0,.26),DR)
o=melt([ell((0,0,.22),(.31,.28,.31),VD),ell((0,.02,.46),(.20,.19,.2),VD),ell((0,.24,.10),(.20,.22,.15),VD)],VD,.025,12); o.parent=DB
for i in range(4): ell((0,-.205-.045*(1-abs(i-1.4)/2),.06+.105*i),(.185-.018*abs(i-1.2),.075,.066),VP,DB,seg=28)
DT=emp((0,.30,.10),DB); o=melt([ell((0,.10+.13*i,.02+.05*i*i*.5),(.13-.022*i,.13,.12-.02*i),VD) for i in range(5)],VD,.02,8); o.parent=DT; heart((0,.74,.52),.15,NRJ,DT,(pi/2,0,0))
DN=emp((0,-.01,.57),DB); dh=melt([ell((0,0,.34),(.43,.38,.37),VD),ell((.17,-.12,.20),(.21,.21,.17),VD),ell((-.17,-.12,.20),(.21,.21,.17),VD),ell((0,-.31,.20),(.20,.17,.13),VD)],VD,.022,16)
DBO=bocon(dh,DN,.135,.17,.135,.12); dh.parent=DN; DOJ=[ojito(DN,(s*.175,-.245,.42),.135,s*.24,OJD,VD) for s in(-1,1)]
for s in(-1,1): ell((s*.065,-.470,.255),(.020,.012,.026),mat("nari","2E8F66",.6),DN,seg=12); ell((s*.30,-.225,.215),(.075,.03,.05),CDR,DN,(0,0,s*.75),18)
for s in(-1,1): o=melt([ell((s*.17,.02,.70),(.060,.055,.09),NRJ),ell((s*.195,.02,.80),(.042,.04,.08),NRJ)],NRJ,.014,5); o.parent=DN
for y,z,r_ in((-.12,.72,.075),(.06,.755,.09),(.24,.68,.085),(.36,.52,.07)): ell((0,y,z),(.030,r_,r_*1.15),NRJ,DN,seg=18)
for y,z,r_ in((.205,.42,.075),(.29,.26,.07)): ell((0,y,z),(.028,r_,r_*1.1),NRJ,DB,seg=16)
DE=[]                                                        # orejitas de aleta
for s in(-1,1): e=emp((s*.38,.03,.44),DN); DE.append(e); ell((s*.11,0,.03),(.15,.03,.10),VD,e,(0,-s*.45,0),20); ell((s*.115,-.022,.03),(.10,.022,.065),LIL,e,(0,-s*.45,0),18)
DAL=[]
for s in(-1,1):                                              # alas
    e=emp((s*.14,.22,.46),DB); DAL.append(e); bm=bmesh.new(); P_=[(0,0),(.16,.24),(.40,.40),(.47,.20),(.40,.13),(.36,-.02),(.26,.02),(.17,-.10),(.10,-.05)]; f=bm.faces.new([bm.verts.new((s*x,0,z)) for x,z in P_]); me=bpy.data.meshes.new("al"); bm.to_mesh(me); bm.free(); o=bpy.data.objects.new("al",me); sc.collection.objects.link(o); q=o.modifiers.new("s","SOLIDIFY"); q.thickness=.035; q.offset=0; q=o.modifiers.new("b","BEVEL"); q.width=.014; q.segments=3; fin(o,LIL,e,False); cyl((0,0,0),(s*.16,0,.24),.028,VD,e); cyl((s*.16,0,.24),(s*.40,0,.40),.024,VD,e); ell((s*.40,0,.40),(.035,)*3,VD,e,seg=12)
DBR=[];DPI=[]
for s in(-1,1):
    e=emp((s*.20,-.05,.44),DB); DBR.append(e); o=melt([ell((0,0,0),(.075,.075,.075),VD),cyl((0,0,0),(0,0,-.17),.068,VD,r2=.062),ell((0,-.01,-.21),(.080,.078,.078),VD)],VD,.016,5); o.parent=e
    e=emp((s*.16,0,.05),DB); DPI.append(e); o=melt([cyl((0,0,0),(0,0,-.20),.11,VD),ell((0,-.08,-.25),(.125,.19,.085),VD)],VD,.018,6); o.parent=e
    for k in(-1,0,1): ell((k*.065,-.255,-.265),(.028,.03,.028),VP,e,seg=12)
def chispa(x,y=0,z=0,rz=0,boca=.1,feliz=1,ojos=1,cab=(0,0,0),orej=(0,0),br=((0,.3,0),(0,-.3,0)),sq=0,rx=0,ry=0,ris=0,pi_=(0,0),alas=.2,col=0,s=1):
    DR.location=(x,y,z); DR.scale=(s,)*3; DR.rotation_euler=(rx,ry,rz); DB.scale=(1+sq*.5,1+sq*.5,1-sq); DB.location=(0,0,.31*(1-sq*.7)); DN.rotation_euler=cab; DBO(boca,feliz); cierra(DOJ,ojos,ris); DT.rotation_euler=(.1,0,col)
    for i,k in enumerate((-1,1)): DE[i].rotation_euler=(0,k*orej[i],0); DAL[i].rotation_euler=(0,-k*(alas-.2),k*.45); DBR[i].rotation_euler=br[i]; DPI[i].rotation_euler=(pi_[i],0,0)
# burbujas del estornudo
BUM=mat("burb","DFF6FF",.03,em=.05); BUM.node_tree.nodes["Principled BSDF"].inputs["Alpha"].default_value=.32
BUR=[]
for i in range(14): e=pr(); ell((0,0,0),(1,1,1),BUM,e,seg=32); ell((-.42,-.78,.46),(.15,.07,.19),HL,e,(-.4,0,-.4),14); BUR.append(e)

def rueda(x,y=0,th=0,z=0,**k):                               # huevo rodando de punta a punta: x es su centro; devuelve la altura del centro
    h=((.62*sin(th))**2+(.81*cos(th))**2)**.5; huevo(x-.80*sin(th),y,z+h-.80*cos(th),ry=th,**k); return z+h
# tambor, notas y lago
TAM=pr(); cyl((0,0,0),(0,0,.44),.40,mat("tamR","F2455C",.45),TAM); cyl((0,0,.43),(0,0,.50),.43,mat("tamB","FFF6E6",.6),TAM); cyl((0,0,0),(0,0,.06),.43,mat("tamA","FFC93C",.5),TAM)
for i in range(10): a=i*pi/5; cyl((.41*cos(a),.41*sin(a),.06),(.41*cos(a+pi/10),.41*sin(a+pi/10),.43),.018,mat("tamA","FFC93C",.5),TAM,seg=8)
NOTA=[]
for i,c_ in enumerate(("FF6FA8","FFC93C","6C7BFF","3FCFA8","FF8A3D","B06CFF")):
    e=pr(); NOTA.append(e); m_=mat("nota"+c_,c_,.4,em=.25); ell((0,0,0),(.15,.07,.11),m_,e,(0,-.4,0),20); cyl((.13,0,.03),(.13,0,.52),.028,m_,e); ell((.23,0,.44),(.13,.04,.05),m_,e,(0,.6,0),16)
LAGO=pr(); ell((0,0,0),(3.6,1.55,.035),mat("agua1","3FB4F2",.08,em=.10),LAGO,seg=64); ell((0,0,-.004),(3.85,1.75,.030),mat("arena","F6DFA4",.9),LAGO,seg=64)
OND=[]
for i in range(3):
    e=pr(); OND.append(e); bpy.ops.mesh.primitive_torus_add(location=(0,0,0),major_radius=1,minor_radius=.045,major_segments=48,minor_segments=8); o=fin(bpy.context.object,mat("onda","E9FAFF",.2,em=.3),None); o.parent=e; o.scale=(1,.45,.35)
NEN=[]
for x_,y_ in((-2.2,-.5),(1.9,.7),(2.5,-.4)): e=pr(); NEN.append((e,x_,y_)); ell((0,0,.03),(.34,.22,.02),mat("nenuf","4FBF5C",.6),e,seg=24); ell((.05,0,.10),(.10,.08,.08),mat("nenF","FF8FC0",.5),e,seg=16)
# huella gigante, sombra que vuela y patita verde
HUEL=[]; AR1=mat("arena2","F2D79B",.95); AR2=mat("arenaH","A9783F",.95)
for k in range(4):
    e=pr(); HUEL.append(e); ell((0,0,0),(2.05,1.55,.020),AR1,e,seg=48); ell((0,-.28,.012),(.82,.62,.022),AR2,e,seg=40)
    for x_,y_,r_ in((-.80,.42,.55),(0,.68,0),(.80,.42,-.55)): ell((x_,y_,.012),(.27,.42,.022),AR2,e,(0,0,-r_ if False else r_),28); cyl((x_-.30*sin(r_)*1.3,y_+.42*cos(r_),.016),(x_-.62*sin(r_)*1.1,y_+.78*cos(r_),.016),.10,AR2,e,r2=.01,seg=10)
SMB=bpy.data.materials.new("sombra"); SMB.use_nodes=True; q=SMB.node_tree.nodes["Principled BSDF"]; q.inputs["Base Color"].default_value=(.02,.05,.10,1); q.inputs["Roughness"].default_value=1; q.inputs["Alpha"].default_value=.55
SOM=pr(); 
def _pl(pts):
    me=bpy.data.meshes.new("so"); me.from_pydata([(x,y,0) for x,y in pts],[],[tuple(range(len(pts)))]); me.materials.append(SMB); o=bpy.data.objects.new("so",me); sc.collection.objects.link(o); o.parent=SOM; o.visible_shadow=False; return o
_pt=[(-3.1,.10),(-2.7,.34),(-2.2,.28),(-1.2,.42),(-.9,1.0),(-.5,2.6),(.2,1.9),(.75,2.3),(.9,1.4),(1.35,1.2),(1.0,.5),(2.2,.22),(3.3,.42),(3.0,0),(3.3,-.42),(2.2,-.22),(1.0,-.5),(1.35,-1.2),(.9,-1.4),(.75,-2.3),(.2,-1.9),(-.5,-2.6),(-.9,-1.0),(-1.2,-.42),(-2.2,-.28),(-2.7,-.34)]
_pl(_pt)
def sombra(x,y,s=1,al=1): SOM.location=(x,y,.045); SOM.scale=(s,s*(.75+.25*al),1)
PATA=pr(); ell((0,.03,0),(.24,.06,.20),mat("hueco","2B1B3A",.9),PATA,seg=28); PATB=emp((0,-.02,-.02),PATA); o=melt([cyl((0,0,0),(0,-.26,.24),.10,VD),ell((0,-.30,.36),(.165,.11,.15),VD)]+[ell((k*.12,-.31,.50-.03*abs(k)),(.062,.062,.085),VD) for k in(-1,0,1)],VD,.016,6); o.parent=PATB
ell((0,-.40,.35),(.085,.03,.075),VP,PATB,seg=20)
for k in(-1,0,1): ell((k*.12,-.365,.51-.03*abs(k)),(.034,.02,.042),VP,PATB,seg=12)
def patita(t,x,y,z,k=1,sal=0): 
    PATA.location=(x,y,z); PATA.scale=(1.15*k+.001,)*3; PATB.scale=(1,1,max(.02,k)); PATB.rotation_euler=(0,.42*sin(t*8)*sal,0)
NIDO=pr()
for i in range(22): a=i*2.4; rr=.62+.10*((i*7)%5)/5; cyl((rr*cos(a),rr*sin(a)*.9,.05+.05*(i%4)),(rr*cos(a+.9),rr*sin(a+.9)*.9,.09+.05*((i*3)%4)),.045,mat("paja"+str(i%2),("E3B65A","C9954A")[i%2],.9),NIDO,seg=6)
