"""figures/leafy.png: left, what stands on the numbers near the end (table for leaf share 1/5); right, the taper a/t for small shares."""
import json,math
import matplotlib;matplotlib.use('Agg');import matplotlib.pyplot as plt
d=json.load(open('src/blurred/leafy_law_1_5.json'));Q,T,R=d['Q'],d['T'],d['R'];S={tuple(e[:-1]):e[-1]/Q for e in d['sol']}
full=lambda i:i in(11,12,13,14,16,28,29) or i>=31
def J(k,t,i,j):
    if not full(i) or j<21 or i+j+t<36 or abs(i-j)>R: return 0
    return S.get((k,'w%d'%t,i-j),0) if i+j>=T else S.get((k,t,i,j),0)
fig,(a,b)=plt.subplots(1,2,figsize=(13,4.6))
X=[i for i in range(11,125) if full(i)];C=[];L=[]
for i in X:
    v={k:sum(J(k,t,i,j) for j in range(21,i+R+1) for t in(0,1))/2 for k in('I','1','2')};C.append(v['I']/2);L.append(v['2'])
s=[max(0,1-c-l) for c,l in zip(C,L)]
a.bar(X,C,1,color='#9aa7b5',label='nodes with no special role');a.bar(X,s,1,bottom=C,color='#d1495b',label='centres of extra stars (12 leaves each)');a.bar(X,L,1,bottom=[c+q for c,q in zip(C,s)],color='#7fb069',label='leaves kept for the end')
a.set_xlabel('distance from the left end, in blocks (white: used by the longest lengths)');a.set_ylabel('share of the free numbers');a.set_ylim(0,1.32);a.legend(loc='upper center',ncol=1,fontsize=9);a.set_title('What stands where when 1 in 5 numbers gets a waiting leaf',fontsize=11)
A=(9+2*1)/(4*math.log(2))
for r,c in((.05,'#e08e0b'),(.02,'#7a3e9d')):
    t=list(range(60,400));b.plot(t,[max(r,A/x) for x in t],color=c,label='leaf share %g far away'%r)
b.set_xlabel('distance from the end, in blocks');b.set_ylabel('share of leaves needed');b.set_ylim(0,.075);b.legend();b.set_title('Few leaves: the share may come down only like 1/distance\n(rough form of the taper, not a finished plan)',fontsize=11)
plt.tight_layout();plt.savefig('figures/leafy.png',dpi=140)
