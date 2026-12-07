import sys, json
sys.dont_write_bytecode=True
J=json.load(open('../windowodd/open_blocks.json'))
for key,legs in sorted(J.items(), key=lambda kv: tuple(map(int,kv[0].split(',')))):
    m,k=map(int,key.split(','))
    if m>12: continue
    lab={}
    for u,o in legs:
        lab[o]='O'; lab[u]='s' if u>o else 'd'
    s=''.join(lab[z] for z in range(m+1,m+2*k+1))
    print(m,k,'6m+1' if k==6*m+1 else '6m-1',s)
