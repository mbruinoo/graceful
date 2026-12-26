"""Diameter-4 trees given by branch sizes: root with branches, a branch = a node with k leaves (0 = a bare leaf). ./gap3 on each."""
import subprocess,os,sys
B=sys.argv[1]
fam=[(1,1),(2,1),(1,1,1),(2,2),(1,1,0),(4,1,1),(3,3,1),(2,2,2,0),(5,1,1),(8,1,1),(10,1,1),(14,1,1),(6,6,1),(8,8,1),(5,5,5),(3,3,3,3),(2,2,2,2,2),(1,)*7,(1,)*9,(4,4,4,0),(4,4,4,0,0),(12,2,1),(9,5,1)]
for br in fam:
    p=[]; cnt=1
    for k in br:
        p.append(0); c=cnt; cnt+=1
        for _ in range(k): p.append(c); cnt+=1
    r=subprocess.run([B,str(cnt),'one'],env=dict(os.environ,TREE=" ".join(map(str,p))),capture_output=True,text=True,timeout=40).stdout.strip().split("\n")
    print(br,cnt,r[-1].split("trees")[1], r[0].split("reached:")[1] if len(r)>1 else "")
