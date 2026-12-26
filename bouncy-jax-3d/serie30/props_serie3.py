# utileria de los capitulos 16 en adelante
ESC_=pr(); MES_=mat("escal","E0A45C",.6)
for s_ in(-1,1): cyl((s_*.30,0,0),(s_*.24,.0,2.3),.045,MES_,ESC_,seg=10)
for i in range(7): cyl((-.29+.007*i,0,.22+.32*i),(.29-.007*i,0,.22+.32*i),.036,MES_,ESC_,seg=10)
MTA=pr(); MN_=mat("mantaP","FF9EC4",.85); MN2=mat("mantaQ","FFFFFF",.85); NMT=18                        # manta que se hunde
me=bpy.data.meshes.new("mt"); me.from_pydata([(0,0,0)]*((NMT+1)**2),[],[(j*(NMT+1)+i,j*(NMT+1)+i+1,(j+1)*(NMT+1)+i+1,(j+1)*(NMT+1)+i) for j in range(NMT) for i in range(NMT)]); me.materials.append(MN_); me.materials.append(MN2)
for f in me.polygons: f.use_smooth=True; f.material_index=1 if ((f.index%NMT)//3+(f.index//NMT)//3)%2 else 0
MTO=bpy.data.objects.new("mt",me); sc.collection.objects.link(MTO); MTO.parent=MTA; q=MTO.modifiers.new("s","SOLIDIFY"); q.thickness=.05
def manta(x0,x1,y,z0,z1,h,an=1.0,on=0):                        # entre dos puntos; h: cuanto se hunde
    MTA.location=(0,0,0)
    for j in range(NMT+1):
        for i in range(NMT+1): u=i/NMT; v=j/NMT-.5; MTO.data.vertices[j*(NMT+1)+i].co=(x0+(x1-x0)*u,y+an*v*(.75+.25*sin(pi*u)),z0+(z1-z0)*u-h*(sin(pi*u)**1.2)*(1-1.2*v*v)-.16*abs(2*v)**2.5*.8+on*sin(u*9+v*3))
    MTO.data.update()
# mochila y cosas para el viaje
MOC=pr(); MOI=emp((0,0,0),MOC); MRJ=mat("mochR","FF5A5F",.6); MZ=mat("mochA","3C8DF0",.6)
q=box((0,0,.62),(1.15,.72,1.24),MRJ,MOI,.20); q=box((0,-.40,.42),(.80,.26,.56),MZ,MOI,.11); box((0,-.52,.60),(.60,.06,.05),AM,MOI,.02); box((0,0,1.225),(.90,.50,.04),mat("osc","3A2438",.9),MOI,0)
MOT=emp((0,.32,1.22),MOI); q=box((0,-.36,.06),(1.12,.80,.16),MZ,MOT,.07); box((0,-.74,-.10),(.20,.07,.34),AM,MOT,.03)
for s_ in(-1,1): mechon([(s_*.45,-.02,1.1),(s_*.72,.05,.95),(s_*.72,.05,.45),(s_*.50,0,.2)],.055,MZ,MOI,.9)
def mochila(x,y,z=0,tapa_=0,sq=0,rz=0,ry=0,s=1): MOC.location=(x,y,z); MOC.scale=(s,)*3; MOC.rotation_euler=(0,ry,rz); MOI.scale=(1+sq*.5,1+sq*.5,1-sq); MOT.rotation_euler=(-1.9*tapa_,0,0)
ALM=pr(); o=melt([ell((0,0,0),(.78,.30,.46),mat("almo","FFFFFF",.9))]+[ell((sx*.58,0,sz*.30),(.24,.18,.20),mat("almo","FFFFFF",.9)) for sx in(-1,1) for sz in(-1,1)],mat("almo","FFFFFF",.9),.035,6); o.parent=ALM
for x,z in((-.35,.12),(.1,-.12),(.42,.15),(-.1,.22),(-.45,-.18)): ell((x,-.275,z),(.06,.03,.06),mat("lun2","FFE27A",.5,em=.4),ALM,seg=12)
AGB=pr(); cyl((0,0,0),(0,0,.62),.17,mat("botA","59C7FF",.12,em=.12),AGB); ell((0,0,.62),(.17,.17,.12),mat("botA","59C7FF",.12,em=.12),AGB,seg=24); cyl((0,0,.70),(0,0,.86),.075,BLC,AGB); cyl((0,0,.25),(0,0,.45),.176,BLC,AGB)
MZA=[]                                                         # zanahorias chicas
for i in range(10): e=pr(); MZA.append(e); cyl((0,0,.0),(0,0,.52),.02,NAR,e,r2=.13,seg=16); ell((0,0,.52),(.13,.13,.07),NAR,e,seg=16); [mechon([(0,0,.55),(a*.08,.0,.68),(a*.2,0,.80)],.035,HJ,e,.3) for a in(-.6,0,.6)]
ROL=pr(); cyl((0,0,-.42),(0,0,.42),.10,mat("perg","F3DDA6",.9),ROL,seg=20); cyl((0,0,-.05),(0,0,.05),.108,ROJ,ROL,seg=20)
# puente musical sobre el rio
PUE=pr(); TAB=[]; COLT=("FF5A5A","FFA23C","FFE04A","5FD96B","4FB4FF","9B6BFF","FF7FC0"); TMT=[]
for i,c_ in enumerate(COLT): e=emp((-2.55+.85*i,0,.30),PUE); TAB.append(e); m_=mat("tab"+c_,c_,.45,em=.05); TMT.append(m_); box((0,0,0),(.74,1.7,.14),m_,e,.05); [ell((0,sy*.70,.08),(.05,.05,.03),BLC,e,seg=10) for sy in(-1,1)]
for y in(-.92,.92):
    for x in(-3.2,3.2): cyl((x,y,0),(x,y,1.30),.10,MES_,PUE); ell((x,y,1.34),(.14,.14,.14),ROJ,PUE,seg=16)
    P_=[(-3.2+6.4*i/16,y,1.12-.42*sin(pi*i/16)) for i in range(17)]
    for a,b_ in zip(P_,P_[1:]): cyl(a,b_,.035,mat("soga","E8C98A",.9),PUE,seg=8)
    if y>0: [cyl((-2.55+.85*i,y,.30),(-2.55+.85*i,y,1.12-.42*sin(pi*(.65+.85*i)/6.4)),.022,mat("soga","E8C98A",.9),PUE,seg=6) for i in range(7)]
RIO=pr(); box((0,3,.0),(5.9,26,.05),mat("arena2","F2D79B",.95),RIO,0); box((0,3,.02),(5.3,26,.05),mat("agrio","37B2F2",.10,em=.10),RIO,0)
RIZ=[]
for i in range(14): e=pr(); RIZ.append(e); ell((0,0,0),(.42,.05,.012),mat("espu","FFFFFF",.9,em=.2),e,seg=16)
def rio(t):
    RIO.location=(0,0,0)
    for i,q in enumerate(RIZ): u=(t*.10+i/14*2.0+.13*(i%3))%1; q.location=(-2.2+4.4*((i*5)%14)/13,8-12.0*u,.055); q.scale=(min(1,u*6)*min(1,(1-u)*6)+.001,1,1)
def puente(t,L):                                               # L: [(t0,tabla)] cada pisada hunde y enciende la tabla
    PUE.location=(0,0,0)
    for i,e in enumerate(TAB):
        g=max([math.exp(-3.5*(t-a))*(t>=a) for a,k in L if k==i]+[0]); e.location=(-2.55+.85*i,0,.30-.10*g); TMT[i].node_tree.nodes["Principled BSDF"].inputs["Emission Color"].default_value=lin(COLT[i]); TMT[i].node_tree.nodes["Principled BSDF"].inputs["Emission Strength"].default_value=.05+.9*g
# bosque de las risas: arboles con cara
ARC_=[]
for i in range(6):
    e=pr(); ti=mat("trB","A9744A",.85); o=melt([cyl((0,0,0),(0,0,2.5),.50,ti,r2=.42),ell((0,-.02,.05),(.68,.62,.22),ti)],ti,.05,6); o.parent=e; v0=mat(("copA","copB","copC")[i%3],("49B85A","74CF5B","35A070")[i%3],.75)
    for x,y,z,r_ in((0,0,3.15,1.0),(-.72,-.05,2.75,.66),(.72,-.05,2.78,.68),(0,-.35,2.72,.60)): ell((x,y,z),(r_,)*3,v0,e,seg=24)
    oj_=[ojito(e,(s_*.19,-.40,1.55),.135,s_*.25,mo,ti,1.2) for s_ in(-1,1)]; b0=emp((0,-.475,1.17),e); ell((0,0,0),(.20,.05,.13),mat("bocaT","5A2A1E",.7),b0,seg=24); ell((0,-.03,-.05),(.11,.035,.055),mat("lenT","FF7F8A",.6),b0,seg=16)
    for s_ in(-1,1): ell((s_*.34,-.36,1.28),(.085,.04,.06),RC,e,(0,0,s_*.7),14)
    e_=[emp((s_*.45,-.05,1.45),e) for s_ in(-1,1)]
    for s_,k in zip((-1,1),e_): mechon([(0,0,0),(s_*.35,-.05,.12),(s_*.62,-.08,.42)],.085,ti,k,.5); ell((s_*.64,-.08,.50),(.17,.13,.15),v0,k,seg=14)
    ARC_.append((e,oj_,b0,e_))
def arbolcara(t,i,x,y,ri=0,s=1,z=0):                           # ri: cuanto se rie
    e,oj_,b0,k=ARC_[i]; o=sin(t*2*pi*2.6+i); e.location=(x,y,z+.05*abs(o)*ri); e.rotation_euler=(0,.03*sin(t*1.5+i)+.06*o*ri,0); e.scale=(s,s,s*(1+.03*o*ri)); cierra(oj_,(ojo(t,i*.7) if ri<.5 else .12),.6*ri); b0.scale=(1+.35*ri,1,.22+1.05*ri*(.75+.25*o)); [setattr(q,"rotation_euler",(0,(1,-1)[j]*(.25-.9*ri+.15*o*ri),0)) for j,q in enumerate(k)]
