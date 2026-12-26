TX_=lambda k:-2.55+.85*k
def brincos(t,L,x0):                                            # salta de tabla en tabla y cae justo en cada nota
    x=x0; z=0; pa=None
    for a,k in L:
        l=.34; u=(t-(a-l))/l; X1=TX_(k)
        if u>=1: x=X1; pa=a
        elif u>0: x=x+(X1-x)*ss(u,0,1); z=.60*4*u*(1-u); break
        else: break
    return x,z,(.13*reb(t-pa,3.2,6) if pa else 0)
def notas_(t,L):
    for i,(a,k) in enumerate(L[-10:]):
        w=t-a
        if 0<w<1.2 and i<len(HUM): q=FIJ[i]; q.location=(TX_(k)+.15*sin(w*5),-1.2,.6+1.5*w); q.scale=(1.9*(1-w/1.2)*min(1,w*8)+.001,)*3
def cuadro(t):
    hb,hc,r_,oj,oc=todo(t); e=E; ZP=.37
    if t<e[2]:
        X=-1.75; an=1-ss(t,1.3,1.6); x=kf(t,[(.1,-8.0),(1.6,X)]); b=T["b0"]; pg=(1-ss(t,b+d["b0"]-.1,b+d["b0"]+.3))*(1-an); s0=e["sale"]; o=ss(t,s0,s0+.25); m=en(t,1.7,s0,.1)*(sin(t*4)>-.2); s=en(t,s0+.05,s0+1.2); mochila(.35,-.25,.06*abs(sin(t*13))*m,.10*m*abs(sin(t*9))+1.0*o,.05*sin(t*26)*m-.0,ry=.08*sin(t*17)*m); up=ss(t,s0+.05,s0+.5); fl=ss(t,T["b2"]-.2,T["b2"]+.4)
        if t>s0: pajarito(t,.35,-.30,.60+.62*up+.9*fl+.08*sin(t*5)*fl+.10*reb(t-s0-.5,2.5,3)*(t>s0+.5),rz=-.15,boca=abs(sin(t*13))*en(t,s0+.4,s0+1.1),ale=.9*fl+.7*en(t,s0,s0+.6),s=1.15)
        bou(t,x,-.1,rz=.42*(1-pg*.9)+.45*an,anda=an,p=pose(t,[(1.6,FEL),(s0,SEN),(s0+.25,ARR),(T["b2"]-.1,ARR),(T["b2"]+.2,FEL)]),mira=(.15*(1-pg),.12),sor=.8*s); chis(t,1.45,-.5,rz=-.45,sor=.6*s,hop=.5*en(t,T["b1"]+.6,e[2]+1)); cop(t,2.6,-.05,rz=-.5,sor=.6*s); a=1-ss(t,.1,1.4); cama((.35,-8.5,1.95),(.35,0,1.70+2.6*a),40)
    else:
        rio(t); puente(t,PIS); P=e["preg"]; Yp=-.05; PJx=(-.2,.75,2.55)
        if t<e[3]:
            k1=ss(t,T["b5"]-.9,e["p1"]); xb,zb,qb=brincos(t,[(e["p1"],0),(e["p1"]+.35,1)],-4.15); xc,zc,qc=brincos(t,[(e["p2"],4)],3.95); xd,zd,qd=brincos(t,[(e["p3"],2)],-4.3+.0); xe=kf(t,[(e[2],-7.5),(e[2]+.7,-4.15)]) if t<e["p1"]-.34 else xb; tb=1 if t>=e["p1"] else 0; an=1-ss(t,e[2]+.6,e[2]+.75)
            on=lambda x,z,a:z+ZP*ss(t,a-.34,a-.1); s=en(t,e["p1"],e["p1"]+.7); bou(t,xe,Yp,on(xe,zb,e["p1"]),rz=.45-.25*tb+.3*an,anda=an,dsq=qb,p=pose(t,[(e[2],FEL),(T["b4"]-.2,SEN),(T["b4"]+.8,SEN),(e["p1"],ARR),(T["b6"]-.1,FEL),(T["b6"]+.2,ARR)]),mira=(.14,.10),sor=.5*s); cop(t,xc,Yp-.1,on(xc,zc,e["p2"])+0,rz=-.6+.25*ss(t,e["p2"]-.3,e["p2"]),dsq=qc,br=BA(.4+1.6*min(1,zc*3)),dorej=(-.4*min(1,zc*3),)*2,hop=0); xd2=xd if t>e["p3"]-.34 else kf(t,[(e[2]+.2,-8.6),(e[2]+1.0,-5.35),(e["p3"]-.9,-5.35),(e["p3"]-.36,-4.2)]); chis(t,xd2 if t<e["p3"]-.34 else brincos(t,[(e["p3"],2)],-4.2)[0],-.55 if t<e["p3"]-.34 else -.35,on(xd,zd,e["p3"]),rz=.35-.3*ss(t,e["p3"]-.3,e["p3"]),dsq=qd,alas=.4+1.1*min(1,zd*3),hop=.5*(1-ss(t,e["p3"]-.6,e["p3"]-.34)),br=BA(.5+1.5*min(1,zd*3))); L=PIS[:4]
        elif t<e[4]:
            m1,ml,m2=e["m1"],e["mal"],e["m2"]; LL=NOT1+NOT2; xc,zc,qc=brincos(t,LL,TX_(5)); err=en(t,ml,T["b8"]+.4); s=en(t,ml+.05,ml+.5); mu=en(t,m1,ml-.2)+en(t,m2,T["d0"]); bt=sin(t*2*pi*1.11); bou(t,-3.80,Yp+.0,rz=.62,p=pose(t,[(e[3],SEN),(m1,FEL),(ml,FEL),(ml+.2,CAR),(T["b9"]-.1,CAR),(T["b9"]+.1,FEL),(T["b10"]-.1,FEL),(T["b10"]+.1,ARR)]),mira=(.16,.10),dcab=(0,.14*bt*mu,.08*bt*mu)); chis(t,3.80,-.35,rz=-.65,dcab=(0,.22*bt*mu,.12*bt*mu),br=BA(.6+.9*(.5+.5*bt)*mu+1.2*en(t,T["d0"],T["b10"]+1)),hop=.7*en(t,T["d0"],T["b10"]+1),boca=max(.95*hab("d",t),.15+.35*mu*abs(bt)))
            cop(t,xc,Yp-.10,ZP+zc,rz=-.12,dsq=qc,br=BA(.4+1.7*min(1,zc*3)+.8*err,-.4),dorej=(-.4*min(1,zc*3)+.7*err,)*2,feliz=1-1.6*err,sor=.7*s); L=NOT1 if t<m2-.3 else NOT2
        else:
            q_=ss(t,P,P+.4); pg=pregunta(t,P,rz=.45); mi=pg.pop("mira"); bou(t,-2.65,Yp,ZP,mira=mi,p=pose(t,[(e[4],SEN),(P,SEN),(P+.4,PEN)]),**pg); cop(t,TX_(3),Yp-.1,ZP,rz=-.3+.2*q_); chis(t,TX_(5)+.1,-.2,ZP,rz=-.4+.3*q_,dcab=(0,.12*sin(t*2),0)); g=.5+.5*sin(t*5); TMT[6].node_tree.nodes["Principled BSDF"].inputs["Emission Strength"].default_value=.1+.8*g; L=[]
            for i,q in enumerate(FIJ[:6]): v=(t*.6+i/6)%1; q.location=(TX_(6)+.3*sin(i*2.4),-1.0,.6+1.3*v); q.scale=(1.4*(1-v)*v*4+.001,)*3
        notas_(t,L); pajarito(t,3.2 if t>=e[2] else 0,-.92,1.45+.0,rz=-.35,boca=0,ale=0,s=.95,cab=.12*sin(t*3)); z=ss(t,P+.2,e["fin"]+2) if t>=e[4] else 0; ci=ss(t,e[4],e[4]+.1); cama((-.15,-10.7+(1.1+.5*z)*ci,2.25),(-.15,0,1.52+.20*ci),40)
