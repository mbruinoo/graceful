# emits the table as lines: type k t/0 a b val   (psi: 0; near: 1; far: 2)
import json,sys
d=json.load(open(sys.argv[1])); K={'I':0,'1':1,'2':2}
for r in d['sol']:
    if r[0]=='psi': print(0,K[r[1]],0,r[2],0,r[3])
    elif len(r)==4: print(2,K[r[0]],int(r[1][1]),r[2],0,r[3])
    else: print(1,K[r[0]],r[1],r[2],r[3],r[4])
