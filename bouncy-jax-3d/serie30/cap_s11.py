def cuadro(t):
    hb,hc,r_,oj,oc=todo(t); e=E; X=-1.5; C3=2.25; D3=.45
    if t<e[2]:
        an=1-ss(t,1.3,1.6); x=kf(t,[(.1,-7.5),(1.6,X)]); xd=kf(t,[(.4,-9.6),(1.9,D3)]); ad=1-ss(t,1.7,1.95); b=T["b0"]; pg=(1-ss(t,b+d["b0"]-.1,b+d["b0"]+.3))*(1-an); aj=en(t,T["d0"],T["b2"]); am=en(t,T["d1"]-.1,e[2]+1)
        bou(t,x,rz=.42*(1-pg*.9)+.45*an,anda=an,p=pose(t,[(1.6,FEL),(T["b1"]-.1,FEL),(T["b1"]+.2,CAR),(T["b2"]-.1,CAR),(T["b2"]+.2,FEL)]),mira=(.14*(1-pg),.12+.12*aj),dcab=(.14*aj,.10*aj+.22*sin(t*7)*en(t,T["b1"]+.5,T["b1"]+1.6),0))
        chis(t,xd,-.25,rz=-.55*(1-pg)-.15*pg+.9*ad*(1-pg),hop=.8*am+.5*ad,dcab=(-.20*aj,0,.14*sin(t*2)*aj),alas=.4); cop(t,C3,.1,rz=-.5); a=1-ss(t,.1,1.4); cama((.35,-8.6,1.9),(.35,0,1.66+2.6*a),40)
    elif t<e[3]:                                             # lo imita en todo
        v,s=e["vu"],e["sa"]; o=e["or"]; L=.40; im=en(t,e[2]+.1,v-.1); f=lambda q:sin((q-e[2])*2*pi*.62); g1=gira(t,v,v+1.0); g2=gira(t,v+L,v+L+1.1); ma=en(t,v+1.5,s-.05); j1=brinco(t,s,.75,.55); j2=brinco(t,s+L,.95,.65); oo=en(t,o,e[3]+1); w=t*2*pi*2.2
        q=lambda a:mezc(FEL[0],ARR[0],a),mezc
        A1=lo(.5+.6*f(t))*im; PB=(((-.2,.4+2.0*A1,0),(-.2,-.4-2.0*(im-A1),0)),FEL[1]); A2=lo(.5+.6*f(t-L))*im
        bou(t,X,0,j1,rz=.24-g1,p=mezc(PB[0],ARR[0],min(1,j1*4)) and (mezc(PB[0],ARR[0],min(1,j1*4)),mezc(PB[1],ARR[1],min(1,j1*4))),dcab=(0,.22*f(t)*im,.12*f(t)*im),dsq=.10*reb(t-s-.55)*(t>s+.55)-.10*sin(pi*lo((t-s)/.55)),mira=(.18*(1-im),.14),rie=.7*oo)
        chis(t,D3,-.25,j2+.04*abs(sin(t*9))*ma,rz=-.10-g2,br=BA(.4+2.0*lo((t-s-L)*5)*(j2>0)) if t>v else ((-.35,.4+1.9*A2,0),(-.35,-.4-1.9*(im-A2),0)),dcab=(.10*ma*sin(t*8),.22*f(t-L)*im+.25*ma*cos(t*8),.16*f(t-L)*im),orej=(.8*sin(w-.8)*oo,)*2,ojos=.45 if ma>.5 else ojo(t,.6),alas=.35+.9*(j2>0),dsq=.10*reb(t-s-L-.65)*(t>s+L+.65),sor=.5*(j2>0),rie=.5*oo)
        if ma>.1:
            for i,g in enumerate(FIJ[:4]): a=t*5+i*pi/2; g.location=(D3+.55*cos(a),-.35+.45*sin(a),1.95+.05*sin(a*2)); g.scale=(1.1*ma,)*3
        cop(t,C3-.3*oo,.1-.2*oo,rz=-.5+.25*oo,rie=.6*max(en(t,v+.3,s),oo),dorej=(1.0*sin(w)*oo,)*2,hop=.6*en(t,T["c0"],T["c0"]+d["c0"])); cama((.35,-8.3,1.85),(.35,0,1.62),40)
    elif t<e[4]:                                             # la promesa
        b=T["b7"]; k=ss(t,e[3]+.1,e[3]+.7); h=en(t,b,e[4]+1); bou(t,X+.35*k,-.05,rz=.36+.05*k,p=pose(t,[(e[3],SEN),(T["b6"]+.6,SEN),(T["b6"]+1.0,APR),(b-.1,APR),(b+.3,ARR),(T["c2"]-.1,ARR),(T["c2"]+.3,FEL)]),mira=(.12,.24),dcab=(.18*(1-h),.16,.06)); chis(t,D3-.05,-.25,rz=-.55,dcab=(-.24,0,.10*sin(t*2)),hop=.8*h,ris=0,sor=.0); cop(t,C3-.35*ss(t,T["c2"]-.2,T["c2"]+.2),-.05,rz=-.62,hop=.7*en(t,T["c2"],T["c2"]+d["c2"]))
        for i,q in enumerate(FIJ[:10]): v=(t*.45+i/10)%1; q.location=(-.2+1.5*sin(i*2.4),-1.0,1.0+2.0*v); q.scale=(1.2*h*(1-v)*v*4+.001,)*3
        cama((.2,-7.3,1.8),(.2,0,1.58),40)
    else:                                                    # la pancita
        r1=en(t,e["ru"],e["ru"]+.9,.1); r2=en(t,e["ru2"],e["ru2"]+.7,.1); r=max(r1,r2); s=en(t,e["ru"]+.1,T["b8"]+1.0); P=e["preg"]; pg=pregunta(t,P,rz=.36); mi=pg.pop("mira"); ab=en(t,e["ru2"],P); pg["dcab"]=(.16*ab,pg["dcab"][1],0); pt=en(t,T["d3"]-.2,DUR+9)
        bou(t,X,sor=.7*s,mira=(mi[0]+.06,mi[1]+.14*ab),p=pose(t,[(e[4],FEL),(e["ru"],FEL),(e["ru"]+.25,ARR),(T["c3"],ARR),(T["b9"]-.2,SEN),(T["b10"],SEN),(T["b10"]+.3,CAR),(P,PEN),(P+.6,PEN)]),**pg)
        chis(t,D3,-.25,rz=-.35+.3*ss(t,P,P+.4),dsq=.07*sin(t*38)*r,dcab=(.30*max(r,.5*ab)*(1-pt),0,.05*sin(t*40)*r),br=((-1.0,-.35,0),(-1.0,.35,0)) if t>e["ru2"] else BA(.4+.9*r1),sor=.5*r1,alas=.3); cop(t,C3,rz=-.5+.35*ss(t,P,P+.4),sor=.7*s,br=BA(1.5,-.5) if T["c3"]-.1<t<T["c3"]+d["c3"]+.2 else BA(.4),dcab=(0,.25*sin(t*8)*en(t,T["c3"],T["c3"]+d["c3"]),0))
        cl=en(t,e["ru2"]-.2,T["b10"]+.2,.5); z=ss(t,P+.2,e["fin"]+2); cama((.35,-8.2+1.0*cl+.9*z,1.85-.15*cl),(.35,0,1.62-.12*cl),40)
