#!/usr/bin/env python3
"""spare.py OUTFILE KMAX : read a ./closed ROOTS=all result; for every (tree, root) with result 0, how many extra leaves on that root make a build appear?
MODE, BX, BY, MAXST pass through to ./closed. Prints a table: spares needed -> pairs, then the pairs never rescued."""
import os, sys, subprocess, collections, re
os.environ['ROOTS']='0'
P=[]
for l in open(sys.argv[1]):
    h,r=l.rstrip().split('|'); e=h.split()[2:]; n=int(h.split()[1])
    for z in r.split():
        v,s=z.split(':')
        if s[0]=='0': P.append((n,e,int(v)))
K=int(sys.argv[2]); C=collections.Counter(); 
for k in range(1,K+1):
    if not P: break
    # relabel so that the root is node 0, then only root 0 is of interest
    inp=''
    for n,e,v in P:
        E=[tuple(map(int,x.split('-'))) for x in e]; f=lambda a: 0 if a==v else v if a==0 else a
        inp+=' '.join(['%d-%d'%(f(a),f(b)) for a,b in E]+['0-%d'%(n+i) for i in range(k)])+'\n'
    o=subprocess.run(['./closed'],input=inp,capture_output=True,text=True).stdout.split('\n')
    Q=[p for p,l in zip(P,o) if not re.search(r'\| 0:1',l)]; C[k]=len(P)-len(Q); P=Q
print(dict(C),'never within',K,':',len(P)); [print(n,' '.join(e),'root',v) for n,e,v in P[:12]]
