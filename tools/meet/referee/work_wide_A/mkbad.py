# list of pairs (word, node) of 18..30 nodes with an allowed demand that no program of mine met. from tab32.txt (18..23), basew r24..r26 (24..26), hard h27..h30
import re
out=[]
for l in open('out/tab32.txt'):
    p=l.split()
    if p[0]=='BAD' and 18<=int(p[1])<=23: out.append((int(p[1]),p[2],int(p[3])))
for n in (24,25,26,27):
    for l in open(f'out/r{n}.txt'):
        p=l.split()
        if p[0]=='P': out.append((n,p[1],int(p[2])))
for n in (28,29,30):
    S=set()
    want=sorted(tuple(l.split()[1:6]) for l in open(f'out/r{n}.txt') if l[0]=='D'); got=[]
    for l in open(f'out/h{n}.txt'):
        p=l.split()
        if p[0] in('MET','OPEN','IMPOSSIBLE'):got.append(tuple(p[1:6]))
        if p[0] in('OPEN','IMPOSSIBLE'): S.add((n,p[1],int(p[2])))
    assert sorted(got)==want,n
    out+=sorted(S)
import collections
print(sorted(collections.Counter(o[0] for o in out).items()))
open('bad_18_30.txt','w').write(''.join(f'BAD {n} {w} {v}\n' for n,w,v in out))
# after mkbad.py: the pair 1010101010101010 node 15 (24 nodes) is taken off by hand; its two open demands are met in settled_extra.txt
