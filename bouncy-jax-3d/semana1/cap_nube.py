def lluvia(t,x,y,z,a=1,w=.75,s=1.0):                          # gotas que caen de la nube
    for i,g in enumerate(GOT[30:60]):
        u=(t*(1.35+.05*(i%7))+(sin(i*12.9898)*43758.5453)%1)%1; xx=x+w*(((i*7)%30)/29*2-1); zz=z-.3-(z-.3)*u; g.location=(xx,y+.45*sin(i*2.4),zz) if (i%10)/10<a else (0,0,-90); g.scale=(s,s,s*1.5)
def sombra(t,x): return None
def cuadro(t):
    hb,hc,r_,oj,oc=todo(t); hn=hab("n",t); X=-1.2; e=E; y_=.12*sin(t*2.1)
    if t<e[2]:                                               # la nube lo persigue
        P=[(0,-7.5),(1.8,X),(e["h1"],X),(e["h1"]+.9,-2.7),(e["h1"]+1.25,-2.7),(e["h1"]+2.2,X+.35),(e["h2"]+.3,X+.35)]; x=kf(t,P); xn=kf(t-.45,[(e["nub"]-.45,7.5),(e["llu"]-.45,X)]+P[2:]) if t>e["nub"] else 9
        v=abs(kf(t+.05,P)-kf(t-.05,P))*10; an=lo(v/2); dr=-1 if e["h1"]+.05<t<e["h1"]+.95 else 1; ll=ss(t,e["llu"],e["llu"]+.3); mj=ll*(1-0)
        bou(t,x,rz=.34+.55*an*(dr if dr>0 else -1.55),anda=an,p=pose(t,[(1.8,FEL),(e["llu"],FEL),(e["llu"]+.3,ARR),(e["h1"]+2.2,ARR),(T["b2"],APR)]),tri=.55*mj,sor=.6*en(t,e["llu"],e["llu"]+.8),dorej=.25*mj+.1*mj*sin(t*20),mira=(.06,.12-.45*mj*(t>e["h2"])),dcab=(-.12*mj*(t>e["h2"]),.05*mj*sin(t*22)*(t<e["h2"]),0))
        nubecita(xn,-.05,3.55+y_,rz=.0,ry=.10*lo(xn-x,-1,1),boca=.10,feliz=-.8,gris=1,s=1.0,ojos=.65); 
        if ll>0: lluvia(t,xn,-.1,3.4,ll)
        cop(t,1.7,hop=en(t,1.2,2.6),sor=.6*en(t,e["llu"],e["llu"]+1.2),dcab=(-.10*(t>e["nub"]),.0,.30*(t>e["nub"])*lo((X-x)/2)),br=((-.4,.4,0),(-.5-.9*en(t,T["c0"]-.1,T["c0"]+d["c0"]),-.4,0))); a=1-ss(t,.1,1.5); u=ss(t,e["nub"]-.3,e["llu"]); cama((-.15,-9.2-1.2*u,1.95+.3*u),(-.15,0,1.75+2.6*a+.42*u),40)
    elif t<e[4]:                                             # la consuelan
        tr=1-ss(t,e["si"],e["si"]+.5); w=t-e["si"]; xn,zn=kf(t,[(e[2],-.2),(e[2]+.9,.18)]),kf(t,[(e[2],3.2),(e[2]+.9,2.55)])+y_*.6+.35*max(0,reb(w,1.2,1.6))
        nm=en(t,T["n0"]-.1,T["n0"]+d["n0"]); nubecita(xn,-.35,zn,rz=.30*sin(t*.9)*tr-.1,boca=max(.95*hn,.10+.2*(1-tr)),feliz=-.9*tr*(1-ss(t,T["n1"]-.2,T["n1"]))+(1-tr),gris=1 if w<.12 else 0,s=1.0+.16*reb(w,2.5,3),ojos=(.55 if t<T["n1"]-.2 else 1) if tr>.5 else ojo(t,.7),sq=.15*reb(w,3,3),ris=0)
        for i,g in enumerate(GOT[:2]):                       # lagrimas
            u=(t*.8+i*.5)%1; g.location=(xn+(-.20,.20)[i],-.35-.40,zn+.0-.9*u*u-.02) if t<T["n1"] else (0,0,-90); g.scale=(1.1,)*3
        if tr>.05: lluvia(t,xn,-.05,zn-.1,.30*tr,.5,.7)
        if w>0: chispas(t,e["si"],(xn,-.9,zn),26,2.8,1.4,1.1)
        q=en(t,T["b5"]-.1,T["b5"]+d["b5"]); bou(t,X-.35,rz=.46,p=pose(t,[(e[2],APR),(T["b4"],PEN),(T["n0"]+d["n0"],PEN),(T["b5"],FEL),(e["si"],FEL),(e["si"]+.3,ARR),(T["n2"]+.6,ARR),(T["n2"]+1,FEL)]),mira=(.16,-.10),dcab=(-.12,.06*q*sin(t*6),0),tri=.35*en(t,T["b4"],T["b5"]-.1),hop=.7*en(t,e["si"],T["n2"]+.4))
        cop(t,1.65,rz=-.42,dcab=(-.26,0,0),tri=.7*en(t,T["n0"]+.3,T["b5"]),hop=en(t,e["si"],T["c2"]),dorej=(.0,)*2); z=en(t,T["b4"]-.4,T["n0"]+d["n0"]+.1,.5); cama((.1,-9.2+1.9*z,2.05),(.1,0,1.85+.42*z),40)
    else:                                                    # arcoiris y a jugar
        a=ss(t,e["arc"],e["arc"]+1.4); ARC.location=(.3,46,-17.5+15.5*a+.4*reb(t-e["arc"]-1.4,1.5,3)); j=e["jue"]; go=e["gota"]; mt=ss(t,j,j+.8)
        zn=kf(t,[(j,2.75),(j+.8,1.55)])+y_*.5; f=(t-j-.8)*1.35; s_=f%1; zb=1.7*4*s_*(1-s_) if t>j+.8 and t<go-.05 else 0; sq=.22*math.exp(-s_*7)*(t>j+.8)*(t<go); xn=.35+.3*mt
        ri=ss(t,go+.5,go+.8); nubecita(xn,-.1,zn-.25*sq,rz=0,boca=max(.95*hn,.35+.2*mt),feliz=1,gris=0,sq=sq,ojos=ojo(t,.7) if t<j+.8 else .30,ris=.3)
        bou(t,X-.3,rz=.36,hop=en(t,e["arc"]+.3,j),rie=ss(t,j+1.2,j+1.5),sor=.7*en(t,e["arc"]+.2,T["b7"]),p=pose(t,[(e[4],FEL),(e["arc"]+.5,ARR),(T["b7"]+.8,ARR),(T["c3"],FEL)]),mira=(.12,.0),dcab=(-.12*(1-mt),0,0))
        if t<j+.8: u=ss(t,j+.3,j+.8); cop(t,1.75-1.1*u,.1-.2*u,2.0*u+1.2*sin(pi*u),hop=en(t,e["arc"]+.4,j)*1,dcab=(-.2*(1-u),0,0))
        elif t<go: cop(t,xn,-.1,zn+.30+zb-.2*sq,rz=-.1+0*f,sor=0,boca=.55,br=((-.3,2.2+.4*sin(t*9),0),(-.3,-2.2-.4*sin(t*9),0)),pi_=(-.7*(zb>.4),-.7*(zb>.4)),dorej=(-.5*(s_<.5)+.4*(s_>.5),)*2,ry=0)
        else: cop(t,xn,-.1,zn+.32,rz=-.1,rie=ri,sor=.7*(1-ri),pi_=(-1.3,-1.3))
        g=GOT[0]; u=lo((t-go+.35)/.35); g.location=(X-.3+.15,-.95,4.4-2.0*u) if go-.35<t<go else (0,0,-90); g.scale=(2.4,)*3
        cama((-.1,-9.2-1.5*a,1.95+.3*a),(-.1,0,1.80+.45*a),40-2*a)
