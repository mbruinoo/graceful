"""Rewrite the certificates of cycle_A (json, exact mode) and cycle_B (txt, path) in the format of brute5.cpp."""
import json,sys,glob,os
out=sys.argv[1]
def w(name,k,N,S,a,b): open(f"{out}/{name}.txt","w").write(f"{k} {N} {S}\n{' '.join(map(str,a))}\n{' '.join(map(str,b))}\n")
for f in glob.glob("../work_cycle_A/cert/k5_n*.json"):
    z=json.load(open(f)); w("A_"+os.path.basename(f)[:-5],z["k"],z["N"],z["S"],z["a"],z["b"])
for f in glob.glob("../work_cycle_B/certs/*_v2_*.txt"):
    L=open(f).read().split("\n"); k,r,N=map(int,L[0].split()); h=list(map(int,L[1].split())); g=list(map(int,L[2].split())); assert r==2
    w("B_"+os.path.basename(f)[:-4],k,N,max(max(g),1),[-x for x in h],[-x for x in g])
