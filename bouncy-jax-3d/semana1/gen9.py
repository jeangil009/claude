import sys
s=open("gen8.py").read().replace('for p,tx in ps.items():','for p,tx in [q for q in ps.items() if q[0]=="C"]:').replace('"C":IC','"C":IC2').replace('torch.set_num_threads(2)','torch.set_num_threads(2); IC2="Un conejito de dibujos animados: voz de niña de cinco años, aguda, alegre y adorable. Pronuncia cada palabra muy clara, despacio y completa."')
exec(s)
