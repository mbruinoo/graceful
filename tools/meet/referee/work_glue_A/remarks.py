# remarks.py DIR: small checks of the one-line remarks of WRITEUP.md, by listing every graceful tree line on m dots (dots = slots, v = slot 0)
import sys
from cover import enc
from corol import lines,adj,off,names,served
P={}
def dist(A):
    d={0:0};q=[0]
    for a in q:
        for b in A[a]:
            if b not in d:d[b]=d[a]+1;q.append(b)
    return d
split=spare=sb=twin=tb=tipbad=tips=vpair=0;first=None;firstt=None
for m in range(3,11):
    for E in lines(m):
        A=adj(E,m);nm=names(A);ok=served(E,m,A,nm,-1)
        # v a leaf: comes off alone, hence in no true pair
        if len(A[0])==1 and not off(E,m,(0,)):vpair+=1
        if ok:             # spare outside the far end
            G=E+[(0,m)];B=adj(G,m+1);spare+=1;sb+=not served(G,m+1,B,names(B),-1)
            for y in range(1,m):   # twin of a leaf y that comes off alone, beside y on the side away from its neighbour w
                if len(A[y])==1 and off(E,m,(y,)):
                    w=A[y][0];s=y+1 if w<y else y
                    f=lambda x:x+(x>=s)
                    G=[tuple(sorted((f(a),f(b)))) for a,b in E]+[tuple(sorted((f(w),s)))]
                    if s==0:continue
                    B=adj(G,m+1);assert off(G,m+1,());twin+=1
                    if not served(G,m+1,B,names(B),-1):
                        tb+=1
                        if firstt is None:firstt=(m,E,y)
        g=[b for a,b in E if b-a==1][0]
        if all(a<g<=b for a,b in E):
            for w in (g-1,g):
                if w and len(A[w])==1:   # leaf beside the throat: takes the length-1 bracket, comes off, its neighbour is then beside the throat
                    tips+=1;u=A[w][0];r=[(a-(a>w),b-(b>w)) for a,b in E if w not in (a,b)];u2=u-(u>w)
                    if abs(u-w)!=1 or not off(E,m,(w,)):tipbad+=1
                    elif r:
                        h=[b for a,b in r if b-a==1][0]
                        if not(all(a<h<=b for a,b in r) and u2 in(h-1,h)):tipbad+=1
            # spider with centre v on slot 0, at least 3 legs: throat beside a dot w of a leg, w the tip of its (shortened) leg
            if len(A[0])>=3 and all(len(A[x])<=2 for x in range(1,m)):
                for w in (g-1,g):
                    if w and len(A[w])==1:
                        split+=1
                        others=[x for x in range(1,m) if len(A[x])==1 and x!=w]
                        if any(dist(A)[x]>1 for x in others):first=('long leg',m,E,w)
print('v a leaf but does not come off alone',vpair)
print('spare outside the far end: P lines',spare,'P lost',sb)
print('twin steps on P lines',twin,'result not a P line',tb,'first (dots, line, leaf doubled)',firstt)
print('leaf beside the throat, not v:',tips,'exceptions to the tip remark',tipbad)
print('spider centred at v, throat beside a leg tip w: lines',split,'with another leg longer than 1:',first)
