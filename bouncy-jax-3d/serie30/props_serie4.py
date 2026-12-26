# utileria de los capitulos 21 en adelante: oso, mama dragona, estrellita, cueva, camino de estrellas, mar de nubes, isla y fiesta
N_=int(CAP[1:])
def oculta(k):                                                 # esconde el pueblo
    for o in COL: o.hide_render=k
if N_ in(21,22,23):
    RCM=mat("rocaC","7E78A8",.9); RC2=mat("rocaD","5E5890",.9)
    CEX=pr(); o=melt([ell((0,.6,1.0),(2.5,1.5,2.0),RCM),ell((-1.9,.8,.6),(1.5,1.2,1.3),RCM),ell((1.9,.8,.7),(1.6,1.2,1.4),RCM),ell((-.7,.7,2.3),(1.3,1.0,1.1),RCM),ell((.9,.8,2.2),(1.2,1.0,1.0),RCM)],RCM,.07,6); o.parent=CEX
    hu=melt([box((0,-.4,.55),(1.7,2.6,1.3),RC2,None,0),cyl((0,-1.7,1.15),(0,.9,1.15),.85,RC2)],RC2,.06,0); bpy.context.view_layer.update(); q=o.modifiers.new("b","BOOLEAN"); q.operation="DIFFERENCE"; q.object=hu; q.solver="EXACT"; hu.hide_render=True; hu.parent=CEX
    box((0,.75,.95),(2.3,.06,2.2),mat("negro","0E0A22",1),CEX,0)
    for x,y,s_ in((-2.6,-.9,.35),(-1.5,-1.1,.25),(1.5,-1.1,.28),(2.7,-.9,.38),(2.2,-1.25,.2)): ell((x,y,s_*.6),(s_,s_*.8,s_*.75),RC2,CEX,seg=20)
if N_ in(22,23):
    CUE=pr(); bm=bmesh.new(); R0=[]                            # interior
    for j in range(25):
        v=j/24; r_=6.4*(1-.62*v**2.4); R0.append([bm.verts.new((r_*(1+.07*sin(9*a+v*7)+.05*cos(17*a-v*11))*cos(a),r_*(1+.07*sin(9*a+v*7)+.05*cos(17*a-v*11))*sin(a)*.8,7.5*v-.05)) for a in[2*pi*i/140 for i in range(140)]])
    for A_1,B_1 in zip(R0,R0[1:]):
        for i in range(140):
            if sin(2*pi*(i+.5)/140)>-.80: bm.faces.new((A_1[i],B_1[i],B_1[(i+1)%140],A_1[(i+1)%140]))
    me=bpy.data.meshes.new("cu"); bm.to_mesh(me); bm.free(); o=bpy.data.objects.new("cu",me); sc.collection.objects.link(o); fin(o,mat("rocaI","6C62A6",.95),CUE); o.visible_shadow=False
    q=cyl((0,0,-.12),(0,0,.0),9,mat("sueloC","8078B0",.95),CUE,seg=80); q.visible_shadow=False
    for x,y,h,z in((-4.6,1.8,2.0,0),(4.7,1.6,2.3,0),(-3.4,3.2,1.2,0),(3.3,3.4,1.0,0)): cyl((x,y,z),(x,y,z+h),.45,mat("rocaD","5E5890",.9),CUE,r2=.05,seg=20)
    for x,y,h in((-3.6,1.5,1.6),(-2.2,3.0,1.2),(.4,3.4,1.5),(2.6,2.7,1.3),(3.9,1.2,1.7)): cyl((x,y,5.6),(x,y,5.6-h),.42,mat("rocaD","5E5890",.9),CUE,r2=.04,seg=20)
    CRI=[]                                                     # cristales de colores
    for i,(x,y,z,s_) in enumerate(((-4.2,1.2,0,1.0),(-3.3,2.5,0,.8),(-2.3,3.5,0,.95),(2.4,3.5,0,.9),(3.5,2.4,0,.85),(4.3,1.1,0,1.05),(-4.9,2.6,1.9,.8),(4.9,2.5,2.0,.8),(-.9,4.3,0,.7),(1.0,4.3,0,.7))):
        c_=("FF7FC0","6FE3FF","FFE06A","9BFF9E","B79BFF")[i%5]; m_=mat("cri"+c_,c_,.12,em=.1); (CRI.append((m_,c_)) if i<5 else None)
        for k,(dx,a,h) in enumerate(((0,0,1.0),(-.22,-.38,.68),(.22,.34,.75),(.05,.12,.5))): L_=.85*h*s_; cyl((x+dx*s_,y-.05*k,z),(x+dx*s_+L_*sin(a),y-.05*k,z+L_*cos(a)),.13*s_,m_,CUE,seg=6); cyl((x+dx*s_+L_*sin(a),y-.05*k,z+L_*cos(a)),(x+dx*s_+1.25*L_*sin(a),y-.05*k,z+1.25*L_*cos(a)),.13*s_,m_,CUE,r2=.005,seg=6)
    LUC=bpy.data.lights.new("lc","POINT"); LUC.energy=0; LUC.shadow_soft_size=1.4; LUC.color=(.86,.84,1); q=bpy.data.objects.new("lc",LUC); sc.collection.objects.link(q); q.location=(0,-3.4,4.0)
    def cueva(l,c=1):                                          # l: luz general; c: brillo de los cristales
        oculta(True); SO.location=(0,0,-90); [setattr(q,"location",(0,0,-90)) for q in NUB]; CUE.location=(0,0,0); bg.inputs[1].default_value=.10+.45*l; S1.energy=.10+.9*l; S2.energy=.15+.4*l; LUC.energy=25+470*l
        for m_,c_ in CRI: n=m_.node_tree.nodes["Principled BSDF"]; n.inputs["Emission Color"].default_value=lin(c_); n.inputs["Emission Strength"].default_value=.03+.75*c
    OJS=pr(); [ell((s_*.27,0,0),(.17,.06,.20),mat("ojosO","FFE98A",.5,em=1.6),OJS,seg=24) for s_ in(-1,1)]; [ell((s_*.27,-.05,0),(.055,.03,.13),mat("negro","0E0A22",1),OJS,seg=16) for s_ in(-1,1)]
if N_ in(23,24,30):
    OSM=mat("osoM","A8703F",.75); OSP=mat("osoP","F0D2A0",.75); OSN=mat("osoN","4A2A1C",.35); OS=pr(); OSB=emp((0,0,0),OS)
    o=melt([ell((0,0,1.0),(.86,.74,.92),OSM),ell((0,.02,1.62),(.58,.52,.45),OSM),ell((-.42,-.10,.18),(.34,.44,.24),OSM),ell((.42,-.10,.18),(.34,.44,.24),OSM)],OSM,.04,8); o.parent=OSB
    ell((0,-.34,.98),(.58,.46,.66),OSP,OSB,seg=40); [ell((s_*.42,-.53,.17),(.20,.05,.14),OSP,OSB,seg=20) for s_ in(-1,1)]
    OSC=emp((0,-.02,1.85),OSB); oh=melt([ell((0,0,.42),(.66,.58,.56),OSM),ell((-.24,-.20,.24),(.32,.32,.25),OSM),ell((.24,-.20,.24),(.32,.32,.25),OSM),ell((-.48,.05,.88),(.20,.13,.20),OSM),ell((.48,.05,.88),(.20,.13,.20),OSM),ell((0,-.44,.22),(.34,.27,.23),OSM)],OSM,.03,10)
    OSO_B=bocon(oh,OSC,.17,.22,.13,.12); oh.parent=OSC; OSO_O=[ojito(OSC,(s_*.24,-.44,.52),.135,s_*.24,mo,OSM) for s_ in(-1,1)]
    ell((0,-.71,.33),(.13,.09,.09),OSN,OSC,seg=24); [ell((s_*.48,-.075,.88),(.11,.03,.12),OSP,OSC,seg=20) for s_ in(-1,1)]; [ell((s_*.46,-.38,.24),(.10,.04,.07),RC,OSC,(0,0,s_*.7),18) for s_ in(-1,1)]
    GRM=mat("gorroD","5A7BEF",.85); GRO=emp((0,.02,.90),OSC); o=melt([ell((0,0,0),(.44,.42,.20),GRM),ell((.10,.02,.22),(.32,.30,.24),GRM),ell((.30,.03,.40),(.22,.20,.18),GRM),ell((.50,.02,.42),(.14,.13,.13),GRM)],GRM,.03,6); o.parent=GRO; ell((.68,0,.34),(.13,.13,.13),BLC,GRO,seg=20); bpy.ops.mesh.primitive_torus_add(location=(0,0,-.06),major_radius=.43,minor_radius=.075); fin(bpy.context.object,BLC,GRO)
    OSR=[]
    for s_ in(-1,1): e=emp((s_*.62,-.08,1.50),OSB); OSR.append(e); o=melt([ell((0,0,0),(.24,.24,.24),OSM),cyl((0,0,0),(s_*.10,-.05,-.55),.20,OSM,r2=.17),ell((s_*.11,-.06,-.62),(.22,.21,.21),OSM)],OSM,.035,6); o.parent=e
    def oso(t,x,y,z=0,rz=0,boca=0,ab=1,cab=(0,0,0),br=((0,.25,0),(0,-.25,0)),s=1,sq=0,ris=0,feliz=1):   # ab: ojos abiertos
        r_=.018*sin(t*1.6); OS.location=(x,y,z); OS.scale=(s,)*3; OSB.rotation_euler=(0,0,rz); OSB.scale=(1+.5*(sq+r_),1+.5*(sq+r_),1-sq-r_); OSC.rotation_euler=cab; OSO_B(max(.10,boca),feliz); cierra(OSO_O,max(.02,ab*ojo(t,.4)),ris)
        for i,e in enumerate(OSR): e.rotation_euler=br[i]
if N_>=24:
    exec(open("lucero.py").read()); PROPS.append(SR_)
    exec(open("mama_dragon.py").read()) if N_>=28 else None
if N_>=28:
    M9DN.scale=(.80,)*3; [setattr(e,"scale",(1.55,1.2,1.55)) for e in M9DAL]; [setattr(e,"scale",(1.05,1.05,1.15)) for e in M9DBR]
    for s_ in(-1,1):
        for k in range(3): a=s_*(.26+.10*k); cyl((s_*.175+.115*sin(a*2.2),-.36,.50+.035*(2-k)),(s_*.175+.19*sin(a*2.4),-.40,.56+.05*(2-k)),.013,mat("pest9","1E1238",.6),M9DN,r2=.003,seg=6)
    q=estre(.085); q.parent=M9DB; q.location=(0,-.30,.46); COLL=mat("collar","FFC93C",.3)
    for i in range(18): a=2*pi*i/18; ell((.215*cos(a),.03+.215*sin(a)*1.1,.50),(.022,)*3,COLL,M9DB,seg=8)
    def lagrimas(t,x,y,z,s=2.9,k=1):                           # lagrimones de la mama
        for i,g in enumerate(GOT[:4]): u=(t*.42+i*.25)%1; g.location=(x+(-1)**i*.15*s,y-.40*s*.8-.05-.10*u,z+(1.13-.42*u*u)*s) if k>.5 and u<.95 else (0,0,-90); g.scale=(2.0*min(1,u*6),)*3
    def mama(t,x,y=0,z=0,rz=0,boca=0,s=2.9,**k): mama_(x,y,z,rz=rz,s=s,boca=max(.10,.95*hab("m",t),boca),alas=k.pop("alas",.35+.12*sin(t*1.7)),ojos=k.pop("ojos",ojo(t,.2)),col=k.pop("col",.25*sin(t*1.6)),sq=k.pop("sq",.012*sin(t*1.8)),**k)
if N_ in(24,25):
    BAL=[]                                                     # estrellas donde se pisa
    for i in range(6): e=pr(); m_=mat("bal%d"%i,"FFD84A",.35,em=.5); o=estre(.62); o.data.materials.clear(); o.data.materials.append(m_); o.rotation_euler=(pi/2,0,.3*i); o.scale=(1,1.3,1); o.parent=e; BAL.append((e,m_))
    def pisa(t,i,x,y,z,on=1,h=0,s=1):                          # on: prendida; h: hundimiento
        e,m_=BAL[i]; e.location=(x,y,z+.05*sin(t*1.8+i)-h); e.scale=(s,)*3; n=m_.node_tree.nodes["Principled BSDF"]; n.inputs["Base Color"].default_value=lin("FFD84A") if on>.5 else lin("8A86A8"); n.inputs["Emission Color"].default_value=lin("FFC83A"); n.inputs["Emission Strength"].default_value=.75*on
    ESTC=campo(150,lambda r:(r.uniform(-26,26),r.uniform(24,34),r.uniform(-6,24)),.06,.17,4); ESTC.hide_render=True
    LUNA=pr(); ell((0,0,0),(3.4,)*3,mat("lunaG","FFF0BE",.8,em=.55),LUNA,seg=48); [ell((x,-3.0,z),(r_,.55,r_),mat("lunaH","F2D98E",.9,em=.35),LUNA,seg=24) for x,z,r_ in((-1.2,.8,.6),(.9,-.7,.8),(.8,1.4,.4))]
    def cielo_noche(k=1): fondo(k); ESTC.hide_render=k<.5; LUNA.location=(10.5,28,11) if k>.5 else (0,0,-90); [setattr(q,"location",(0,0,-90)) for q in NUB+[SO]] if k>.5 else None
if N_ in(25,26,27,30):
    MNU=[]; NMB=mat("mnube","FFFFFF",.95,em=.16); NMC=mat("mnubC","E4EEFF",.95,em=.12)                # mar de nubes
    for i in range(30):
        e=pr(); MNU.append(e); rq=random.Random(i+3); m_=NMB if i%3 else NMC
        o=melt([ell((0,0,0),(1.5,1.1,.62),m_,None,seg=20),ell((-.95,.0,-.10),(.95,.85,.48),m_,None,seg=20),ell((.95,.05,-.08),(1.0,.85,.50),m_,None,seg=20),ell((.25,-.1,.30),(.85,.75,.45),m_,None,seg=20)],m_,.09,5); o.parent=e; o.visible_shadow=False
    def marnubes(t,v=0,ola=1,y0=1.0,gris=0,z0=-.35):           # v: avance ya recorrido; ola: altura
        oculta(True); (setattr(ESTC,"hide_render",True) if N_<26 else None)
        for i,e in enumerate(MNU):
            f=i//10; c_=i%10; x=((c_-4.5)*2.5+1.2*(f%2)-v*(1.0-.2*f)+12.5)%25-12.5; e.location=(x*(1+.18*f),y0+[0,2.6,6.0][f],z0+.10*f+.16*ola*sin(t*1.5+c_*1.3+f)); e.scale=(1+.25*f,)*3; e.rotation_euler=(0,.05*ola*sin(t*1.2+i),0)
        for m_ in(NMB,NMC): m_.node_tree.nodes["Principled BSDF"].inputs["Base Color"].default_value=tuple(a+(b-a)*gris for a,b in zip(lin("E6EDFA" if m_ is NMB else "C3D6F5"),lin("8A93B5")))
        S1.energy=2.1-1.1*gris; bg.inputs[1].default_value=.85-.40*gris; [setattr(m_.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"],"default_value",.02) for m_ in(NMB,NMC)]
    BRQ=pr(); BRI=emp((0,0,0),BRQ); MBA=mat("barcoM","C9803F",.6); MBR=mat("barcoR","FF5A5F",.6); bm=bmesh.new(); R0=[]     # barquito
    for j in range(25):
        u=j/12-1; w_=.72*(1-abs(u)**2.6)+.03; hb_=.85+.42*u*u; R0.append([bm.verts.new((2.15*u,w_*sin(a)*(1.0 if abs(sin(a))<.99 else 1),(.80+.42*u*u)*.92*abs(u)**3+(hb_-(.80+.42*u*u)*.92*abs(u)**3)*(1-cos(a)))) for a in[-pi/2+pi*i/16 for i in range(17)]])
    for A_1,B_1 in zip(R0,R0[1:]):
        for i in range(16): bm.faces.new((A_1[i],B_1[i],B_1[i+1],A_1[i+1]))
    bmesh.ops.recalc_face_normals(bm,faces=bm.faces); me=bpy.data.meshes.new("ba"); bm.to_mesh(me); bm.free(); o=bpy.data.objects.new("ba",me); sc.collection.objects.link(o); q=o.modifiers.new("s","SOLIDIFY"); q.thickness=.09; fin(o,MBA,BRI)
    for s_ in(-1,1):
        P_=[(2.15*(j/12-1),s_*(.72*(1-abs(j/12-1)**2.6)+.05),.85+.42*(j/12-1)**2) for j in range(25)]
        for a,b_ in zip(P_,P_[1:]): cyl(a,b_,.07,MBR,BRI,seg=10)
    cyl((0,.30,.1),(0,.30,3.7),.07,MES_,BRI); q=estre(.24); q.parent=BRI; q.location=(0,.30,3.92)
    VEL=emp((0,.30,2.45),BRI); me=bpy.data.meshes.new("ve"); n=12; me.from_pydata([(-.95+1.9*i/n,-.32*sin(pi*i/n)*(.4+.6*sin(pi*j/n)),-1.0+2.0*j/n) for j in range(n+1) for i in range(n+1)],[],[(j*(n+1)+i,j*(n+1)+i+1,(j+1)*(n+1)+i+1,(j+1)*(n+1)+i) for j in range(n) for i in range(n)]); me.materials.append(BLC); me.materials.append(MBR)
    for f in me.polygons: f.use_smooth=True; f.material_index=(f.index//n//3)%2
    o=bpy.data.objects.new("ve",me); sc.collection.objects.link(o); o.parent=VEL
    def barco(t,x,y,z,ry=0,vel=1,s=1): BRQ.location=(x,y,z); BRQ.scale=(s,)*3; BRI.rotation_euler=(0,ry,0); VEL.scale=(1,.35+.9*vel,1)
    OVE=pr(); o=melt([ell((0,0,.72),(.62,.46,.48),NMB)]+[ell((.50*cos(a),.36*sin(a),.74+.18*sin(3*a)),(.27,.25,.25),NMB) for a in[2*pi*i/9 for i in range(9)]]+[ell((.3*cos(a),-.05,1.08),(.24,.24,.18),NMB) for a in(0,2.1,4.2)],NMB,.035,3); o.parent=OVE; OVM=mat("ovejaC","5A4A6A",.7)
    OVC=emp((-.52,-.26,.98),OVE); oq=melt([ell((0,0,0),(.23,.24,.27),OVM),ell((0,-.10,-.12),(.17,.18,.14),OVM)],OVM,.02,8); OVB=bocon(oq,OVC,.06,.07,-.13,.12); oq.parent=OVC; OVO=[ojito(OVC,(s_*.10,-.19,.05),.065,s_*.2,mo,OVM) for s_ in(-1,1)]; [ell((s_*.28,.02,.04),(.13,.05,.06),OVM,OVC,(0,s_*.45,0),16) for s_ in(-1,1)]; ell((0,.02,.25),(.18,.17,.13),NMB,OVC,seg=20)
    for x,y in((-.32,-.18),(.32,-.18),(-.30,.2),(.30,.2)): cyl((x,y,.42),(x,y,0),.065,OVM,OVE)
    def oveja(t,x,y,z,s=1,rz=0,boca=0): OVE.location=(x,y,z); OVE.scale=(s,)*3; OVE.rotation_euler=(0,0,rz); OVC.rotation_euler=(.05*sin(t*2),.12*sin(t*1.3),0); OVB(max(.08,boca)); cierra(OVO,ojo(t,1.7))
if N_>=27:
    ISL=pr(); AIS=mat("arenaI","F6DFA4",.95); CIS=mat("cespI","7ED45E",.9)                          # isla de los huevos
    cyl((0,9,-.6),(0,9,0),17,AIS,ISL,seg=96); ell((0,12,-.30),(16,12,.42),CIS,ISL,seg=80); box((0,60,-.75),(190,110,.4),mat("marI","3FB4F2",.12,em=.10),ISL,0)
    VOL=mat("volcan","9B7FC0",.95); cyl((-5,27,-.5),(-5,27,9),7.5,VOL,ISL,r2=1.7,seg=40); cyl((7,31,-.5),(7,31,6.4),6.5,mat("volcan2","B39AD2",.95),ISL,r2=1.2,seg=40); ell((-5,27,9.0),(1.75,1.75,.35),mat("lavaR","FF9A5A",.7,em=.5),ISL,seg=32)
    for i in range(3): ell((-5+.7*i,27,10.6+1.5*i),(1.0+.35*i,.9,.8+.25*i),NM,ISL,seg=22)
    def palma(x,y,s_,k):
        P_=[(x+k*.55*(j/6)**2*s_,y,2.9*s_*j/6) for j in range(7)]
        for a,b_ in zip(P_,P_[1:]): cyl(a,b_,.17*s_,mat("palT","B98552",.85),ISL,r2=.15*s_,seg=14)
        c_=P_[-1]
        for i in range(8): a=i*pi/4+.2; mechon([c_,(c_[0]+.75*s_*cos(a),c_[1]+.75*s_*sin(a),c_[2]+.42*s_),(c_[0]+1.45*s_*cos(a),c_[1]+1.45*s_*sin(a),c_[2]-.30*s_)],.17*s_,HJ if i%2 else mat("arbN2","67CC57",.75),ISL,.2)
        for a in(0,2.1,4.2): ell((c_[0]+.2*s_*cos(a),c_[1]+.2*s_*sin(a)-.05,c_[2]-.12),(.14*s_,)*3,mat("coco","7A4A2A",.6),ISL,seg=16)
    for q in((-6.2,4.5,1.5,1),(6.4,5.0,1.6,-1),(-9.5,9,1.6,1),(9.3,10,1.5,-1),(3.4,13,1.2,1)): palma(*q)
    NGS=[]                                                     # nidos gigantes
    for k in range(4):
        e=pr(); NGS.append(e); rq=random.Random(k)
        for i in range(64): a=i*2.4; rr=1.18+.16*rq.random(); z=.06*(i%9); cyl((rr*cos(a),rr*sin(a)*.8,z+.04),(rr*cos(a+.62),rr*sin(a+.62)*.8,z+.10*rq.random()+.02),.065,mat("paja"+str(i%2),("E3B65A","C9954A")[i%2],.9),e,seg=6)
        ell((0,0,.10),(1.12,.88,.14),mat("paja1","C9954A",.9),e,seg=28)
    junta_=None
    MNE=pr(); o=melt([ell((0,0,.12),(.62,.42,.14),mat("mantaB","5AC8E8",.9)),ell((-.42,-.12,.08),(.36,.30,.11),mat("mantaB","5AC8E8",.9)),ell((.44,.06,.08),(.34,.32,.11),mat("mantaB","5AC8E8",.9))],mat("mantaB","5AC8E8",.9),.03,6); o.parent=MNE; q=estre(.24); q.parent=MNE; q.location=(0,-.05,.27); q.rotation_euler=(pi/2-.35,0,.1)
    def isla(t,k=1): oculta(True); ISL.location=(0,0,0); ISL.scale=(1,)*3; bg.inputs[1].default_value=.95
if N_==30:
    PAS=pr(); cyl((0,0,0),(0,0,.10),.85,mat("plato","FFFFFF",.3),PAS); PA1=mat("past1","FF9EC4",.6); cyl((0,0,.10),(0,0,.55),.70,PA1,PAS); cyl((0,0,.55),(0,0,.92),.48,mat("past2","FFF6E6",.6),PAS)
    for r_,z,n in((.70,.55,16),(.48,.92,12)): [ell((r_*cos(a),r_*sin(a),z),(.10,.10,.08),BLC if r_>.5 else PA1,PAS,seg=14) for a in[2*pi*i/n for i in range(n)]]
    for i in range(10): a=2*pi*i/10; ell((.71*cos(a),.71*sin(a),.32),(.06,.06,.06),mat("conf%d"%(i%3),("FFD23F","5AC8E8","9BDD5A")[i%3],.5),PAS,seg=12)
    ell((0,0,1.02),(.15,.15,.15),ROJ,PAS,seg=20); q=estre(.22); q.parent=PAS; q.location=(0,-.02,1.33)
    BND=pr()                                                   # banderines
    for k in range(3):
        P_=[(-7+14*i/28,0,.55*(2*abs(((i/28*2+.5*k)%1)-.5))**2) for i in range(29)]
        if k: continue
        for a,b_ in zip(P_,P_[1:]): cyl(a,b_,.025,BLC,BND,seg=6)
        for i in range(0,28,2): x,y,z=P_[i+1]; cyl((x,y,z-.22),(x,y+.001,z+.0),.001,mat("bd%d"%(i%8),("FF5A5F","FFD23F","5AC8E8","9BDD5A")[i//2%4],.6),BND,r2=.0,seg=3); me=bpy.data.meshes.new("b"); me.from_pydata([(x-.24,y,z),(x+.24,y,z),(x,y,z-.52)],[],[(0,1,2)]); o=bpy.data.objects.new("b",me); sc.collection.objects.link(o); o.data.materials.append(mat("bd%d"%(i%8),("FF5A5F","FFD23F","5AC8E8","9BDD5A")[i//2%4],.6)); o.parent=BND
    CNF=[]; 
    for i in range(40): e=pr(); CNF.append(e); box((0,0,0),(.11,.02,.08),mat("cf%d"%(i%5),("FF5A5F","FFD23F","5AC8E8","9BDD5A","B79BFF")[i%5],.6),e,0)
    def confeti(t,t0,k=1):
        for i,q in enumerate(CNF): rq=random.Random(i); v=((t-t0)*.28*(.7+.5*rq.random())+rq.random())%1; q.location=(rq.uniform(-4.6,4.6)+.25*sin(t*2+i),rq.uniform(-1.2,2),6-6.4*v) if t>t0 and k>.5 else (0,0,-90); q.rotation_euler=(t*3+i,t*2.2+i*2,i)
