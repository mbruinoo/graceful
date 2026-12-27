# game value per horizon: smallest k with no lost tree at n=2.. i.e. at the smallest size where k is not cut
import sys,subprocess,os,re
H,S,LV=map(int,sys.argv[1:4]); o=subprocess.run(["./game",str(H),str(LV)],env={**os.environ,"INNER":str(S)},capture_output=True,text=True).stdout.splitlines()
# need = max over n of least k with 0 lost
need=0; w=None
for l in o:
    k=[(int(a),int(b)) for a,b in re.findall(r"(\d+):(\d+)\(",l)]; z=[a for a,b in k if b==0]
    if z and z[0]>need: need=z[0]
    if not z: pass
print("H",H,"inner<=",S,"LV",LV,"every tree survives with k =",need,"| start:",o[-1][:60] if o else None)
