MXX,MYY=1.55,2.7
ABM=lambda u:((-.9-.45*u,-.15+.5*u,0),(-.9-.45*u,.15-.5*u,0))
def cuadro(t):
    hb,hc,r_,oj,oc=todo(t); e=E; isla(t); NGS[1].location=(-5.2,4.6,0); NGS[2].location=(5.6,4.2,0); NGS[3].location=(-1.6,6.6,0); up=dict(mira=(.14,-.12)); PCH=(MXX-.12,MYY-1.55,1.62)          # donde lo abraza
    if t<e[2]:
        b=T["b0"]; pg=1-ss(t,b+d["b0"]-.1,b+d["b0"]+.3); g=1-pg; m0=T["m0"]; s=en(t,T["d0"],T["d0"]+1.0); mama(t,MXX,MYY,0,rz=-.28,feliz=-.3+1.3*ss(t,m0-.2,m0+.2),ojos=ojo(t,.2),cab=(.20,.0,.05),br=((-.9-.5*ss(t,m0,m0+.4),-.15+.7*ss(t,m0,m0+.4),0),(-.9-.5*ss(t,m0,m0+.4),.15-.7*ss(t,m0,m0+.4),0))); lagrimas(t,MXX-.12,MYY-.30,-.10,2.9,t<m0)
        bou(t,-2.15,-.45,rz=.62*(1-pg*.9),mira=(.14*g,.10-.22*g),dcab=(-.16*g,.10*g,0),p=pose(t,[(b,FEL),(T["b1"]-.1,FEL),(T["b1"]+.2,SEN)])); cop(t,-1.0,-1.0,rz=.5-.3*pg,dcab=(-.25*g,.1,0),hop=.7*en(t,T["c0"]-.1,T["c0"]+d["c0"])); chis(t,.45,-.85,rz=.7-.5*pg,sor=.5*s,dcab=(-.38*g,.05,.12*g)); a=1-ss(t,.1,1.4); cama((.05,-10.4,2.7),(.05,0,2.30+2.0*a),40)
    else:
        S2=t<e[3]; v,a_=e["vue"],e["abr"]; u=ss(t,v,a_) if S2 else 1; ab_=ss(t,a_-.15,a_+.3) if S2 else 1; S4=t>=e[4]; ba=0; me_=.05*sin(t*1.5)*ab_; hv=S2 or not S4
        if not S4:
            fe=en(t,a_+.2,T["b4"]+.6) if S2 else 0; mama(t,MXX,MYY,0,rz=-.20,feliz=1,ojos=(1-.92*fe)*ojo(t,.2),ris=.6*fe,cab=(.30*ab_-.12*en(t,T["m2"]-.1,e[4]+1)*(not S2),0,me_),br=ABM(ab_),alas=.35+.12*sin(t*1.7)+(.55*ab_ if S2 else .2)); x=.45+(PCH[0]-.45)*u; y=-.85+(PCH[1]+.85)*u; z=PCH[2]*u+.7*sin(pi*u); ha=en(t,T["d2"]-.1,T["d2"]+d["d2"]) if not S2 else 0
            chis(t,x,y,z,rz=(.7+2.0*u*0)*(1-u)+.10,alas=.35+(.9+.7*sin(t*30))*en(t,v-.1,a_+.1) if S2 else .4,br=BA(1.5-.2*u) if ha<.4 else ((-.5,.4,0),(-1.2,-.7,0)),ojos=.1 if fe>.4 else ojo(t,.6),ris=.6*fe,rie=0,s=1,dcab=(-.12*fe,0,me_*2)); 
            if S2: (chispas(t,a_,(PCH[0],PCH[1]-.6,2.3),26,3.0,1.2,1.3) if t>a_ else None); [setattr(q,"location",(0,0,-90)) for q in GOT[:4]]
            L=en(t,T["c1"]-.1,T["c1"]+d["c1"]+.2) if S2 else 0; ex=en(t,T["b2"],T["b3"]+d["b3"]) if not S2 else 0; ma_=en(t,T["m2"]-.1,e[4]+1) if not S2 else 0
            bou(t,-2.15,-.45,rz=.60,mira=(.14,-.12),dcab=(-.16,.10,0),p=pose(t,[(e[2],SEN),(a_,ARR),(T["b4"]+.5,ARR),(T["c1"],FEL)] if S2 else [(e[3],FEL),(T["b2"]+.2,SEN),(T["b3"],SEN),(T["b3"]+.4,CAR),(T["b5"]-.1,CAR),(T["b5"]+.2,ARR),(T["m2"]+.3,FEL)]),hop=.4*(en(t,a_,a_+.8) if S2 else 0)); cop(t,-1.0,-1.0,rz=.5-.35*L,dcab=(-.25*(1-L),.1,0),br=((-2.2,-.35,0),(-2.2,.35,0)) if L>.4 else BA(.6),dsq=.03*sin(t*13)*L,hop=.5*ma_+.6*(en(t,a_,a_+.8) if S2 else 0))
            for i,g in enumerate(GOT[10:12]): w=(t*.8+i*.5)%1; g.location=(-1.0+(-.28 if i==0 else .20),-1.45-.03*w,1.16-.6*w*w) if L>.5 and w<.95 else (0,0,-90)
            cama((.05,-10.2,2.7),(.05,0,2.30),40)
        else:                                                # en su nido, con la manta
            P=e["preg"]; q_=ss(t,P,P+.4); NGS[0].location=(1.55,.75,0); MNE.location=(1.55,.70,.20); MNE.scale=(1.25,)*3; mama(t,2.75,3.5,0,rz=-.25,feliz=1,cab=(.30,-.10,.05),br=((-.6,-.1,0),(-.6,.1,0))); tr=ss(t,T["b7"]-.2,T["b7"]+.4); chis(t,1.55,.50,.33,rz=-.55*tr*(1-q_),dcab=(.05*tr,0,.10*sin(t*1.8)),feliz=1-.9*tr,br=BA(1.6+.4*sin(t*9)*(1-tr)) if tr<.5 else BA(.4),hop=.5*en(t,e[4],T["b6"]+d["b6"])); pg=pregunta(t,P,rz=.52); mi=pg.pop("mira"); g=tr*(1-q_); pg["dcab"]=(.10*g,pg["dcab"][1]+.08*g,.06*g); bou(t,-1.65,-.55,cej=1.3*g,mira=(mi[0],mi[1]+.06*g),p=pose(t,[(e[4],ARR),(T["b6"]+.9,ARR),(T["b7"],APR),(P,APR),(P+.4,PEN)]),**pg); cop(t,-.35,-1.05,rz=.45-.3*q_,feliz=1-1.4*tr,dorej=(.6*tr,)*2,dcab=(.12*tr,0,0)); z=ss(t,P+.2,e["fin"]+2); cama((.25,-9.8+.8*z,2.4),(.25,0,2.02),40)
