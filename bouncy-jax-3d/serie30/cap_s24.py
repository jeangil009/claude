PX=lambda i:-2.35+1.12*i
PZ_=lambda i:.30+.16*i
def salta(t,L,x0,z0,h=.75):                                    # L: [(t,i)] cae en la estrella i
    x,z,pa=x0,z0,None
    for a,i in L:
        u=(t-(a-.42))/.42; X1,Z1=PX(i),PZ_(i)+.12
        if u>=1: x,z,pa=X1,Z1,a
        elif u>0: return x+(X1-x)*ss(u,0,1),z+(Z1-z)*u+h*4*u*(1-u),0,1
        else: break
    return x,z,(.12*reb(t-pa,3.2,6) if pa else 0),0
def cuadro(t):
    hb,hc,r_,oj,oc=todo(t); e=E; cielo_noche(1)
    def suelo(k=1): pass
    if t<e[2]:                                               # sobre una nube, llega la estrellita
        for i in range(9): q=NUB[i%7]; 
        for i in range(7): NUB[i].location=(-4.2+1.45*i,.55+.35*(i%2),-.75+.05*sin(t+i)); NUB[i].scale=(1.05,)*3
        an=1-ss(t,1.3,1.6); x=kf(t,[(.1,-7.5),(1.6,-1.7)]); b=T["b0"]; pg=(1-ss(t,b+d["b0"]-.1,b+d["b0"]+.3))*(1-an); l=e["lle"]; u=ss(t,l,l+1.0); pos=lambda q:(6-5.0*ss(q,l,l+1.0),-.2,5.6-2.9*ss(q,l,l+1.0)+.8*sin(pi*ss(q,l,l+1.0))+.08*sin(q*2.4)); p=pos(t); s=en(t,l+.4,T["b3"]+.3); k=(1-pg)*ss(t,l,l+.6)
        if t>l: lucero(*p,rz=-.15,ry=2*pi*u,boca=.35+.3*abs(sin(t*3))*en(t,T["c0"],e[2]),s=1.25,luz=26); (estela(t,pos,18) if t<l+1.6 else None)
        bou(t,x,-.3,.02,rz=.42*(1-pg*.9)+.45*an,anda=an,sor=.8*s,mira=(.14*(1-pg),.10-.26*k),dcab=(-.18*k,.05*k,0),p=pose(t,[(1.6,FEL),(T["b1"]-.1,FEL),(T["b1"]+.2,SEN),(l+.4,SEN),(l+.7,ARR)])); cop(t,2.55,-.3,.02,rz=-.5,sor=.5*s,dcab=(-.25*k,.1*k,0),hop=.7*en(t,T["c0"]-.1,T["c0"]+d["c0"])); chis(t,.95,-.8,.02,rz=-.1,sor=.5*s,dcab=(-.25*k,0,0)); a=1-ss(t,.1,1.4); cama((.35,-8.9,2.05),(.35,0,1.80+2.2*a),40)
    else:
        for i in range(3): NUB[i].location=(-4.9-1.3*i,.5+.3*i,-.72+.05*sin(t+i)); NUB[i].scale=(1.05,)*3
        NUB[3].location=(5.6,1.2,.35); NUB[4].location=(-3.2,2.6,-.9); NUB[4].scale=NUB[3].scale=(1.0,)*3
        if t<e[3]:
            c_=e["cam"]; on=[ss(t,c_+.22*i,c_+.22*i+.3) for i in range(6)]; u=lo((t-c_)/1.5); lx=PX(0)+(PX(5)-PX(0))*u if t<c_+1.5 else PX(5)-1.0*ss(t,c_+1.6,c_+2.6); lz=1.0+PZ_(5*u)+.55*(1 if t<c_+1.5 else 1+.8*ss(t,c_+1.6,c_+2.6))
            for i in range(6): pisa(t,i,PX(i),-.1,PZ_(i),1 if i<5 else 0,0,on[i]*(1+.3*reb(t-c_-.22*i-.2,3,4)*(t>c_+.22*i+.2))+.001)
            lucero(lx,-.35,lz,rz=.3*(u<1)-.2*(u>=1),boca=.4,s=1.15,ry=.25*sin(t*3)); (estela(t,lambda q:(PX(0)+(PX(5)-PX(0))*lo((q-c_)/1.5),-.3,1.5+PZ_(5*lo((q-c_)/1.5))),16) if c_<t<c_+1.8 else None)
            s=en(t,c_+.2,T["b4"]+.6); bou(t,-4.0,-.25,.0,rz=.60,sor=.6*s,p=pose(t,[(e[2],SEN),(c_+.5,ARR),(T["b5"]-.1,ARR),(T["b5"]+.2,SEN)]),mira=(.16,.05)); cop(t,-4.85,-.95,-.03,rz=.6,sor=.5*s); chis(t,-3.05,-.95,-.05,rz=.5,hop=.8*en(t,T["d0"]-.1,T["d0"]+d["d0"])); cama((-.95,-11.3,2.35),(-.95,0,1.98),40)
        elif t<e[4]:
            LB=[(e["s1"],0),(e["s2"],1),(e["s3"],2),(T["b10"]+.3,3)]; LC=[(e["s2"]+.55,0),(T["c1"]+.4,1),(T["b10"]+.5,2)]; LD=[(e["s3"]+.6,0) if False else (e["sd"]+.55,3),(T["b10"]+.2,4)]
            xb,zb,qb,vb=salta(t,LB,-4.0,0,.42); xc,zc,qc,vc=salta(t,LC,-4.85,-.03); xd,zd,qd,vd=salta(t,LD,-3.05,-.05,1.7); ca=en(t,e["cas"],T["c2"]+d["c2"]-.1,.15); s=en(t,e["cas"],T["b9"]+.8)
            hu_=lambda i:.10*max([math.exp(-4*(t-a))*(t>=a) for L in(LB,LC,LD) for a,j in L if j==i]+[0])
            for i in range(6): pisa(t,i,PX(i),-.1,PZ_(i),1 if i<5 else 0,hu_(i))
            lucero(PX(5)-.6+.1*sin(t),.2,2.75+.08*sin(t*2.2),rz=-.35,boca=.35,s=1.1)
            fl=lambda v:BA(.5+1.6*v)
            bou(t,xb,-.1,zb,rz=.50-1.05*en(t,e["cas"]+.05,T["b10"]-.1,.25),dsq=qb,sor=.8*s,p=pose(t,[(e[3],SEN),(e["s1"]-.4,FEL),(e["s1"]-.2,ARR),(e["s3"]+.2,ARR),(T["c1"],FEL),(e["cas"]+.2,SEN),(T["b10"],ARR)]),mira=(.12,.10)); f=sin(t*15); cop(t,xc,-.55-.4*(xc<-4),zc,rz=.35*(1-ca),ry=.30*sin(t*9)*ca,br=((-.3,1.5+.9*f*ca,0),(-.3,-1.5+.9*f*ca,0)) if ca>.3 or vc else BA(.5),dsq=qc,sor=.7*ca,dorej=(-.4*vc+.5*ca,)*2,anda=0); chis(t,xd,-.55,zd,rz=.35-.7*(xd>PX(2)),dsq=qd,alas=.35+(.9+.7*sin(t*30))*vd,br=BA(.5+1.6*vd),ry=0); cama((-.95,-11.3,2.55),(-.95,0,2.20),40)
        else:                                                # la ultima esta apagada
            P=e["preg"]; q_=ss(t,P,P+.4); so=en(t,e["sop"],e["sop"]+.9,.12); 
            for i in range(6): pisa(t,i,PX(i),-.1,PZ_(i),1 if i<5 else .0,0)
            lucero(PX(5)+.55,.5,2.95+.08*sin(t*2.2),rz=-.35,boca=.12,feliz=-.4*(1-q_),s=1.1); s=en(t,e[4]+.2,T["b11"]+.5); pg=pregunta(t,P,rz=.50); mi=pg.pop("mira"); g=1-q_; pg["dcab"]=(.10*g,pg["dcab"][1]+.05*g,0)
            bou(t,PX(3)-.9,-.05,PZ_(2.3)+.12,mira=(mi[0]+.04*g,mi[1]+.08*g),sor=.5*s,p=pose(t,[(e[4],ARR),(T["b11"]+.5,SEN),(T["d3"],SEN),(T["d3"]+.3,CAR),(P,CAR),(P+.4,PEN)]),**pg); cop(t,PX(1)-.35,-.45,PZ_(1)+.12,rz=.45-.35*q_,dcab=(-.05,.1,0)); chis(t,PX(4),-.45,PZ_(4)+.12,rz=.75-.6*q_,boca=max(.95*hab("d",t),.45*so),dcab=(.20*g+.08*so,0,0),feliz=1-1.3*ss(t,T["d3"]-.1,T["d3"]+.3))
            if so>.1:
                for i,q in enumerate(HUM[:7]): v=(t*2.2+i/7)%1; q.location=(PX(4)+.45+.75*v,-.65+.2*sin(i*2),PZ_(4)+.80-.30*v); q.scale=((.12+.3*v)*(1-v)*so+.001,)*3
            z=ss(t,P+.2,e["fin"]+2); cama((.35+.05*z,-9.0+.7*z,2.55),(.35,0,2.20),40)
