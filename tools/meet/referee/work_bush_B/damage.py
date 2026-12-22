"""Does spine_ref.py reject a bad table?  Spoil one ring or last piece at a time (swap two slots, or change the stated slot / depth) and count what passes.  usage: damage.py TABLE"""
import sys,random
from spine_ref import load,rings,tree
S,R,C=load(sys.argv[1]);B=S['letters'];rnd=random.Random(1);keysR=list(R);res={}
for kind in('swap two slots','wrong depth','wrong first slot'):
    caught=0;T=3000
    for _ in range(T):
        w=rnd.choice(keysR);(s,t),l=rnd.choice(list(R[w].items()));l=list(l)
        if kind[0]=='s' and len(l)>1:i,j=rnd.sample(range(len(l)),2);l[i],l[j]=l[j],l[i]
        if kind=='wrong depth':t+=1
        if kind=='wrong first slot':s+=1
        if kind[0]=='s' and len(l)==1:s+=1
        try:rings(B,{w:{(s,t):l}},{})
        except AssertionError:caught+=1
    res[kind]=(caught,T)
print(res)
