#!/usr/bin/env python3
"""python3 cmp_empty.py TABLES EMPTY.txt : start cases with a word (output of `empty 5`) against the start cases in which the writer's trees have a layout; and the
number of letters the trees read in F from both ends, against the least number of letters F can have."""
import sys
T,E=sys.argv[1:3]; w={}; spare={}
for kind,names in(('H',['h0','h13','h16','h19','h23']),('L',['l0','l12','l14','l15','l16','l17','l18'])):
    spare[kind]=99
    for nm in names:
        for line in open(T+'/'+nm+'.tree'):
            c=line[0]
            if c=='J':
                x=list(map(int,line.split()[1:])); cur=(kind,)+tuple(x[:6]); w[cur]=0; a,b=33-x[2]-x[0],33-x[3]-x[1]; L=0
                while 3*L<a+b or (3*L+1)//2<max(a,b): L+=1
                stack=[(0,0)]
            elif c=='S':
                s=stack.pop(); k=int(line[1]); stack+=[(s[0]+(k==0),s[1]+(k==1))]*3
            else:
                s=stack.pop()
                if c!='X': w[cur]+=1; spare[kind]=min(spare[kind],L-s[0]-s[1])
m={}
for l in open(E): t=l.split(); m[(t[0],)+tuple(map(int,t[1:7]))]=int(t[7])
A={x for x in m if m[x]}; B={x for x in w if w[x]}
print('start cases listed',len(m),'| with a word: H',sum(x[0]=='H' for x in A),'L',sum(x[0]=='L' for x in A),'| writer has layouts: H',sum(x[0]=='H' for x in B),'L',sum(x[0]=='L' for x in B))
print('with a word but empty in the table:',len(A-B),'| not in the table:',len(set(m)&A-set(w)),'| layouts but no word:',sorted(B-A))
print('letters of F left unread, at least:',spare)
