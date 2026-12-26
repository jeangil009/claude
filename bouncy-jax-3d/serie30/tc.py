import sys
CAP=sys.argv[1]; g={'CAP':CAP}; exec(open('tiempos.py').read(),g); D=g['DUR']; n=int(sys.argv[2]) if len(sys.argv)>2 else 12; print(','.join(str(round(D*k/(n+1),1)) for k in range(1,n+1)))
