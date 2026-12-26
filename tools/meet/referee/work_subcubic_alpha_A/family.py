# the rejected words over 0, P: one line of live states?
import sys;from closure import *
E,S,F,W=load(sys.argv[1:]);o,s=automaton(E,S,F,W,'0P',9);live,cyc,good=rejected(o,s,'0P');L=set(live)
out={i:[j for j,_ in s[i] if j in L] for i in live};print('live',len(live),'most live moves from one state',max(map(len,out.values())))
x,l=words(s,good,'0P',120);print('rejected to 120 letters',[len(w) for w in x],'all of the family',all(w=='0P'*(len(w)//2)+'0' and len(w)//2%2 for w in x),'open',len(l))
i=0;seen={};k=0
while i not in seen:seen[i]=k;k+=1;i=out[i][0]
print('path enters its cycle at letter',seen[i],'period',k-seen[i])
