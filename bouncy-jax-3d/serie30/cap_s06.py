def lago(t,k=0):
    LAGO.location=(2.6,.1,0); LAGO.scale=(1.0,1.15,1)
    for q,x_,y_ in NEN: q.location=(2.9+x_*.9,-.0+y_,.02+.015*sin(t*2+x_)); q.rotation_euler=(.05*sin(t*1.7+x_),.06*sin(t*1.3+y_),0)
def cuadro(t):
    hb,hc,r_,oj,oc=todo(t); e=E; X=-2.15
    if t<e[3]:
        lago(t); s0=e["sale"]; w=t-s0; so=en(t,e["so1"],e["so1"]+1.0)+en(t,e["so2"],e["lle"],.15); av=.9*ss(t,e["so1"],e["so1"]+1.0)+3.0*ss(t,e["so2"]+.1,e["lle"]); xh=3.35-av*.92; em=ss(w,0,.45)
        if w>-.8 and w<0:
            for i,q in enumerate(HUM[:7]): u=((t-s0)*1.5+i/7)%1; q.location=(3.35+.3*sin(i*2.4),.1,.05+.15*u); q.scale=(.35*u*(1-u)*4*ss(w,-.8,-.3)+.001,)*3
        if w>=0: huevo(xh,.1,-1.55+1.02*em+.30*reb(w,1.3,1.6)*1.0+.05*sin(t*2.2),ry=.14*sin(t*1.9)-.22*so,rx=.06*sin(t*1.4),sq=0)
        for i,q in enumerate(OND):
            u=(t*.35+i/3)%1; q.location=(xh if w>0 else 3.35,.1,.045); r=.55+1.0*u; q.scale=(r*(w>-.5)+.001,r*(w>-.5)+.001,max(.001,1-u))
        if 0<w<1.0:
            for i,g in enumerate(GOT[:18]): a=i*2.4; vz=3.2+1.8*((i*3)%7)/7; z=.1+vz*w-5.2*w*w; g.location=(3.35+cos(a)*(1+.6*(i%3))*w,.0+.4*sin(a)*w,z) if z>0 else (0,0,-90); g.scale=(1.5,)*3
        an=1-ss(t,1.3,1.7); x=kf(t,[(.1,-8.0),(1.7,X)]); b=T["b0"]; pg=(1-ss(t,b+d["b0"]-.1,b+d["b0"]+.3))*(1-an); li=en(t,T["b1"]-.1,s0+.2)
        bou(t,x,0,rz=.46*(1-pg*.9)+.35*an,anda=an,p=pose(t,[(1.7,FEL),(T["b1"]-.1,FEL),(T["b1"]+.2,APR),(s0+.1,APR),(s0+.4,ARR),(T["b2"]+.9,ARR),(T["b2"]+1.2,FEL),(T["b3"]-.1,FEL),(T["b3"]+.2,PEN),(e[2],PEN),(T["b4"]+.1,ARR),(T["b4"]+1.2,ARR),(T["b5"],SEN),(T["b6"]+.5,SEN),(e["so2"],ARR)]),sor=.8*en(t,s0+.05,T["b2"]+.7),mira=(.16*(1-pg),.12-.35*en(t,T["b4"]-.1,T["b5"])),dcab=(-.16*en(t,T["b4"]-.1,T["b5"]),.22*sin(t*3)*li,0))
        cop(t,X-1.15-5.5*(1-ss(t,.6,2.1)),-.35,rz=.55-.2*pg,anda=1-ss(t,1.9,2.1),sor=.7*en(t,s0+.05,s0+1.0),hop=.8*(en(t,T["c1"],T["c1"]+d["c1"])+en(t,T["c2"],T["c2"]+d["c2"])),br=((-1.2,.5,0),(-1.2,-.5,0)) if T["c0"]-.2<t<s0 else ((-.35,.4,0),(-.35,-.4,0)))
        n=e["nub"]
        if t>n:
            v=ss(t,n,n+1.2); infl=en(t,e["so1"]-.45,e["so1"]-.05,.3)+en(t,e["so2"]-.45,e["so2"]-.05,.3); xn=5.6-1.15*v-.75*ss(t,e["so2"]+.3,e["lle"]); zn=3.9-1.55*v+.08*sin(t*2); nubecita(xn,.1,zn,rz=-.55,boca=max(.10,.55*min(1,so)),feliz=1-.7*min(1,so),gris=0,s=.92+.16*infl,ojos=ojo(t,.7) if so<.5 else .5,ris=.3*(so<.5),sq=-.10*infl+.10*min(1,so))
            if so>.05:
                for i,q in enumerate(HUM[:12]): u=(t*1.8+i/12)%1; q.location=(xn-.7-2.4*u,-.45+.25*sin(i*2.4),zn-.25-1.25*u+.25*cos(i*3)); q.scale=((.25+.55*u)*(1-u)*2.2*min(1,so)+.001,)*3
        a=1-ss(t,.1,1.4); cama((.40,-10.4,2.2),(.40,0,1.72+2.6*a),40)
    elif t<e[4]:                                             # abrazo en la orilla
        lago(t); LAGO.location=(4.6,.6,0); k=ss(t,e[3]+.1,e[3]+.5); [setattr(q,'location',(0,0,-90)) for q,_,_ in NEN[:1]]
        huevo(.30,-.05,0,ry=.05*sin(t*3),brillo=.45*k,color="FFC27A"); 
        for i,g in enumerate(GOT[:8]): u=(t*1.2+i/8)%1; a=i*.8; g.location=(.30+.62*cos(a),-.05-.62*abs(sin(a)),1.1-1.0*u*u); g.scale=(.7*(1-.4*u),)*3
        for i,q in enumerate(FIJ[:10]): v=(t*.5+i/10)%1; q.location=(.30+1.0*sin(i*2.4),-.95,.8+1.8*v); q.scale=(1.3*k*(1-v)*v*4+.001,)*3
        bou(t,-1.25+.42*k,-.1,rz=.42+.12*k,p=pose(t,[(e[3],ARR),(e[3]+.4,ABZ)]),dcab=(.10*k,.30*k,.12*k),ris=.4*k); cop(t,1.75-.5*k,-.15,rz=-.6-.3*k,br=((-1.2*k-.3,.3,0),(-1.2*k-.3,-.3,0)),hop=.7*en(t,T["c3"]-.1,e[4])); nubecita(3.0,.9,3.05+.08*sin(t*2),rz=-.35,boca=.4,feliz=1,ojos=.3,ris=.4,s=.75); cama((.45,-8.2,1.95),(.45,0,1.75),40)
    else:                                                    # la huella
        HUEL[0].location=(.75,-.65,.03); HUEL[0].scale=(1.18,1.18,1); b=T["b9"]; v=ss(t,e[4]+.2,e[4]+1.3); huevo(3.2,1.3,0); s=en(t,T["b10"]-.15,T["c4"]+.6); pg=pregunta(t,e["preg"],rz=.40); ag=en(t,b,T["b10"]-.1)
        pg["dcab"]=(.22*ag+.16*en(t,T["b11"]-.1,e["preg"]),pg["dcab"][1]+.12*ag,0); mi=pg.pop("mira"); bou(t,-1.85,-.1,sor=.9*s,p=pose(t,[(e[4],FEL),(b,SEN),(T["b10"]-.1,SEN),(T["b10"]+.1,ARR),(T["c4"]+.4,ARR),(T["b11"]-.1,PEN),(e["preg"],PEN),(e["preg"]+.4,APR)]),mira=(mi[0],mi[1]+.18*ag),**pg)
        cop(t,2.55,-.1,rz=-.55+.4*ss(t,e["preg"],e["preg"]+.4),sor=.9*s,dcab=(.18*ag,0,0),br=((-.3,1.7,0),(-.3,-1.7,0)) if T["c4"]-.1<t<T["b11"] else ((-.35,.4,0),(-.35,-.4,0))); z=ss(t,e["preg"]+.2,e["fin"]+2); cama((.35,-9.0+.7*z,3.6*v+2.0*(1-v)),(.35,0,1.35*v+1.6*(1-v)),40)
ABZ=(((-1.2,.35,0),(-1.25,-.55,0)),((-.35,-.6,0),(-.35,.45,0)))
