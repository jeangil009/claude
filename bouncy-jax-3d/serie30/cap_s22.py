CARM=[lin(c) for c in("FFE27A","8FE9FF","FFB0DC","B9FFB0")]
def burb(i,l,r,k=1):                                           # burbuja que alumbra
    q=BUR[i]; q.location=l; q.scale=(r+.001,)*3
def cuadro(t):
    hb,hc,r_,oj,oc=todo(t); e=E; X=-1.8; C3=2.35; BN=BUM.node_tree.nodes["Principled BSDF"]; BN.inputs["Emission Color"].default_value=lin("FFE9A8"); BN.inputs["Emission Strength"].default_value=.05
    if t<e[2]:
        CEX.location=(.6,3.4,0); CEX.scale=(1.25,)*3; an=1-ss(t,1.3,1.6); x=kf(t,[(.1,-7.5),(1.6,X)]); b=T["b0"]; pg=(1-ss(t,b+d["b0"]-.1,b+d["b0"]+.3))*(1-an); mi_=en(t,T["c0"]-.1,T["c0"]+d["c0"]+.2); go=ss(t,T["b1"]+d["b1"],e[2]+.2)
        bou(t,x+.5*go,-.4+1.2*go,rz=.42*(1-pg*.9)+.45*an+.6*go,anda=max(an,go),p=pose(t,[(1.6,FEL),(T["b1"]-.1,FEL),(T["b1"]+.2,SEN)]),mira=(.14*(1-pg),.12)); chis(t,.75,-.6+1.0*go,rz=-.3*(1-go),hop=.5*go); cop(t,C3-.3*go,-.4+1.0*go,rz=-.5-.5*go,anda=go,feliz=1-1.2*mi_,dorej=(.5*mi_,)*2,dsq=.018*sin(t*34)*mi_,br=((-1.2,-.1,0),(-1.2,.1,0)) if mi_>.5 else BA(.4)); a=1-ss(t,.1,1.4); cama((.35,-8.8,2.0),(.35,0,1.75+2.4*a),40)
    else:
        b1,b2=e["b1"],e["b2"]; l1=ss(t,b1,b1+.8); l2=ss(t,b2+.1,b2+1.4) if t>=e[3] else 0; cueva(.05+.22*l1+.62*l2,.12+.25*l1+.75*l2); BN.inputs["Emission Strength"].default_value=1.0; BN.inputs["Emission Color"].default_value=lin("FFD98A")
        XC=.35
        if t<e[3]:
            w=t-b1; k=1-math.exp(-1.6*max(0,w)); to=en(t,e["toc"],e["toc"]+.45,.12); ac=en(t,T["d0"],b1,.2)*(w<0); fu=math.exp(-4*w) if w>0 else 0; s=en(t,e["toc"]+.1,e["toc"]+.9)
            if w>0: burb(0,(.55-.15*k,-1.1,1.0+1.75*k+.06*sin(t*2)),.12+.24*k*min(1,w*3))
            bou(t,X+.35,-.2,rz=.40,sor=.9*s,dcab=(-.10*s-.16*k*(w>0),.20*sin(t*2.6)*en(t,e[2],e["toc"]),0),mira=(.10+.12*sin(t*2.6)*en(t,e[2],e["toc"]),.12-.16*k*(w>0)),p=pose(t,[(e[2],APR),(e["toc"],APR),(e["toc"]+.2,ARR),(T["c1"],ARR),(T["b4"]-.1,SEN),(b1+.2,SEN),(b1+.6,ARR),(T["b6"]-.1,FEL),(T["b6"]+.2,SEN)])); cop(t,C3-1.35*en(t,e["toc"]-.3,T["b4"]-.2,.3),-.45,rz=-.6,br=((-2.0*to-.8*(1-to),-.15,0),(-.8,.15,0)),sor=.4*s,feliz=.6,dcab=(-.12*k*(w>0),0,0),dsq=.012*sin(t*34)*(1-l1)); chis(t,.80+.6*en(t,e["toc"]-.3,T["b4"]-.2,.3),-.75,rz=-.15,boca=max(.95*hab("d",t),.9*fu,.14),dcab=(-.28*ac+.25*fu-.15*k*(w>0),0,0),ojos=.15 if ac>.6 or fu>.4 else ojo(t,.6)); cama((XC,-8.4,1.95),(XC,0,1.74),40)
        else:
            E4=t>=e[4]; w=t-b2; P=e["preg"]; o_=ss(t,e["ojo"],e["ojo"]+.25) if E4 else 0; dim=.45*ss(t,e[4]+.1,e["ojo"]+.3) if E4 else 0
            for i in range(14):
                rq=random.Random(i*5+1); p1,p2,p3,p4=[rq.uniform(-1,1) for _ in range(4)]; u=w-.05*i
                if i==0: burb(0,(.40,-1.1,2.75+.06*sin(t*2)),.36)
                elif u>0: k=1-math.exp(-1.2*u); burb(i,(.8+(3.6*p1-.8)*k,-.7+(1.5+1.3*p3)*k,1.1+(1.95+1.0*p2)*k+.10*sin(t*1.3+i)),(.20+.09*p4)*min(1,u*4))
            fu=math.exp(-2.5*w) if w>=0 else 0; s=max(en(t,b2+.2,T["b7"]+.5),0 if not E4 else en(t,e["ojo"]+.2,T["b11"]))
            if E4: cueva(.62-.22*dim,.8-.5*dim); OJS.location=(.30,3.0,2.15); OJS.scale=(1.25*o_+.001,1.25,1.25*o_*max(.05,ojo(t,2.0))+.001)
            pg=pregunta(t,P if E4 else 1e9,rz=.38); mi=pg.pop("mira"); q_=ss(t,P,P+.4) if E4 else 0; g=(1-q_)*ss(t,e["ojo"]+.2,e["ojo"]+.6) if E4 else 0; lk=en(t,b2+.3,T["b9"]) if not E4 else 0; pg["rz"]+=.5*g; pg["dcab"]=(-.14*lk,pg["dcab"][1]+.18*sin(t*1.6)*lk+.25*g,0)
            bou(t,X,-.2,sor=.6*s,mira=(mi[0]+.10*sin(t*1.6)*lk,mi[1]-.12*lk),p=pose(t,[(e[3],SEN),(b2+.3,ARR),(T["b8"],ARR),(T["b8"]+.3,FEL),(T["b9"]+.2,ARR)] if not E4 else [(e[4],FEL),(e["ojo"]+.2,FEL),(e["ojo"]+.5,ARR),(T["b10"]+.3,SEN),(P,SEN),(P+.4,PEN)]),**pg); cop(t,C3,-.45,rz=-.5-.4*g+.2*q_,sor=.6*s,hop=.6*en(t,T["c2"]-.1,T["c2"]+d["c2"]) if not E4 else 0,dcab=(-.15*lk,.2*sin(t*1.8)*lk,0),dorej=(.4*g,)*2); chis(t,1.0,-.75,rz=-.15-.6*g,boca=max(.95*hab("d",t),.9*fu,.14),alas=.35+.8*fu,hop=.5*en(t,b2+.4,T["b7"]) if not E4 else 0,dcab=(-.12*lk,0,0)); z=ss(t,P+.2,e["fin"]+2) if E4 else 0; cama((XC,-8.4+.7*z,1.95),(XC,0,1.70),40)
