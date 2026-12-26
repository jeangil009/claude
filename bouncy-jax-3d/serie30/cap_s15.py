NX,NY,NZ=1.75,.55,2.45
def arbolito(t,techo):                                          # arbol con nido: techo 0 papel, 1 nada, 2 nuevo
    ARL.location=(3.45,1.5,-.0); ARL.scale=(1.35,)*3; RAM.location=(NX+1.55,NY+.2,NZ-.02); NIA.location=(NX,NY,NZ)
    if techo==0: PED.location=(NX,NY-.12,NZ+.86); PED.rotation_euler=(-.95,.05*sin(t*3),0); PED.scale=(1.25,)*3
def cuadro(t):
    hb,hc,r_,oj,oc=todo(t); e=E; X=-1.7; C3=2.3; D3=.55
    if t<e[2]:
        an=1-ss(t,1.3,1.6); x=kf(t,[(.1,-8.0),(1.6,X)]); b=T["b0"]; pg=(1-ss(t,b+d["b0"]-.1,b+d["b0"]+.3))*(1-an); m=ss(t,1.7,2.2); flota(t,(.55,.4,2.35),0,.95*m); bou(t,x,-.2,rz=.42*(1-pg*.9)+.45*an,anda=an,p=pose(t,[(1.6,FEL),(2.2,SEN),(T["b1"]-.1,SEN),(T["b1"]+.2,ARR)]),mira=(.14*(1-pg),.10)); chis(t,D3+.25,-.6,rz=-.4,hop=.6*en(t,T["b1"],e[2]+1)); cop(t,C3,-.2,rz=-.5,hop=.6*en(t,T["b1"],e[2]+1)); a=1-ss(t,.1,1.4); cama((.35,-8.6,1.95),(.35,0,1.72+2.6*a),40)
    elif t<e[3]:                                             # buscan
        p,q_=e["pi"],e["ar"]; o=ss(t,p,p+.35)-ss(t,T["b3"]-.2,T["b3"]+.1); PIE.location=(.35,-.5,.0); PIE.rotation_euler=(0,-.55*o,0); PIE.location=(.35+.30*o,-.5,.30*o); arbolito(t,3); ARL.location=(3.0,.9,0); ARL.scale=(1.15,)*3; RAM.location=NIA.location=(0,0,-80); up=ss(t,T["b4"]-.15,T["b4"]+.15); s=en(t,q_,q_+1.1); xd=.55+2.35*ss(t,T["c0"]+.3,T["b3"]+.5); 
        bou(t,-1.35,-.2,rz=.42,cuerpo=(.12*o,0,0),p=pose(t,[(e[2],SEN),(p,CAR),(T["b3"]-.2,CAR),(T["b3"],SEN),(q_,SEN),(T["b4"]-.1,PEN),(T["b4"]+.15,((( -.12,.28,0),(-.5,-2.9,0)),SEN[1]))]),mira=(.14,.22*(1-up)-.25*up),dcab=(.14*o-.22*up,0,0)); cop(t,1.75-.35*0,-.75,rz=-.7,dcab=(.30*o-.25*up,.25*sin(t*8)*en(t,T["c0"],T["c0"]+d["c0"]),0),br=BA(.4+1.1*en(t,T["c0"],T["c0"]+d["c0"]))); pk=en(t,q_+.1,q_+1.1,.25); chis(t,xd+.70*pk*sin((t-q_)*5),1.75 if t>T["b3"]+.2 else .9,.0,rz=-.1,hop=.4,dcab=(-.2*up,0,0)); cama((.5,-8.6,2.0),(.5,0,1.72+.2*up),40)
    elif t<e[5]:                                             # el pajarito y su techo
        dn=t>=e[4]; te,da=e["te"],e["da"]; ch=ss(t,te-.35,te) if dn else 0; arbolito(t,0 if not dn else 3); pb=max(en(t,e["pio"],e["pio"]+.7),en(t,e["pio2"],e["pio2"]+.7) if dn else 0); tr=en(t,T["b8"],T["b9"]) if not dn else 0; ale=.9*pb+.0; pajarito(t,NX,NY-.02,NZ-.06+.05*abs(sin(t*9))*pb,rz=-.55,boca=pb*abs(sin(t*14)),ale=ale,s=1.05,cab=.12*sin(t*2))
        if dn:
            v=ss(t,te-.35,te+.1); a=ss(t,te-.9,te-.3); PED.location=(NX-(NX+.05)*v,NY-.12-.75*v,NZ+.86+.25*sin(pi*v)-1.35*v); PED.rotation_euler=(-.95+.95*v,0,0); PED.scale=(1.25,)*3; TEC.location=(NX,NY,NZ+.86+2.4*(1-ss(t,te,te+.4))+.08*reb(t-te-.4,3,4)*(t>te+.4)); 
            if t<te-.05: TEC.location=(0,0,-80)
            for i,q in enumerate(HOJ): 
                u=lo((t-T["c1"]-.25-.05*i)/.9); ca=(.05*i-.25,-1.0,.25+.05*(i%4)); f=ss(t,te-.3,te+.1); q.location=(2.3-(2.3-.45)*u+ca[0],-1.0,1.1+.9*sin(pi*u)-(1.1-ca[2])*u+2.6*f) if t>T["c1"]+.2 and f<1 else (0,0,-90); q.rotation_euler=(i,u*5,i*2); q.scale=(1.7,)*3
            if 0<t-te-.35<1: chispas(t,te+.35,(NX,-.2,NZ+.8),18,2.0,1.4,.9)
        so=en(t,te+.2,da) if dn else 0; X2=-1.55; P_=[(e[3],SEN),(T["b6"]-.1,SEN),(T["b6"]+.1,HOLA),(T["b6"]+1.0,HOLA),(T["b7"],SEN),(T["b8"],PEN),(T["b9"]-.1,PEN),(T["b9"]+.2,ARR)] if not dn else [(e[4],FEL),(T["c3"],FEL),(te-.3,CAR),(te,ARR),(da-.1,ARR),(da+.3,CAR),(T["b11"]+.1,HOLA)]
        bou(t,X2,-.1,rz=.48,p=pose(t,P_),mira=(.16,-.02),dcab=(-.08,.08,0),sor=.5*so); chis(t,.05,-.7,rz=.55,dcab=(-.24,0,0),hop=.8*en(t,T["d0" if not dn else "d1"]-.1,T["d0" if not dn else "d1"]+d["d0" if not dn else "d1"])+.6*so,br=BA(.6+1.0*en(t,T["d0"],T["d0"]+d["d0"])*abs(sin(t*12)) if not dn else .4+1.2*so),alas=.5+.6*abs(sin(t*12))*(en(t,T["d0"],T["d0"]+d["d0"]) if not dn else 0)); cop(t,2.45,-.85,rz=-.35 if not dn else -.45,dcab=(-.26,-.10,0),hop=.7*(en(t,T["c1"],T["c1"]+d["c1"])+en(t,T["c2"],T["c3"]+d["c3"]) if dn else 0),br=((-1.3,-.1,0),(-1.3,.1,0)) if dn and T["c1"]-.1<t<T["c1"]+.8 else BA(.4+1.3*so))
        cama((.55,-8.4,2.15),(.55,0,1.90),40)
    else:                                                    # el mapa completo
        u=ss(t,e["un"]-.3,e["un"]); P=e["preg"]; j=t>=e["un"]; arbolito(t,3); PJ.location=PJ.location; z=ss(t,P+.2,e["fin"]+2); mx=(.75,-.1,2.05); kz=ss(t,T["b13"]-.2,T["b13"]+.3)*(1-ss(t,P-.1,P+.4)); RAM.location=NIA.location=ARL.location=(0,0,-80)
        if not j: flota(t,mx,0,1.25); PED.location=(mx[0]+.60*1.25+1.2*(1-u)-.0,mx[1]-.03,mx[2]+.446*1.25+.9*(1-u)+.03*sin(t*2.2)); PED.scale=(1.25,)*3; PED.rotation_euler=(-.05,.5*(1-u),0)
        else: flota(t,mx,0,1.25*(1+.10*reb(t-e["un"],3,4)),MAE); chispas(t,e["un"],(mx[0]+.7,-.5,mx[2]+.5),22,2.4,1.6,1.1)
        s=en(t,e["un"],T["b12"]+1.0); pg=pregunta(t,P,rz=.40); mi=pg.pop("mira"); bou(t,-1.75,-.2,mira=mi,sor=.6*s,p=pose(t,[(e[5],SEN),(e["un"],SEN),(e["un"]+.25,ARR),(T["b13"]-.1,ARR),(T["b13"]+.3,SEN),(P,SEN),(P+.5,PEN)]),**pg); chis(t,.75,-1.0,rz=.10,s=.85,hop=.8*en(t,T["d2"]-.1,T["d2"]+d["d2"]),dcab=(-.12*(1-ss(t,P,P+.4)),0,0),br=BA(.4+1.6*en(t,T["d2"]-.1,T["d2"]+d["d2"])),sor=.4*s); cop(t,2.6,-.45,rz=-.5+.35*ss(t,P,P+.4),sor=.6*s,hop=.6*en(t,T["b12"],T["b12"]+1)); cama((.4+.12*kz,-8.0+.9*kz+.6*z,1.95+.10*kz),(.4+.12*kz,0,1.72+.18*kz),40)
HOLA=(((-.12,.28,0),(-.2,-2.6,0)),((-.6,0,0),(0,-.25,0)))
