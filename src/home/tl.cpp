// The survivor of tour.cpp on more nodes. For every tree T on n+1 nodes (v largest degree, not the star): some leaf y not on v so that every R line of T-y has within RAD steps (var, J) a line
// ready for y whose insert is an R line?  R=0 any line, 1 TL (two longest brackets on v).  usage: tl n var J RAD R
#include "lib.h"
#include <atomic>
vector<pair<string,vector<U>>> allp(int n){int N=n-1;struct P{U k;array<char,16>p;};vector<P>pre;function<void(int,U,array<char,16>)>sp=[&](int l,U k,array<char,16>p){if(l==max(0,N-4)){pre.push_back({k,p});return;}for(int i=0;i+l<=N;i++){if(p[i]==p[i+l])continue;auto q=p;for(auto&x:q)if(x==p[i])x=p[i+l];sp(l-1,k|((U)i<<(4*(l-1))),q);}};array<char,16>p0;for(int i=0;i<16;i++)p0[i]=i;sp(N,0,p0);unordered_map<string,vector<U>>R;
 #pragma omp parallel
 {unordered_map<string,vector<U>>L;Adj a;function<void(int,U,array<char,16>)>rec=[&](int l,U k,array<char,16>p){if(!l){int dg[16]={0};for(int t=1;t<=N;t++)dg[at(k,t)]++,dg[at(k,t)+t]++;for(int i=1;i<n;i++)if(dg[i]>dg[0])return;adj(k,N,a);L[code(a,0,-1)].push_back(k);return;}for(int i=0;i+l<=N;i++){if(p[i]==p[i+l])continue;auto q=p;for(auto&x:q)if(x==p[i])x=p[i+l];rec(l-1,k|((U)i<<(4*(l-1))),q);}};
  #pragma omp for schedule(dynamic,1)
  for(size_t i=0;i<pre.size();i++)rec(max(0,N-4),pre[i].k,pre[i].p);
  #pragma omp critical
  for(auto&e:L){auto&r=R[e.first];r.insert(r.end(),e.second.begin(),e.second.end());}}
 vector<pair<string,vector<U>>>G(make_move_iterator(R.begin()),make_move_iterator(R.end()));sort(G.begin(),G.end(),[](auto&a,auto&b){return a.second.size()>b.second.size();});return G;}
int main(int c,char**v){int n=atoi(v[1]),N=n-1;Dist D{N,atoi(v[2])};int J=atoi(v[3]),RAD=atoi(v[4]),R=atoi(v[5]);auto G=allp(n);map<string,int>good;map<int,long>why;long noR=0;
 #pragma omp parallel for schedule(dynamic,1)
 for(size_t g=0;g<G.size();g++){auto&A=G[g].second;int m=A.size();vector<vector<int>>M(m);vector<char>in(m);bool some=0;for(int i=0;i<m;i++){M[i]=D.ms(A[i]);in[i]=!R||(at(A[i],N)==0&&at(A[i],N-1)==0);some|=in[i];}
  map<string,vector<char>>P;map<string,string>tn;Adj a;for(int t=0;t<m;t++){U k=A[t];adj(k,N,a);for(int s=1;s<=N+1;s++){int K=0,mn=99;for(int l=1;l<=N;l++){int i=at(k,l);if(i<s&&s<=i+l)K++,mn=min(mn,l);}if(K&&mn!=N-K+1)continue;int d=N+1-K;for(int q:{s-d,s+d}){if(q<=0||q>N+1)continue;int p=q-(q>s);if(a[p].size()>=a[0].size())continue;int z=0;for(int l=1;l<=N+1;l++){int lo,ln;if(l<=N){int i=at(k,l),j=i+l;lo=i+(i>=s);ln=j+(j>=s)-lo;}else lo=min(s,q),ln=d;if(ln>=N&&lo==0)z++;}
     string pc=code(a,0,-1,p);auto&w=P[pc];if(w.empty()){w.assign(m,0);auto b=a;b.push_back({p});b[p].push_back(n);
       #pragma omp critical
       {good.emplace(tn[pc]=code(b,0,-1),0);}}if(!R||z==2)w[t]=1;}}}
  if(!some){
   #pragma omp critical
   noR++;
   continue;}
  auto near=[&](int x,int y){return D.d(A[x],M[x],A[y],M[y])<=J;};
  for(auto&e:P){int&gd=good.find(tn[e.first])->second;int now;
    #pragma omp critical
    now=gd;if(now)continue;auto&w=e.second;vector<int>fr,un;for(int i=0;i<m;i++)(w[i]?fr:un).push_back(i);auto left=[&]{for(int x:un)if(in[x])return true;return false;};
    for(int r=1;r<=RAD&&left()&&fr.size();r++){vector<int>u2,f2;for(int x:un){if(r==RAD&&!in[x])continue;bool h=0;for(int f:fr)if(near(x,f)){h=1;break;}(h?f2:u2).push_back(x);}un=u2;fr=f2;}
    if(!left())
    #pragma omp critical
    gd=1;}}
 long bad=0,tot=0;string ex;for(auto&e:good){if(e.first.find("((",1)==string::npos)continue;tot++;if(!e.second){if(bad++<8)ex+="   "+e.first+"\n";}}
 printf("T on %d nodes, var %d J %d, within %d steps, R=%s: trees %ld, FAILS for %ld; T' without an R line %ld\n%s",n+1,D.var,J,RAD,R?"TL":"any",tot,bad,noR,ex.c_str());}
