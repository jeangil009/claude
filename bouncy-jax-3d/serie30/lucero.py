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
