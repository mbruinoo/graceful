import sys, json, time
from m1sat import solve
P = sys.argv[1]=='P'; Js=[int(x) for x in sys.argv[2].split(',')] if ',' in sys.argv[2] else range(int(sys.argv[2]),int(sys.argv[3])+1)
tl=float(sys.argv[4]) if len(sys.argv)>4 else 120
out=open('certs_m1%s.jsonl'%('P' if P else ''),'a')
for J in Js:
    t=time.time()
    if P:
        # re-solve with offsets kept
        from ortools.sat.python import cp_model
    st,sol,_=solve(J,(),P=P,tl=tl)
    print(J,st,round(time.time()-t,1),flush=True)
    if sol:
        out.write(json.dumps({"J":J,"A":4,"q":1,"M1only":not P,"stems":sol})+"\n"); out.flush()
