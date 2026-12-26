import sys,os
A_=sys.argv; exec(open("base.py").read()); exec(open("mundo.py").read()); D_=os.getcwd()
sc.render.threads_mode="FIXED"; sc.render.threads=2; fondo(0)
for q in HOJ+GOT: q.location=(0,0,-90)
for q in INF: q.scale=(.01,)*3
VAS.location=FAN.location=ARB.location=(0,0,-60)
UP=((-.2,2.5,0),(-.2,-2.5,0)); UC=((0,.3,0),(0,-.3,0))
if A_[1]=="ban":
    sc.cycles.samples=12; sc.render.resolution_x,sc.render.resolution_y=2560,1440
    bouncy(-4.05,0,0,rz=.30,boca=.95,cej=1,ris=.15,br=((-.3,1.0,0),(-.2,-2.35,0)),co=((-.35,1.5,0),(0,-.25,0)),cab=(-.03,.10,0),pie=(.15,-.1)); CO.rotation_euler=(0,0,.3)
    copito(4.05,0,1.52,rz=-.30,boca=.95,br=((-.3,2.3,0),(-.3,-2.3,0)),orej=(-.25,-.25),pi_=(.6,-.3),ris=.3,ry=.10)
    box((0,-26,-.262),(120,43,.5),VC,bev=0); SO.location=(-19,58,14.5); NUB[0].location=(-8.5,50,15.5); NUB[1].location=(9,52,17); NUB[2].location=(21,50,10); 
    cam.location=(0,-23,2.75); tgt.location=(0,0,2.42); c.lens=48
else:
    sc.cycles.samples=24; sc.render.resolution_x=sc.render.resolution_y=800; sc.render.film_transparent=True; sc.render.image_settings.color_mode="RGBA"
    for o in COL+NUB: o.hide_render=True
    for e in NUB:
        for h in e.children: h.hide_render=True
    for e in SO.children_recursive: e.hide_render=True
    CR.location=(0,0,-60); bouncy(0,0,0,rz=.22,boca=1,cej=1,ris=.12,br=((-.3,1.0,0),(-.2,-2.6,0)),co=((-.35,1.5,0),(0,-.2,0)),cab=(-.02,.09,0)); cam.location=(.05,-9,2.95); tgt.location=(.03,0,2.88); c.lens=132
sc.render.filepath=f"{D_}/{A_[1]}.png"; bpy.ops.render.render(write_still=True)
