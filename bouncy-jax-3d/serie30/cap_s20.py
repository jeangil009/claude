TX_=lambda k:-2.55+.85*k
CAC=(((-.2,2.3,0),(-.2,-2.3,0)),((0,.9,0),(0,-.9,0)))
def bosque(t,ab=0,ri=0):                                       # cuatro arboles cierran el camino; ab los separa
    arbolcara(t,1,-.75-1.55*ab,2.2,ri); arbolcara(t,2,1.05-.0*ab+1.55*ab,2.3,ri); arbolcara(t,0,-2.9-.7*ab,2.6,ri,1.15); arbolcara(t,3,3.1+.8*ab,2.6,ri,1.12); arbolcara(t,4,.2,4.4+0*ab,ri,1.3) if ab<.02 else arbolcara(t,4,5.4,4.4,ri,1.3); arbolcara(t,5,-5.1,3.6,ri,1.25)
def cuadro(t):
    hb,hc,r_,oj,oc=todo(t); e=E; X=-1.75; C3=2.45; D3=.35
    if t<e[2]:
        ZP=.37; rio(t); puente(t,PIS); n_=e["nota"]; sg=e["ca"]; c3=T["b3"]; go=ss(t,c3+.2,e[2]); an=1-ss(t,1.3,1.6); b=T["b0"]; pg=(1-ss(t,b+d["b0"]-.1,b+d["b0"]+.3))*(1-an); x=kf(t,[(.1,-8.5),(1.6,-2.65)])+3.6*go; vu=ss(t,sg-.1,n_); px=3.2+(TX_(6)-3.2)*vu; pz=1.45+(.42-1.45)*vu+.6*sin(pi*vu); s=en(t,n_,T["b2"]+.6)
        pajarito(t,px,-.92+.72*vu,pz,rz=-.45,boca=abs(sin(t*13))*en(t,sg-.3,n_+.4),ale=.9*en(t,sg-.1,n_,.1),s=.95); aw=en(t,c3+.2,e[2]+1); bou(t,x,-.05,ZP if t>1.0 else ZP*ss(t,.6,1.0),rz=.45*(1-pg*.9)+.4*max(an,aw),anda=max(an,aw),p=pose(t,[(1.6,FEL),(T["b1"]-.1,SEN),(sg,SEN),(n_,ARR),(c3+.2,FEL)]),mira=(.15*(1-pg),.10),sor=.6*s); cop(t,TX_(3)+3.4*go,-.15,ZP,rz=-.3+1.2*aw,anda=aw,hop=.6*s,feliz=.2); chis(t,TX_(5)+.1+3.2*go,-.25,ZP,rz=-.4+1.3*aw,hop=.6*max(s,aw))
        if 0<t-n_<1.3: chispas(t,n_,(TX_(6),-.6,.8),24,2.6,1.4,1.2)
        a=1-ss(t,.1,1.4); cama((-.05+.6*go,-9.3,2.1),(-.05+.6*go,0,1.6+2.8*a),40)
    elif t<e[4]:
        if t<e[3]: ab,ri=0,0; 
        else: ri=max(en(t,T["b7"]+.5,T["d0"]+d["d0"]),en(t,e["cara"]+.6,T["d1"]+d["d1"]+.2)); ab=.5*ss(t,e["ab"],e["ab"]+.9)
        bosque(t,ab,ri); an=1-ss(t,e[2]+.7,e[2]+.95) if t<e[3] else 0; off=-5.0*(1-ss(t,e[2],e[2]+.9)) if t<e[3] else 0; ra=en(t,T["b7"],T["d0"]+d["d0"]) if t>=e[3] else 0; ca=en(t,e["cara"],e["ab"]+.2,.15) if t>=e[3] else 0; q=int((t-e.get("cara",0))/.45); cq=en(t,T["d1"]-.1,T["d1"]+d["d1"]+.2) if t>=e[3] else 0; s=en(t,e["ab"]+.1,T["b9"]+.7) if t>=e[3] else 0; lk=en(t,T["b10"]-.1,e[4]+1) if t>=e[3] else 0
        P_=[(e[2],FEL),(T["b4"]-.1,FEL),(T["b4"]+.1,ARR),(T["b5"]-.1,ARR),(T["b5"]+.2,CAR),(T["b6"]-.1,CAR),(T["b6"]+.2,PEN)] if t<e[3] else [(e[3],FEL),(e["cara"]-.05,FEL),(e["cara"]+.1,CAC),(e["ab"]+.2,CAC),(e["ab"]+.4,ARR),(T["b9"]+.8,FEL),(T["b10"]-.1,FEL),(T["b10"]+.2,SEN)]
        kw=dict(boca=max(.95*hb,(.25,.95,.1,.8)[q%4]),ojos=(1,.35,1,.2)[q%4]) if ca>.5 else {}
        bou(t,X+off,-.4,rz=.38+.5*an-.34*ca,anda=an,p=pose(t,P_),rie=.9*ra,sor=.6*s,mira=(.10+.25*ca*(1 if q%2 else -1),.10),dcab=(0,.35*(1 if q%2 else -1)*ca,.2*sin(t*14)*ca),dorej=.5*sin(t*16)*ca,**kw)
        chis(t,D3+off+0*cq,-.65,rz=-.25+.9*an,hop=.6*an+.4*s,rie=.9*max(ra,ca),dcab=(0,.2*sin(t*8)*cq,0),br=BA(.5+.7*cq+.4*sin(t*18)*cq,-.8 if cq>.5 else -.35)); cop(t,C3+off,-.3,rz=-.5+.8*an+.25*lk,anda=an,feliz=-.55,ojos=.62*ojo(t,1.3),dcab=(.22,-.10,0),dorej=(.75,)*2,br=((-.3,.15,0),(-.3,-.15,0))); pajarito(t,-3.35+off*.6 if t<e[3] else -3.35-.7*ab,-.0,1.95+.10*sin(t*3),rz=.35,ale=.9,s=.85); cama((.35,-8.9,2.05),(.35,0,1.82),40)
        if 0<t-e["ab"]<1.5 and t>=e[3]: chispas(t,e["ab"]+.1,(.2,1.0,1.6),16,2.2,1.4,1.1)
    else:                                                    # Copito esta triste
        bosque(t,.5,0); P=e["preg"]; q_=ss(t,P,P+.4); k=ss(t,e[4]+.1,e[4]+.8); pg=pregunta(t,P,rz=.55); mi=pg.pop("mira"); ag=k*(1-q_); pg["dcab"]=(.16*ag,pg["dcab"][1]+.10*ag,.05*ag); X4=1.55; llo=ss(t,T["c0"],T["c0"]+.6); bou(t,-1.05+.0*k,-.4,mira=(mi[0]+.06,mi[1]+.14*ag),p=pose(t,[(e[4],SEN),(T["c0"],SEN),(T["d2"],CAR),(P,CAR),(P+.4,PEN)]),cej=1.2,**pg); chis(t,.45,-.75,rz=.65-.45*q_,dcab=(-.06,.12*sin(t*2),.12),feliz=.1,br=((-1.2,-.1,0),(-.3,-.4,0)) if t>T["d2"]-.2 and not q_>.5 else BA(.4))
        cop(t,X4,-.45,rz=-.30,feliz=-.9,ojos=.55*ojo(t,1.3),dcab=(.26,.05*sin(t*1.5),0),dorej=(.85,)*2,br=((-.95,-.25,0),(-.95,.25,0)),dsq=.02*sin(t*5)*llo)
        for i,g in enumerate(GOT[:2]):                               # una lagrima por lado
            u=((t-T["c0"])*.45+i*.5)%1; g.location=(X4+(-.29 if i==0 else .01),-.90-.03*u,1.16-.55*u*u) if t>T["c0"] and u<.95 else (0,0,-90); g.scale=(1.0*min(1,u*6),)*3
        pajarito(t,2.75,-.1,1.55+.08*sin(t*3),rz=-.4,ale=.9,s=.85); z=ss(t,P+.2,e["fin"]+2); cama((.35,-7.7+.6*z,1.9),(.35,0,1.66),40)
