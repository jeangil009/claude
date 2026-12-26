def cuadro(t):
    hb,hc,r_,oj,oc=todo(t); PEG[0].scale=(.01,)*3; PEG[1].scale=(.01,)*3; GOR.scale=(.01,)*3
    br,co=FEL
    bouncy(-1.3,0,0,rz=.35,boca=.3,ojos=1,cej=.6,mira=(.1,.1),br=br,co=co); copito(1.5,.1,0,rz=-.4,boca=.3)
    if t<1.5: GOM.location=(-.95,-1.3,2.1); GOM.scale=(.6,)*3; PEG[0].scale=PEG[1].scale=(1,)*3; PEL.location=(0,-.6,.42)
    elif t<2.5: ZA.location=(.1,-.3,0); ZB.location=(2.7,-.1,0); GOR.scale=(1,)*3; LUP.location=(-.45,-.7,1.2)
    elif t<3.5: nubecita(.2,0,2.6,rz=-.2,boca=.2,feliz=-.8,gris=1,s=1.1); 
    else: nubecita(.2,0,2.6,rz=-.2,boca=.5,feliz=1,s=1.1); ARC.location=(1,46,-1); ARL.location=(3.2,.3,0)
    cama((.15,-9.2,1.95),(.15,0,1.8),40)
