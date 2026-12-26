# mama de Chispa: mismo molde que el, con otros colores
M9V=mat('mdrag','2FA7A0',.5); M9P=mat('mpanza','FFE9C4',.65); M9N=mat('mpuas','FF7FB8',.5); M9L=mat('malas','8E6BFF',.55); M9O=tinte(mo,'ojo4',[None,None,'3A1E7A','7B4BE0','C6A8FF','2A1560','2A1560'])
M9DR=pr(); M9DB=emp((0,0,.26),M9DR)
o=melt([ell((0,0,.22),(.31,.28,.31),M9V),ell((0,.02,.46),(.20,.19,.2),M9V),ell((0,.24,.10),(.20,.22,.15),M9V)],M9V,.025,12); o.parent=M9DB
for i in range(4): ell((0,-.205-.045*(1-abs(i-1.4)/2),.06+.105*i),(.185-.018*abs(i-1.2),.075,.066),M9P,M9DB,seg=28)
M9DT=emp((0,.30,.10),M9DB); o=melt([ell((0,.10+.13*i,.02+.05*i*i*.5),(.13-.022*i,.13,.12-.02*i),M9V) for i in range(5)],M9V,.02,8); o.parent=M9DT; heart((0,.74,.52),.15,M9N,M9DT,(pi/2,0,0))
M9DN=emp((0,-.01,.57),M9DB); M9dh=melt([ell((0,0,.34),(.43,.38,.37),M9V),ell((.17,-.12,.20),(.21,.21,.17),M9V),ell((-.17,-.12,.20),(.21,.21,.17),M9V),ell((0,-.31,.20),(.20,.17,.13),M9V)],M9V,.022,16)
M9DBO=bocon(M9dh,M9DN,.135,.17,.135,.12); M9dh.parent=M9DN; M9DOJ=[ojito(M9DN,(s*.175,-.245,.42),.135,s*.24,M9O,M9V) for s in(-1,1)]
for s in(-1,1): ell((s*.065,-.470,.255),(.020,.012,.026),mat("nari","2E8F66",.6),M9DN,seg=12); ell((s*.30,-.225,.215),(.075,.03,.05),CDR,M9DN,(0,0,s*.75),18)
for s in(-1,1): o=melt([ell((s*.17,.02,.70),(.060,.055,.09),M9N),ell((s*.195,.02,.80),(.042,.04,.08),M9N)],M9N,.014,5); o.parent=M9DN
for y,z,r_ in((-.12,.72,.075),(.06,.755,.09),(.24,.68,.085),(.36,.52,.07)): ell((0,y,z),(.030,r_,r_*1.15),M9N,M9DN,seg=18)
for y,z,r_ in((.205,.42,.075),(.29,.26,.07)): ell((0,y,z),(.028,r_,r_*1.1),M9N,M9DB,seg=16)
M9DE=[]                                                        # orejitas de aleta
for s in(-1,1): e=emp((s*.38,.03,.44),M9DN); M9DE.append(e); ell((s*.11,0,.03),(.15,.03,.10),M9V,e,(0,-s*.45,0),20); ell((s*.115,-.022,.03),(.10,.022,.065),M9L,e,(0,-s*.45,0),18)
M9DAL=[]
for s in(-1,1):                                              # alas
    e=emp((s*.14,.22,.46),M9DB); M9DAL.append(e); bm=bmesh.new(); P_=[(0,0),(.16,.24),(.40,.40),(.47,.20),(.40,.13),(.36,-.02),(.26,.02),(.17,-.10),(.10,-.05)]; f=bm.faces.new([bm.verts.new((s*x,0,z)) for x,z in P_]); me=bpy.data.meshes.new("al"); bm.to_mesh(me); bm.free(); o=bpy.data.objects.new("al",me); sc.collection.objects.link(o); q=o.modifiers.new("s","SOLIDIFY"); q.thickness=.035; q.offset=0; q=o.modifiers.new("b","BEVEL"); q.width=.014; q.segments=3; fin(o,M9L,e,False); cyl((0,0,0),(s*.16,0,.24),.028,M9V,e); cyl((s*.16,0,.24),(s*.40,0,.40),.024,M9V,e); ell((s*.40,0,.40),(.035,)*3,M9V,e,seg=12)
M9DBR=[];M9DPI=[]
for s in(-1,1):
    e=emp((s*.20,-.05,.44),M9DB); M9DBR.append(e); o=melt([ell((0,0,0),(.075,.075,.075),M9V),cyl((0,0,0),(0,0,-.17),.068,M9V,r2=.062),ell((0,-.01,-.21),(.080,.078,.078),M9V)],M9V,.016,5); o.parent=e
    e=emp((s*.16,0,.05),M9DB); M9DPI.append(e); o=melt([cyl((0,0,0),(0,0,-.20),.11,M9V),ell((0,-.08,-.25),(.125,.19,.085),M9V)],M9V,.018,6); o.parent=e
    for k in(-1,0,1): ell((k*.065,-.255,-.265),(.028,.03,.028),M9P,e,seg=12)
def mama_(x,y=0,z=0,rz=0,boca=.1,feliz=1,ojos=1,cab=(0,0,0),orej=(0,0),br=((0,.3,0),(0,-.3,0)),sq=0,rx=0,ry=0,ris=0,pi_=(0,0),alas=.2,col=0,s=1):
    M9DR.location=(x,y,z); M9DR.scale=(s,)*3; M9DR.rotation_euler=(rx,ry,rz); M9DB.scale=(1+sq*.5,1+sq*.5,1-sq); M9DB.location=(0,0,.31*(1-sq*.7)); M9DN.rotation_euler=cab; M9DBO(boca,feliz); cierra(M9DOJ,ojos,ris); M9DT.rotation_euler=(.1,0,col)
    for i,k in enumerate((-1,1)): M9DE[i].rotation_euler=(0,k*orej[i],0); M9DAL[i].rotation_euler=(0,-k*(alas-.2),k*.45); M9DBR[i].rotation_euler=br[i]; M9DPI[i].rotation_euler=(pi_[i],0,0)
