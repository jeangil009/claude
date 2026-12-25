import sys; sys.argv=["x","tt"]
s=open("anim.py").read().split('if __name__=="__main__":')[0]; exec(s)
sc.render.threads_mode="FIXED"; sc.render.threads=4; sc.cycles.samples=16; sc.render.resolution_x,sc.render.resolution_y=1280,720
limpia(); fondo(1); CO1.location=(EX,0,0); CO1.rotation_euler=(0,-.30,0); FUE.scale=(1,)*3; FL_.energy=200
bouncy(.62,0,.12,rz=.30,p=CO2,sin_piernas=True,boca=.9,cej=1,br=ARR[0],co=ARR[1],cab=(-.05,.06,0),orej=.1); CR.parent=CO2; copito(-.98,0,.16,rz=.35,boca=.8,br=((-.5,1.9,0),(-.5,-1.9,0)))
SR_.parent=None; lucero(EX+3.0,-1.2,2.75,ry=.15,boca=.8,s=1.55,luz=30); LE.location=(EX+13,18,-1.5)
cama((EX+.75,-9.2,1.7),(EX+.75,0,1.55),42); sc.render.filepath=f"{D_}/mini.png"; bpy.ops.render.render(write_still=True)
