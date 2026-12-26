exec("PX=lambda i:-2.35+1.12*i\nPZ_=lambda i:.30+.16*i")
def lluevegris(t,k):                                           # lluvia de la tormenta
    for i,g in enumerate(GOT[:50]): u=(t*2.0+(sin(i*12.9898)*43758.5453)%1)%1; g.location=(-5.5+11*((i*7)%50)/49-1.2*u,-.8+2.5*((i*3)%10)/10,5.6-6.2*u) if i<50*k else (0,0,-90); g.scale=(.8,.8,2.2)
def cuadro(t):
    hb,hc,r_,oj,oc=todo(t); e=E
    if t<e[2]:                                               # le cantan a la ultima estrella
        cielo_noche(1); pr_=e["pre"]; k=ss(t,pr_,pr_+.35); an=1-ss(t,1.3,1.6)
        for i in range(3): NUB[i].location=(-4.9-1.3*i,.5+.3*i,-.72); NUB[i].scale=(1.05,)*3
        NUB[3].location=(5.6,1.2,.35); NUB[4].location=(-3.2,2.6,-.9); NUB[3].scale=NUB[4].scale=(1,)*3
        for i in range(6): pisa(t,i,PX(i),-.1,PZ_(i),1 if i<5 else k,0,1+(.35*reb(t-pr_,3,3) if i==5 and t>pr_ else 0))
        ca=en(t,T["b2"]-.1,pr_); bt=sin(t*2*pi*1.6); b=T["b0"]; pg=1-ss(t,b+d["b0"]-.1,b+d["b0"]+.3); s=en(t,pr_+.05,e[2]+1); lucero(PX(5)+.55,.5,2.95+.08*sin(t*2.2),rz=-.35,boca=.15+.6*ca*abs(bt)+.3*k,s=1.1,ry=.25*bt*ca)
        bou(t,PX(3)-.9,-.05,PZ_(2.3)+.12,rz=.45*(1-pg*.9),mira=(.12*(1-pg),.12),sor=.7*s,dcab=(0,.12*bt*ca,.10*bt*ca),p=pose(t,[(b,FEL),(T["b1"],FEL),(T["b1"]+.3,SEN),(T["b2"],FEL),(pr_,FEL),(pr_+.2,ARR)])); cop(t,PX(1)-.35,-.45,PZ_(1)+.12,rz=.45,dcab=(0,.14*bt*ca,.10*bt*ca),br=BA(.6+.8*ca),hop=.6*s); chis(t,PX(4),-.45,PZ_(4)+.12,rz=.45,dcab=(0,-.14*bt*ca,.10*bt*ca),br=BA(.6+.8*ca),hop=.6*s)
        if ca>.2:
            for i in range(6): v=(t*.6+i/6)%1; q=NOTA[i]; q.location=(-1.2+3.6*v+.5*sin(i*2),-1.1,2.1+.5*sin(i*2.4)+.6*v); q.scale=(.75*sin(pi*v)*ca+.001,)*3
        (chispas(t,pr_+.05,(PX(5),-.7,1.3),24,2.6,1.4,1.2) if t>pr_ else None); a=1-ss(t,.1,1.4); cama((.35,-9.9,2.6),(.35,0,2.28+2.0*a),40)
    else:
        S3=t>=e[3]; S4=t>=e[4]; S5=t>=e[5]; so=ss(t,e["sop"],e["sop"]+.4) if S3 else 0; vel=.4+2.6*max(0,t-e["sop"]) if S3 else 0; g=(ss(t,e["tor"]-.0,e["tor"]+.7) if S4 and not S5 else 0); g=g if not S5 else .9*(1-ss(t,e[5],e[5]+.9)); ola=1 if not S3 else 1+.6*so+(2.6*g if S4 else 0)
        marnubes(t,(2.6*(t-e["sop"]) if S3 and t>e["sop"] else 0) if not S5 else .3*t,ola,gris=.85*g); rock=(.045*sin(t*1.7)+(.20*sin(t*3.1)*g if S4 and not S5 else .03*so*sin(t*3))); zb=-.08+.07*sin(t*1.9)+(.30*sin(t*3.1+1)*g if S4 and not S5 else 0); BX=.45
        def abordo(x,y,h=.72): y+=.12; return BX+x*cos(rock)+h*sin(rock),y,zb+h*cos(rock)-x*sin(rock)
        if not S3:                                           # ven el mar y se suben
            e2=e[2]; su=e["sub"]; in_=ss(t,T["b5"]-.5,T["b5"]+.5); BX=.45+7*(1-in_); barco(t,BX,.2,zb,ry=rock,vel=.3); L=[(su,-1.05),(su+.35,.15),(su+.6,1.28)]; Y=[]
            PLX=(-4.05,-3.35,-2.75)
            for i in range(2): NUB[i].location=(-4.6+1.9*i,.4,-.70); NUB[i].scale=(1.15,)*3
            def sube(i,x0): a,xb=L[i]; u=lo((t-a)/.55); p=abordo(xb,-.0-.05*i); return (x0+(p[0]-x0)*ss(u,0,1),-.35+(p[1]+.35)*u,.0+(p[2])*u+1.1*4*u*(1-u)*.6,u)
            s=en(t,e2+.2,T["b4"]+.8); x,y,z,u=sube(0,-2.35); bou(t,x,y,z,rz=.55-.2*u,sor=.7*s,p=pose(t,[(e2,ARR),(T["b5"],ARR),(T["b5"]+.3,SEN),(su,FEL),(su+.2,ARR),(su+.7,FEL)]),mira=(.14,.10)); x2,y2,z2,u2=sube(2,-3.75); x3,y3,z3,u3=sube(1,-3.05); cop(t,x2,y2,z2,rz=.6-1.0*u2,sor=.4*s,br=((-2.4,-.5,0),(-.3,-.4,0)) if t>T["c1"]-.1 else BA(.5+1.4*sin(pi*u2)),feliz=1); chis(t,x3,y3-.25*(1-u3)-.12,z3,rz=.5-.4*u3,alas=.35+.9*sin(pi*u3)*abs(sin(t*30)),sor=.5*s); cama((-.35,-10.4,2.45),(-.35,0,2.05),40)
        else:
            barco(t,BX,.2,zb,ry=rock,vel=.4+.9*so if not S5 else .2); vu=e["vue"]; w=t-vu if S4 else -1; P=e["preg"]; s=en(t,e["tor"]+.1,vu+1.4) if S4 and not S5 else 0
            if not S4:
                n=ss(t,e["nub"],e["nub"]+.8); nubecita(-7+3.35*n+.15*sin(t*1.4),.2,2.75+.10*sin(t*2),rz=.65,boca=.25+.45*so,feliz=.9*(1-so),s=1.0,sq=-.08*so*abs(sin(t*4)))
                if so>.1:
                    for i,q in enumerate(HUM[:12]): v=(t*1.6+i/12)%1; q.location=(-3.0+2.6*v,-.1+.3*sin(i*2),2.6+.35*sin(i*1.7)*v); q.scale=((.18+.55*v)*(1-v)*so+.001,)*3
            elif not S5: lluevegris(t,g)
            fa=ss(t,e[4],e[4]+.3) if S4 else 0
            px=abordo(-1.05,.06); bou(t,*px,rz=.40 if not S4 else .30,ry=rock*.6,sor=max(.5*en(t,e["nub"]+.4,T["b7"]+.5)*(not S4),.8*s),mira=((-.16 if False else .12),.10),p=pose(t,[(e[3],SEN),(e["sop"],FEL),(e["sop"]+.4,ARR),(e[4],ARR),(e[4]+.3,APR)] if not S5 else [(e[5],APR),(T["b12"]-.1,APR),(T["b12"]+.3,FEL),(T["b13"],CAR),(P,SEN),(P+.4,PEN)]),**({} if not S5 else {})) if not S5 else None
            if S5: q_=ss(t,P,P+.4); pg=pregunta(t,P,rz=.36); mi=pg.pop("mira"); bu=en(t,T["c3"]+.3,P+.0,.2); pg["dcab"]=(0,pg["dcab"][1]+.45*sin(t*3)*bu,0); bou(t,*px,ry=rock*.6,mira=mi,p=pose(t,[(e[5],APR),(T["b12"]-.1,APR),(T["b12"]+.3,FEL),(T["b13"],CAR),(P-.2,CAR),(P+.4,PEN)]),**pg)
            pc=abordo(1.28,.0); cop(t,*pc,rz=-.45 if not S5 else -.35+.2*ss(t,P,P+.4),ry=rock*.6,sor=.8*s,br=((-2.4,-.5,0),(-.3,-.4,0)) if not S4 and so<.5 else BA(1.7,-.8) if s>.4 else BA(.6),dorej=(-.35*so*(not S4)+.4*s,)*2,hop=.6*en(t,T["c3"]-.1,T["c3"]+d["c3"]) if S5 else 0)
            if not S5:
                pd=abordo(.20,-.12); u=max(0,w); xd=pd[0]+(3.2*u*u*.9 if u else 0); zd=pd[2]+(1.7*u if u else 0)+.5*sin(u*4); chis(t,xd,pd[1],zd,rz=.05,ry=rock*.6+(.9*u if u else 0),alas=.35+(.9+.7*sin(t*30))*(u>0)+.4*so*(not S4),sor=.8*s,hop=.5*en(t,T["d1"]-.1,T["d1"]+d["d1"])*(not S4),br=BA(2.0,-.3) if u>0 or s>.4 else BA(.6+1.2*so),ojos=1)
            z=ss(t,P+.2,e["fin"]+2) if S5 else 0; cama((-.05+.40*(S4),-10.0+.7*z,2.45),(-.05+.40*(S4),0,2.08),40,tiembla=.03*g*(S4 and not S5),t=t)
