// all.cpp N1 N2 MAXDEG [B]: exact slot sets of all rooted branches; every node at most MAXDEG edges, the edge above the root counted.
// mode "every": runs through EVERY line of every free tree (no early stop) and tests the balance rule on each.
// mode "need": looks only for (node, place) allowed by balance; a "no" is a finished search.
// output per branch: string f slotmask balancemask
#include "slots.hpp"
#include <omp.h>
int main(int c,char**v){int a=atoi(v[1]),b=atoi(v[2]),D=atoi(v[3]);bool every=string(v[4])=="every";
 auto R=rooted(b,D-1);
 for(int n=max(a,2);n<=b;n++){unordered_set<string>F;
  vector<string>rr=R[n]; // roots with <= D-1 children hit every free tree that has max degree <= D (take a leaf as root)
  vector<string>fc(rr.size());
  #pragma omp parallel for schedule(dynamic,256)
  for(size_t i=0;i<rr.size();i++)fc[i]=freecanon(parse(rr[i]));
  for(auto&x:fc)F.insert(x);vector<string>f(F.begin(),F.end());sort(f.begin(),f.end());ll lines=0,bad=0,solves=0,viol=0,mx=0;map<string,array<u32,3>>res;
  #pragma omp parallel for schedule(dynamic,1) reduction(+:lines,bad,solves,viol) reduction(max:mx)
  for(size_t i=0;i<f.size();i++){Tree t=parse(f[i]);auto bal=Bal::masks(t);vector<u32>got(n,0);vector<string>cn(n);map<string,vector<int>>orb;for(int x=0;x<n;x++){cn[x]=canon(t,x,-1);orb[cn[x]].push_back(x);}
   Solver S;S.limit=0;vector<int>col(n);
   auto harvest=[&](){vector<int>dg(n);int su=0;for(int x=0;x<n;x++){int d=t.ad[x].size();su+=(d-1)*(2*S.pos[x]-(S.sz[S.col[x]]-1))*(d>1);}
     // definition check from scratch: labels, lengths, gap
     u32 L=0,P=0;for(int x=0;x<n;x++){int lx=S.col[x]?n-1-S.pos[x]:S.pos[x];P|=1u<<lx;for(int y:t.ad[x])if(y>x){int ly=S.col[y]?n-1-S.pos[y]:S.pos[y];L|=1u<<abs(lx-ly);if((lx<S.sz[0])==(ly<S.sz[0]))bad++;}}
     if(P!=(1u<<n)-1||L!=(1u<<n)-2)bad++;
     if(su)viol++;lines++;for(int x=0;x<n;x++)got[x]|=1u<<S.pos[x];};
   auto spread=[&](){for(auto&o:orb){u32 m=0;for(int x:o.second)m|=got[x];int fz=0;
      for(int x:o.second){got[x]=m;}}};
   auto mirror=[&](){for(int x=0;x<n;x++){int k=S.sz[S.col[x]];u32 m=got[x];for(int p=0;p<k;p++)if(m>>p&1)got[x]|=1u<<(k-1-p);}};
   if(every){S.init(t,0);S.onsol=[&]{harvest();return false;};S.go();solves++;spread();}
   else{for(auto&o:orb){int x=o.second[0];if((int)t.ad[x].size()>D-1)continue;for(int p=0;;p++){S.init(t,x);if(p>=S.sz[0])break;if(!(bal[x]>>p&1)||(got[x]>>p&1))continue;
       ll tot=0;bool done=false;for(int tr=0;tr<6&&!done;tr++){S.init(t,x);S.rnd=true;S.limit=tr<5?400<<tr:0;if(tr==5)S.rnd=false;S.onsol=[&]{harvest();return true;};S.put(x,p);S.go();tot+=S.nodes;done=!S.out;}
       mx=max(mx,tot);solves++;spread();mirror();spread();}}}
   vector<int>sz(2);S.init(t,0);
   #pragma omp critical
   for(auto&o:orb){int x=o.second[0];if((int)t.ad[x].size()<=D-1)res[cn[x]]={(u32)S.sz[S.col[x]],got[x],bal[x]};}
  }
  map<string,int>K;for(auto&r:res){u32 fl=(1u<<r.second[0])-1,s=r.second[1],b=r.second[2];int f=r.second[0];K["branches"]++;if(s==fl)K["full"]++;if(!s)K["none"]++;if(f%2&&s==(fl&~(1u<<f/2)))K["midonly"]++;if(s==b)K["S=bal"]++;if(s&~b)K["S not in bal"]++;if(b==0)K["bal empty"]++;K["miss"]+=__builtin_popcount(fl&~s);K["missbal"]+=__builtin_popcount(fl&~b);
    int rc=parse(r.first).ad[0].size();if(s!=b){if(s&&rc==1&&((b&~s)==(1u|1u<<(f-1))))K["tailtype"]++;else if(s)K["rest"]++;else K["none though bal"]++;}
    printf("%s %d %u %u\n",r.first.c_str(),f,s,b);}
  fprintf(stderr,"n %d free %zu lines %lld bad %lld balviolations %lld solves %lld maxnodes %lld",n,f.size(),lines,bad,viol,solves,mx);for(auto&k:K)fprintf(stderr," | %s %d",k.first.c_str(),k.second);fprintf(stderr,"\n");fflush(stdout);}
}
