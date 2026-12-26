def cuadro(t):
    hb,hc,r_,oj,oc=todo(t); e=E
    if t<e[2]:
        marnubes(t,.8*t,1); ISL.location=(9.5,40,1.2); ISL.scale=(.62,)*3; rock=.045*sin(t*1.7); zb=-.08+.07*sin(t*1.9); BX=-.55
        for q in NUB[:3]: q.location=(0,0,-90)
        def ab(x,y,h=.72): return BX+x*cos(rock)+h*sin(rock),y+.12,zb+h*cos(rock)-x*sin(rock)
        barco(t,BX,.2,zb,ry=rock,vel=.8); b=T["b0"]; pg=1-ss(t,b+d["b0"]-.1,b+d["b0"]+.3); s=en(t,T["b1"]+.1,T["c0"]); ju=en(t,T["c0"]-.1,e[2]+1); bou(t,*ab(-1.05,.06),rz=.70*(1-pg*.92),ry=rock*.6,sor=.6*s,mira=(.16*(1-pg),.08),p=pose(t,[(b,FEL),(T["b1"]-.1,FEL),(T["b1"]+.2,SEN),(T["b2"],SEN),(T["b2"]+.3,ARR)])); cop(t,*ab(1.35,-.05),rz=.75-.9*pg,ry=rock*.6,hop=.7*ju); chis(t,*ab(.10,-.35),rz=.6-.5*pg,ry=rock*.6,hop=.6*ju); a=1-ss(t,.1,1.4); cama((.6,-9.8,2.4),(.6,0,2.05+2.0*a),40)
    else:
        isla(t); NGS[0].location=(1.0,.75,0); NGS[1].location=(-4.4,3.9,0); NGS[2].location=(4.6,3.6,0); NGS[3].location=(-.8,5.6,0)
        if t<e[3]:
            an=1-ss(t,e[2]+.6,e[2]+.85); of=-6.0*(1-ss(t,e[2],e[2]+.8)); ec=e["eco"]; go=ss(t,T["b6"]-.1,T["b6"]+.4); se=en(t,T["b3"],T["b5"]-.2); aso=en(t,T["b5"]-.2,ec+d["c1"]+.6); w=lo((t-(T["c2"]-.45))/.45); ino=w>=1
            bou(t,-1.9+of,-.5,rz=.45+.45*an,anda=an,mira=(.14,.10),dcab=(0,.25*sin(t*1.8)*se,0),sor=.4*en(t,T["b4"],T["b4"]+d["b4"]),p=pose(t,[(e[2],FEL),(T["b3"]-.1,FEL),(T["b3"]+.2,ARR),(T["b4"]+.8,ARR),(T["b5"],CAR),(T["b6"]-.1,CAR),(T["b6"]+.2,SEN)])); xc=2.55+of; g=ss(t,T["b5"]-.2,T["b5"]+.3); 
            cop(t,xc-.0*g+(1.0-xc)*ss(w,0,1),-.5-.0*g+(.75+.5)*w,.16*w+1.1*4*w*(1-w),rz=-.45-.75*g*(1-go)+.35*go+.6*an,anda=an,br=((-1.9,-.5,0),(-1.9,.5,0)) if en(t,ec-.1,ec+d["c1"])>.4 else BA(.5+1.7*ino),dcab=(.12*aso*(1-go),0,0),hop=.6*ino*en(t,T["c2"],e[3]+1)); chis(t,.15+of,-1.0,rz=-.1+.8*an,hop=.5*an,dcab=(0,.25*sin(t*1.5)*se,0))
            for i in range(3):                              # el eco sale del nido
                a=ec+d["c1"]+.05+.28*i; u=t-a; q=NOTA[i]; q.location=(1.0+.35*(i-1),-.5,1.2+1.1*u) if 0<u<.9 else (0,0,-90); q.scale=((.9-.2*i)*max(0,1-u/.9)*max(0,min(1,u*10))+.001,)*3
            cama((.35,-9.0,2.2),(.35,0,1.75),40)
        elif t<e[4]:
            MNE.location=(1.0,.70,.20); MNE.scale=(1.25,)*3; k=en(t,T["b7"],T["b8"]+1.2); v=e["sal"]; w=lo((t-v)/.55); ino=w>=1; oh_=en(t,T["d1"]-.1,T["d1"]+d["d1"]); ac=en(t,T["d2"]-.1,T["b9"]+.2); gr=en(t,T["d0"]-.1,e[4]+1)
            bou(t,-1.35,-.55,rz=.55,mira=(.14,.18),dcab=(.10*k,.06,0),sor=.5*en(t,T["b7"]+.1,T["b8"]+.6),p=pose(t,[(e[3],SEN),(T["b8"],SEN),(T["b8"]+.3,ARR),(v,SEN),(T["b9"]-.1,SEN),(T["b9"]+.2,PEN),(T["d0"]+.3,ARR)])); cop(t,3.05,-.55,rz=-.70,dcab=(.08*k,0,0),sor=.4*en(t,T["b7"]+.1,T["b8"]),hop=.6*gr); chis(t,.0+1.0*ss(w,0,1),-1.05+1.55*w,.33*w+1.15*4*w*(1-w),rz=.4*(1-w),alas=.35+.8*sin(pi*w)+.7*gr*abs(sin(t*9)),dcab=(.28*oh_+.10*ac,0,.18*sin(t*2.2)*ac),ojos=.12 if ac>.5 or oh_>.6 else ojo(t,.6),ris=.6*ac,dsq=.10*ac+.10*reb(t-v-.55,3,5)*ino,br=BA(.7+1.7*gr),hop=.8*gr); (chispas(t,T["d0"]+.05,(1.0,-.6,1.7),18,2.2,1.4,1.0) if t>T["d0"] else None); cama((.65,-8.5,2.05),(.65,0,1.68),40)
        else:                                                # la sombra aterriza detras
            P=e["preg"]; o=ss(t,e["osc"],e["osc"]+.9); at=t-e["ate"]; tm=math.exp(-4*at)*(at>0); MNE.location=(1.0,.70,.20); MNE.scale=(1.25,)*3; q_=ss(t,P,P+.4); S1.energy=2.3*(1-.72*o); bg.inputs[1].default_value=.95-.38*o; sombra(1.2,2.4-3.4*o,1.45); s=en(t,e["osc"]+.5,T["c3"]+d["c3"]); up=en(t,e["osc"]+.4,e["ate"]); pg=pregunta(t,P,rz=.10); mi=pg.pop("mira"); pg["dcab"]=(-.22*up,pg["dcab"][1],0); te=.02*sin(t*36)*en(t,e["ate"],P+9)
            bou(t,-1.25,-.75,.30*max(0,reb(at,1.6,5)),sor=.8*s,mira=(mi[0]+.16*sin(t*2.3)*en(t,e["ate"]+.3,P),mi[1]-.2*up),dsq=te*.6,p=pose(t,[(e[4],ARR),(e["osc"]+.5,CAR),(e["ate"],CAR),(e["ate"]+.2,ARR),(T["b11"]+.6,APR),(P,APR),(P+.4,PEN)]),**pg); no=en(t,T["c3"]-.1,P+.3); cop(t,1.45,-1.0,.30*max(0,reb(at-.05,1.6,5)),rz=-.12,sor=.8*s*(1-no),ojos=.05 if no>.5 else 1,br=((-2.5,-.45,0),(-2.5,.45,0)) if no>.4 else BA(.5+1.0*s),dorej=(.6*s+.3*no,)*2,feliz=-.3,dsq=te); chis(t,.15,-1.25,.30*max(0,reb(at-.1,1.6,5)),rz=.0,sor=.6*s,dcab=(-.18*up,0,0),dsq=te*.5); z=ss(t,P+.2,e["fin"]+2); cama((.10,-8.9+.5*z,2.05),(.10,0,1.74),40,tiembla=.09*tm,t=t)
