import sys; sys.argv=["x","tt"]
s=open("anim.py").read().split('if __name__=="__main__":')[0]; exec(s)
sc.render.threads_mode="FIXED"; sc.render.threads=3; sc.cycles.samples=10; sc.render.resolution_x,sc.render.resolution_y=1280,720
cuadro(10.45); limpia()
bouncy(-.75,0,.40,rz=.20,br=ARR[0],co=ARR[1],boca=.95,cej=1,mira=(.0,.05),cab=(-.08,-.10,0),orej=.35)
copito(1.45,-.3,0,rz=-.35,boca=.7,cab=(-.2,0,0),orej=(.35,.35),br=((-.4,1.6,0),(-.4,-1.6,0)))
cama((.45,-7.7,1.9),(.45,0,2.12),40); sc.render.filepath=f"{D_}/mini.png"; bpy.ops.render.render(write_still=True)
