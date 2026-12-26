ABZ=(((-1.05,.55,0),(-1.05,-.55,0)),((-.55,.5,0),(-.55,-.5,0)))
def bosque(t,ab=0,ri=0):
    arbolcara(t,1,-.75-1.55*ab,2.2,ri); arbolcara(t,2,1.05+1.55*ab,2.3,ri); arbolcara(t,0,-2.9-.7*ab,2.6,ri,1.15); arbolcara(t,3,3.1+.8*ab,2.6,ri,1.12); arbolcara(t,4,5.4,4.4,ri,1.3); arbolcara(t,5,-5.1,3.6,ri,1.25)
def llanto(t,x,y,k=1):
    for i,g in enumerate(GOT[:2]):
        u=(t*.45+i*.5)%1; g.location=(x+(-.29 if i==0 else .01),y-.45-.03*u,1.16-.55*u*u) if u<.95 and k>.5 else (0,0,-90); g.scale=(min(1,u*6),)*3
def cuadro(t):
    hb,hc,r_,oj,oc=todo(t); e=E; X4=1.55
    if t<e[4]: bosque(t,.5,.9*en(t,e["cos"]+.3,e[4]+1) if t>e[3] else 0)
    if t<e[3]:
        an=1-ss(t,1.3,1.6); x=kf(t,[(.1,-7.5),(1.6,-1.05)]); b=T["b0"]; pg=(1-ss(t,b+d["b0"]-.1,b+d["b0"]+.3))*(1-an); S=t>=e[2]; ag=(1-pg)*(1-an); si=en(t,T["c2"]-.1,T["c2"]+d["c2"]+.3) if S else 0; s=0
        P_=[(1.6,FEL),(T["b1"]-.1,FEL),(T["b1"]+.2,SEN),(T["c0"],SEN),(T["c1"],CAR)] if not S else [(e[2],SEN),(T["b3"]-.1,SEN),(T["b3"]+.2,CAR),(T["b4"]-.1,CAR),(T["b4"]+.3,FEL),(T["b5"]-.1,FEL),(T["b5"]+.3,ABZ)]
        bou(t,x,-.4,rz=.55*(1-pg*.9)+.35*an,anda=an,mira=(.16*(1-pg),.12+.12*ag),dcab=(.16*ag,.10*ag,.05*ag),cej=1.2*ag,p=pose(t,P_)); chis(t,.40,-.75,rz=.65,dcab=(-.06,.10*sin(t*2),.10),hop=.7*en(t,T["d0"]-.1,T["d0"]+d["d0"]) if S else 0,feliz=.1+.9*(S and t>T["c2"]))
        cop(t,X4,-.45,rz=-.35,feliz=-.9+1.3*ss(t,T["c2"]-.2,T["c2"]+.3) if S else -.9,ojos=.58*ojo(t,1.3)+.3*si,dcab=(.24-.30*si,.05*sin(t*1.5),0),dorej=(.85-.4*si,)*2,br=((-.95,-.25,0),(-.95,.25,0)) if si<.5 else BA(1.0),dsq=.02*sin(t*5)*(1-si)); llanto(t,X4,-.45,1 if not S or t<T["b5"] else 0)
        if S and t>T["b2"]:                                    # el recuerdo: su casita en una burbuja
            k=en(t,T["b2"],T["b4"]-.2,.35)*0
        pajarito(t,2.75,-.1,1.55+.08*sin(t*3),rz=-.4,ale=.9,s=.85); z=ss(t,.1,1.4); cama((.35,-7.9,1.9),(.35,0,1.68+2.2*(1-z)),40) if not S else cama((.40,-8.3,1.95),(.40,0,1.70),40)
    elif t<e[4]:                                             # abrazo de todos
        a=ss(t,e["abr"],e["abr"]+.45); ri=en(t,e["cos"],e[4]+1); ap=.05*reb(t-e["abr"]-.4,2.2,3)*(t>e["abr"]+.4); me_=sin(t*1.8)*.05*a*(1-ri)
        bou(t,-1.15+1.25*a,-.4+.55*a,rz=.45*(1-a)+.04,p=pose(t,[(e[3],ABZ),(e["cos"],ABZ),(T["b8"]-.1,ABZ),(T["b8"]+.2,ARR)]),mira=(.06*(1-a),.16),dcab=(.13*a*(1-ss(t,T["b8"]-.2,T["b8"])),0,me_+.06*a),ojos=(1-.9*en(t,e["abr"]+.45,T["c3"]-.1))*ojo(t),ris=.5*a,rie=.7*en(t,T["b8"],e[4]+1),dsq=ap); chis(t,1.30-.42*a,-.75+.25*a,rz=-.4-.5*a,br=ABZ[0] if a>.5 else BA(1.4),ojos=.12 if en(t,e["abr"]+.4,T["c3"])>.5 else ojo(t,.6),rie=.8*ri,dcab=(0,0,-.12*a+me_),dsq=ap)
        cop(t,.95-.72*a,-.45-.20*a,rz=-.30*(1-a),feliz=.3+.7*a,ojos=.12 if en(t,e["abr"]+.4,T["c3"]-.05)>.5 else ojo(t,1.3),br=((-.95,-.25,0),(-.95,.25,0)) if ri<.5 else BA(1.2+.5*sin(t*18)),dorej=(.3*(1-ri),)*2,rie=1.0*ri,dcab=(-.05,.12*sin(t*13)*ri,me_),dsq=ap); 
        for i in range(3):                                  # corazones
            q=NOTA[i]; q.location=(0,0,-90)
        chispas(t,e["abr"]+.45,(.2,-1.0,1.5),16,1.8,1.0,1.1); pajarito(t,1.9,-.1,1.95+.08*sin(t*3),rz=-.4,ale=.9,s=.85); cama((.25,-8.3,1.95),(.25,0,1.76),40)
    else:                                                    # se abre y aparece la cueva
        P=e["preg"]; ab=.5+.62*ss(t,e["ab"],e["ab"]+1.0); bosque(t,ab,.9*(1-ss(t,T["b11"]-.3,T["b11"]+.3))); CEX.location=(.55,6.6,0); CEX.scale=(1.12,)*3; q_=ss(t,P,P+.4); u=en(t,T["b10"]-.3,P); s=en(t,T["b11"]-.1,P+.2); pg=pregunta(t,P,rz=.36); mi=pg.pop("mira"); pg["rz"]+=.55*u; pg["dcab"]=(-.05*u,pg["dcab"][1]+.25*u,0)
        bou(t,-1.85,-.4,mira=mi,sor=.5*en(t,e["ab"]+.2,T["b9"]+.6),p=pose(t,[(e[4],ARR),(T["b10"]-.1,ARR),(T["b10"]+.2,SEN),(P,SEN),(P+.4,PEN)]),**pg); cop(t,2.5,-.5,rz=-.45-.35*u+.2*q_,sor=.5*s,feliz=1-.9*s,dorej=(.3*s,)*2,dcab=(0,-.2*u,0)); chis(t,1.55,-.85,rz=-.35-.4*u+.3*q_,hop=.5*en(t,T["b9"],T["b9"]+d["b9"]),dcab=(0,-.2*u,0)); pajarito(t,-3.0,-.2,2.0+.08*sin(t*3),rz=.4,ale=.9,s=.8); z=ss(t,P+.2,e["fin"]+2); cama((.35,-8.6+.6*z,1.95),(.35,0,1.72),40)
