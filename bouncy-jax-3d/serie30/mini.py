# miniatura:  mini.py CAP t "x,y,z" "mx,my,mz" lente    -> mini_CAP.png  (usa la escena del capitulo en ese instante)
import sys; ARG_=sys.argv[1:]; sys.argv=["x",ARG_[0],"tt"]
s=open("motor.py").read().split('if __name__=="__main__":')[0]; exec(s)
sc.render.threads_mode="FIXED"; sc.render.threads=3; sc.cycles.samples=10; sc.render.resolution_x,sc.render.resolution_y=1280,720
cuadro(float(ARG_[1])); cama(tuple(map(float,ARG_[2].split(","))),tuple(map(float,ARG_[3].split(","))),float(ARG_[4])); sc.render.filepath=f"{D_}/mini_{CAP}.png"; bpy.ops.render.render(write_still=True)
