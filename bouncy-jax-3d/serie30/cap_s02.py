XH=.35; LAR=mat("lanaR","F2556B",.95); LAB=mat("lanaB","FFF3E2",.95); LAA=mat("lanaA","4C8DF0",.95)
GO=pr(); ell((0,0,.10),(.27,.27,.26),LAR,GO,seg=32); ell((0,0,.38),(.10,)*3,LAB,GO,seg=20)
for k in range(12): a=k*pi/6; ell((.25*cos(a),.25*sin(a),-.03),(.080,.080,.065),LAB,GO,seg=14)
VUL=[]                                                       # vueltas de bufanda en el huevo
for v in(.40,.48,.56): bpy.ops.mesh.primitive_torus_add(location=(0,0,0),major_radius=hr(v)+.02,minor_radius=.075,major_segments=64,minor_segments=14); o=fin(bpy.context.object,LAA if v!=.48 else LAB,None); o.scale=(1,1,.95); e=pr(); o.parent=e; VUL.append((e,v))
COL_=[]                                                      # cola de la bufanda que enreda a Copito
for i in range(5): bpy.ops.mesh.primitive_torus_add(location=(0,0,0),major_radius=.34+.02*(i%2),minor_radius=.075,major_segments=48,minor_segments=14); o=fin(bpy.context.object,LAA if i%2 else LAB,None); e=pr(); o.parent=e; COL_.append(e)
PUN=pr(); box((0,0,0),(1,.10,.15),LAA,PUN,.03)
def cuadro(t):
    hb,hc,r_,oj,oc=todo(t); X=-1.35; e=E; ab=e["abz"]; fr=1-ss(t,ab+.5,ab+1.6); te=.030*sin(t*47)*fr*(.55+.45*sin(t*2.3)); fx=dict(brillo=.20*fr*(t<ab),color="9FD8FF")
    if t<e[2]:
        huevo(XH,0,0,ry=te,sq=.015*sin(t*39)*fr,**fx); x=kf(t,[(.1,-7.5),(1.6,X)]); an=1-ss(t,1.3,1.6); b=T["b0"]; pg=1-ss(t,b+d["b0"]-.1,b+d["b0"]+.3)
        bou(t,x,rz=(.42)*(1-pg*.9*(1-an))+.6*an,anda=an,p=pose(t,[(1.6,FEL),(b+1.6,FEL),(T["b1"],SEN),(T["b2"],SEN),(T["b2"]+.3,CAR)]),mira=(.16*(1-pg),.2*(1-pg)),tri=.45*ss(t,T["b2"],T["b2"]+.3),sor=.5*en(t,T["b1"]-.1,T["b1"]+.5)); cop(t,2.2,tri=.6*en(t,T["c0"]-.2,e[2]+1),br=((-.8,-.1,0),(-.8,.1,0)) if t>T["c0"]-.1 else ((-.35,.4,0),(-.35,-.4,0))); a=1-ss(t,.1,1.4); z=ss(t,T["b1"]-.2,T["b1"]+.5); cama((.3,-8.8+1.2*z,1.9),(.3,0,1.62+2.6*a),40)
    elif t<e[3]:                                             # el gorro es muy pequeño y sale disparado
        g,v=e["gorro"],e["vuela"]; u=ss(t,g+.1,g+.55); w=t-v; ju=.55*sin(pi*lo((t-g-.05)/.55)); huevo(XH,0,0,ry=te,sq=.05*reb(t-g-.5,4,4)-.06*reb(w,4,3),**fx)
        h0=(1.85,-.35,.95); h1=(XH,-.02,1.60); l=tuple(a+(b-a)*u for a,b in zip(h0,h1)); l=(l[0],l[1],l[2]+.5*sin(pi*u)); GO.location=l if w<0 else (XH-1.9*w,-.3,1.62+4.6*w-3.2*w*w); GO.rotation_euler=(0,(.12*sin(t*40)*u) if w<0 else -7*w,0); GO.scale=(1,1,1-.18*reb(t-g-.5,3,4))
        cop(t,2.0-.25*sin(pi*lo((t-g-.05)/.55)),.0,ju,rz=-.5,br=((-1.3*(1-u)-.3,-.25*(1-u)+.4*u,0),(-1.3*(1-u)-.3,.25*(1-u)-.4*u,0)),sor=.8*en(t,v,e[3]+1)); bou(t,X,rz=.42,p=pose(t,[(e[2],FEL),(T["b3"],FEL),(T["b3"]+.2,APR),(v,APR),(v+.2,ARR)]),mira=(.16,.05),sor=.8*en(t,v,e[3]+1),dcab=(-.05-.15*ss(w,0,.4),0,0)); cama((.3,-8.1,1.95),(.3,0,1.75+.25*ss(w,0,.4)),40)
    elif t<e[4]:                                             # la bufanda enreda a Copito
        b=e["buf"]; gi=2*pi*3*ss(t,b,b+2.0); u=(t-b)/2.0; an=0<u<1; R_=1.15; xc,yc=XH+R_*sin(gi+pi/2)*1.25,-R_*cos(gi+pi/2)*.8; xc,yc=(2.0,0) if u<=0 else ((xc,yc) if u<1 else (XH+R_*1.25,0)); huevo(XH,0,0,ry=te,**fx); f=ss(t,b+2.0,b+2.15)
        for i,(q,v) in enumerate(VUL): k=ss(u,.12+.25*i,.25+.25*i); q.location=(XH,0,HZ*v+.0); q.scale=(k+.001,)*3; q.rotation_euler=(te,te,0)
        for i,q in enumerate(COL_): k=ss(u,.55+.09*i,.65+.09*i); q.location=(xc,yc,.30+.155*i); q.scale=(k*(1.0 if i<4 else .9)+.001,)*3; q.rotation_euler=(.08*sin(i*3),.08*cos(i*2),0)
        if u>.05: dx,dy=XH-xc,-yc; L=max(.1,(dx*dx+dy*dy)**.5-.75); PUN.location=(xc+dx*.5,yc+dy*.5,.80); PUN.scale=(L,1,1); PUN.rotation_euler=(0,0,math.atan2(dy,dx))
        w=t-b-2.0; cop(t,xc,yc,0,rz=-.5 if u<=0 or u>=1 else -(gi)-pi/2*0+pi*0,anda=.8*an,sor=.6*en(t,b+2.0,T["c2"]+.3),ry=.10*sin((t-b)*7)*(w>0)*math.exp(-.6*max(0,w)),dcab=(0,.25*sin(t*5)*(w>0)*math.exp(-1.2*max(0,w)),0),br=((0,.1,0),(0,-.1,0)) if u>.6 else ((-1.1,-.1,0),(-1.1,.1,0))); bou(t,X-.35,rz=.42,p=pose(t,[(e[3],PEN),(b,FEL),(T["b5"],FEL),(T["b5"]+.2,APR)]),mira=(.16+.2*sin(gi)*an,.2),dcab=(0,.0,.35*sin(gi)*an)); cama((.25,-8.6,2.0),(.25,0,1.62),40)
    elif t<e[5]:                                             # el abrazo
        u=ss(t,ab,ab+.6); de=ss(t,e["ya"],e["ya"]+.5); k=u*(1-de); ca=ss(t,ab+.6,ab+1.8); huevo(XH,0,0,ry=te*(1-ca)+.05*sin(t*2.2)*ca,sq=.02*sin(t*3)*ca,brillo=.20*fr*(1-ca)+.45*ca,color="FFC27A" if t>ab+.8 else "9FD8FF")
        bou(t,X+.62*k,-.15*k,rz=.42+.12*k,p=pose(t,[(e[4],PEN),(T["b6"],SEN),(T["b7"],APR),(ab,APR),(ab+.5,ABZ),(e["ya"],ABZ),(e["ya"]+.4,FEL)]),dcab=(.10*k,.30*k,.12*k),ojos=.12 if k>.7 else oj,ris=.5*(k>.7)); cop(t,2.2-.95*k,-.2*k,rz=-.5-.5*k,ojos=.12 if k>.7 else oc,ris=.5*(k>.7),br=((-1.35*k-.3,.5-.2*k,0),(-1.35*k-.3,-.5+.2*k,0)),hop=.6*en(t,e["ya"]+.2,e[5]+1))
        if ca>.1:
            for i,q in enumerate(FIJ[:10]): v=(t*.5+i/10)%1; q.location=(XH+1.0*sin(i*2.4),-.95,.8+1.8*v); q.scale=(1.3*ca*(1-v)*v*4+.001,)*3
        cama((.3,-8.4+1.3*u*(1-de),1.9),(.3,0,1.62-.08*u),40)
    else:                                                    # toc, toc
        Q=[e["toc"],e["toc"]+.32,e["toc2"],e["toc2"]+.32,e["toc3"],e["toc3"]+.32]; g=sum(math.exp(-9*(t-q))*(t>=q) for q in Q); huevo(XH,0,0,ry=.05*g*sin(t*40),sq=-.035*g,brillo=.15+.5*g); pg=pregunta(t,e["preg"],rz=.42); ac=en(t,T["b9"]-.1,e["toc2"]+.8); pg["dcab"]=(.12*ac,.32*ac+pg["dcab"][1],0); s=en(t,e["toc"]+.05,T["b9"]+.2)+en(t,e["toc2"]+.05,e["toc2"]+.9)
        bou(t,X+.25*ac,sor=.8*s,p=pose(t,[(e[5],FEL),(e["toc"]+.1,ARR),(T["b9"],ARR),(T["b9"]+.3,PEN),(T["b10"],PEN),(T["b10"]+.3,APR)]),**pg); cop(t,2.25,rz=-.5+.4*ss(t,e["preg"],e["preg"]+.4),sor=.8*s,dcab=(0,0,.4*sin(t*9)*en(t,T["c4"],T["c4"]+d["c4"])),br=((-.35-.4*en(t,T["c4"],T["c4"]+1),.7,0),(-.35-.4*en(t,T["c4"],T["c4"]+1),-.7,0)))
        z=ss(t,e["preg"]+.2,e["fin"]+2); cama((.3,-8.2+1.2*z,1.9),(.3,0,1.62),40)
ABZ=(((-1.2,.35,0),(-1.25,-.55,0)),((-.35,-.6,0),(-.35,.45,0)))
