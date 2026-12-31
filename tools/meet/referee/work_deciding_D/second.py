"""Second search, no code shared with dd.cpp: exact cover-free backtracking along a fixed node order (depth first from the first
spine node), all-different places and sums only, plus one prune: the sum of all edge sums is fixed. Writes C++ and runs it.
usage: python3 second.py   -> f322002 (first spine node with two forked nodes) at several pairs; f = letters 3 and 3"""
import subprocess,sys,os,tempfile
def tree(w):
    side=[];E=[];sp=[]
    def nd(s): side.append(s); return len(side)-1
    for i,c in enumerate(w):
        s=i&1; v=nd(s)
        if sp: E.append((sp[-1],v))
        sp.append(v)
        for h in {'f':'33','c':'13','a':'11','b':'12','d':'22','e':'23'}.get(c,c):
            if h=='0': continue
            a=nd(1-s); E.append((v,a))
            for _ in range(int(h)-1): E.append((a,nd(s)))
    return side,E,sp[0],sp[-1]
C=r'''
#include <cstdio>
#include <cstdlib>
int n,S[64],par[64],A[2],P,Q,F,L,pl[64];unsigned long long us[2],um;long nodes;
// nodes are numbered so that par[v]<v; leaves are filled last by "smallest missing sum"
int nl,inner[64],ni,cap[64];
bool leaves(int k){nodes++;if(!k)return true;int s=__builtin_ctzll(~um);
 for(int j=0;j<ni;j++){int v=inner[j];if(!cap[v])continue;int x=s-pl[v],o=!S[v];if(x<0||x>=A[o]||us[o]>>x&1)continue;
  cap[v]--;us[o]|=1ull<<x;um|=1ull<<s;bool r=leaves(k-1);cap[v]++;us[o]&=~(1ull<<x);um&=~(1ull<<s);if(r)return true;}return false;}
bool go(int j){nodes++;if(j==ni)return leaves(nl);int v=inner[j],o=S[v];for(int x=0;x<A[o];x++){if(v==F?x!=P:v==L?x!=Q:((us[o]>>x&1)||(S[F]==o&&x==P)||(S[L]==o&&x==Q)))continue;
  int s=j?x+pl[par[v]]:-1;if(j&&(um>>s&1))continue;pl[v]=x;us[o]|=1ull<<x;if(j)um|=1ull<<s;bool r=go(j+1);us[o]&=~(1ull<<x);if(j)um&=~(1ull<<s);if(r)return true;}return false;}
int main(int c,char**a){int t=1;n=atoi(a[t++]);F=atoi(a[t++]);L=atoi(a[t++]);P=atoi(a[t++]);Q=atoi(a[t++]);int d[64]={};for(int v=0;v<n;v++){S[v]=atoi(a[t++]);A[S[v]]++;}par[0]=-1;for(int v=1;v<n;v++){par[v]=atoi(a[t++]);d[v]++;d[par[v]]++;}
 for(int v=0;v<n;v++)if(d[v]>1||v==F||v==L)inner[ni++]=v;else{nl++;cap[par[v]]++;}
 bool r=go(0);printf("%s, %ld positions\n",r?"FOUND":"none (complete)",nodes);}
'''
d=tempfile.mkdtemp();open(d+'/s.cpp','w').write(C);subprocess.check_call(['g++','-O2','-o',d+'/s',d+'/s.cpp'])
jobs=[('f322002',4,5),('f322002',4,6),('f322002',3,5),('f0013022',4,5),('c031313',2,3),('3131313',2,4),('3131313',3,5),('3131313',2,6)]
ps=[]
for w,p,q in jobs:
    side,E,f,l=tree(w);par={b:a for a,b in E}
    ps.append((w,p,q,len(side),subprocess.Popen(['timeout','150',d+'/s']+list(map(str,[len(side),f,l,p,q]+side+[par[v] for v in range(1,len(side))])),stdout=subprocess.PIPE,text=True)))
    if len(ps)%4==0:
        for x in ps[-4:]: print(x[0],'n=%d'%x[3],(x[1],x[2]),x[4].communicate()[0].strip() or 'time limit',flush=True)
