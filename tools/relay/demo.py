"""Demo/progress helper: prints structured relay lines. Usage: python3 demo.py | python3 relay_tail.py "demo" """
import json,random,time,sys
random.seed(3); m=12; e=[[0,1,0]]
for k in range(2,m+1):
    # one-leaf end insertion: grow a non-crossing labelling
    if random.random()<.5: e=[[a+1,b+1,0] for a,b,_ in e]+[[0,k,1]]
    else: e=[[a,b,0] for a,b,_ in e]+[[0,k,1]] if random.random()<.5 else [[a,b,0] for a,b,_ in e]+[[0,k,1]]
    print(json.dumps({"msg":"adding leaf %d"%k,"done":k-1,"total":m-1,"edges":e}),flush=True); time.sleep(1.3)
