// Ring size of an arbitrary tree.  In a line the longest k brackets form a SHELL when they are a tree on the k+1 outermost slots, everything else lying in
// one gap under all of them.  k=0 (v alone) and k=n-1 (all) count as shells.  rho(line) = largest number of nodes between two shells that follow each other;
// rho(T,v) = the least over all graceful lines with v on slot 0.   usage: rho n   prints for v of largest degree, and for all v, how many have each rho
#include "lines.h"
int main(int c,char**v){int n=atoi(v[1]);struct I{int r=99;string s;bool big;int bare;};vector<unordered_map<u64,I>>M(omp_get_max_threads());
 all_lines(n,false,[&](const int*p,int th){int lo=0,hi=n,k0=0,r=0;for(int k=1;k<n;k++){int l=n-k;lo=max(lo,p[l]);hi=min(hi,p[l]+l);if(k==n-1||(lo<hi&&lo+1+n-hi==k+1))r=max(r,k-k0),k0=k;}
  T t;t.clear(n);for(int l=1;l<n;l++)t.add(p[l],p[l]+l);u64 S[24];u64 h=t.down(0,-1,S);I&e=M[th][h];if(e.s.empty()){e.s=t.name(0,-1);e.big=true;for(int i=1;i<n;i++)e.big&=t.dg[i]<=t.dg[0];
   function<int(int,int)>bp=[&](int u,int q)->int{int m=0;for(int i=0;i<t.dg[u];i++)if(t.nb[u][i]!=q){int w=t.nb[u][i],x=1,y=u;while(t.dg[w]==2){int z=t.nb[w][0]==y?t.nb[w][1]:t.nb[w][0];y=w;w=z;x++;}m=max(m,x);m=max(m,bp(t.nb[u][i],u));}return m;};e.bare=bp(0,-1);}e.r=min(e.r,r);});
 map<string,I>A;for(auto&m:M)for(auto&e:m){I&x=A[e.second.s];int r=min(x.r,e.second.r);x=e.second;x.r=r;}
 map<int,int>B,C;map<int,vector<string>>ex;map<int,int>mb;for(auto&e:A){C[e.second.r]++;if(e.second.big){B[e.second.r]++;if(ex[e.second.r].size()<4)ex[e.second.r].push_back(e.first);}}
 if(getenv("DEG")){map<int,map<int,int>>Z;map<pair<int,int>,string>zz;for(auto&e:A)if(e.second.big){int d=0,k=0;for(char ch:e.first){k+=ch=='('?1:-1;if(ch=='('&&k==2)d++;}Z[d][e.second.r]++;zz[{d,e.second.r}]=e.first;}for(auto&z:Z){printf("  n %d deg v %d:",n,z.first);for(auto&q:z.second)printf(" %d:%d",q.first,q.second);printf("   e.g. %s\n",zz[{z.first,z.second.rbegin()->first}].c_str());}return 0;}
 printf("n %d v largest:",n);for(auto&e:B)printf(" %d:%d",e.first,e.second);printf(" | all v:");for(auto&e:C)printf(" %d:%d",e.first,e.second);puts("");auto e=ex.rbegin();printf("   largest %d:",e->first);for(auto&s:e->second)printf(" %s",s.c_str());puts("");}
