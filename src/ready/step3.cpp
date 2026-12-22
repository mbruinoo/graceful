// Run 3: which step reaches each row. usage: step3 nmin nmax.  Prints rows without a legal leaf step, with the least gaps for leaf / pair, by legality.
// legality of the smaller row (S,p): S = strict (v keeps 3, p no leaf); X = R* (p may be a leaf if no node but v has two leaves); F = any with v of degree 3
#include "lines.h"
static bool alone(const Line&M,int N,int z,int d){for(int l=1;l<=N;l++){int x=M.a[l];bool ov=x<z&&z<x+l;if(l>d&&!ov)return false;if(l<d&&ov)return false;}return true;}
static Cut liftS(const Line&M,int N,vector<int> z){Cut c;memset(c.a,255,16);memset(c.b,254,16);sort(z.begin(),z.end());int sh[17],k=0;for(int i=0;i<=N;i++){if(k<(int)z.size()&&z[k]==i){sh[i]=-1;k++;}else sh[i]=i-k;}
  for(int l=1;l<=N;l++){int x=sh[M.a[l]],y=sh[M.a[l]+l];if(x<0||y<0)continue;int d=y-x;if(c.a[d]==255)c.a[d]=x;else if(c.b[d]==254)c.b[d]=x;}return c;}
static Tree prune(const Tree&t,const vector<int>&z){Tree u=t;for(int x:z){int w=u.adj[x][0];auto&A=u.adj[w];A.erase(find(A.begin(),A.end(),x));u.adj[x].clear();}return u;}
static int legal(const Tree&u,int p){ // 3 strict, 2 R*, 1 free, 0 no
  if(u.adj[0].size()<3)return 0;if(u.adj[p].empty())return 0;if(u.adj[p].size()>1)return 3;for(int x=1;x<17;x++)if(x<u.n&&u.adj[x].size()){int c=0;for(int y:u.adj[x])c+=u.adj[y].size()==1;if(c>=2)return 1;}return 2;}
struct Info{string name;long cnt;u8 best,weak;};
static void needed(int n,unordered_map<u64,vector<Line>>&W){int N=n-1,T=omp_get_max_threads();vector<unordered_map<u64,vector<Line>>> P(T);
  #pragma omp parallel for schedule(static,1)
  for(int id=0;id<T;id++){Tree t;Enum e;e.N=N;e.mindeg=3;e.f=[&](const Line&L){unsigned m=readyMask(L.a,N);if(!m)return;build(L,N,t);for(int p=1;p<=N;p++)if(m>>p&1){u64 h=hsh(t,0,-1,p);if(W.count(h))P[id][h].push_back(L);}};e.run(0,id,T);}
  for(auto&Q:P)for(auto&k:Q){auto&v=W[k.first];v.insert(v.end(),k.second.begin(),k.second.end());}}
int main(int c,char**v){int a=atoi(v[1]),b=atoi(v[2]);for(int n=a;n<=b;n++){int N=n-1,T=omp_get_max_threads();vector<unordered_map<u64,Info>> P(T);
  #pragma omp parallel for schedule(static,1)
  for(int id=0;id<T;id++){Tree t;Enum e;e.N=N;e.mindeg=3;auto&Q=P[id];e.f=[&](const Line&L){unsigned m=readyMask(L.a,N);if(!m)return;build(L,N,t);bool have=false;vector<int> off;
     for(int p=1;p<=N;p++)if(m>>p&1){if(t.adj[p].size()<2)continue;u64 h=hsh(t,0,-1,p);auto&I=Q[h];if(!I.cnt++)I.name=nm(t,0,-1,p);if(I.best==3)continue;
       if(!have){have=true;for(int z=1;z<=N;z++)if(t.adj[z].size()==1&&alone(L,N,z,abs(z-t.adj[z][0])))off.push_back(z);}
       for(int z:off){int q=t.adj[z][0];int g;if(I.weak<1)I.weak=1;{Line S;memset(&S,0,16);for(int l=1;l<=N;l++){int x=L.a[l],y=x+l;if(x==z||y==z)continue;x-=x>z;y-=y>z;S.a[y-x]=x;}int pp=p-(p>z);if(!(readyMask(S.a,N-1)>>pp&1))continue;}if(q==0)g=t.adj[0].size()>3?3:0;else if(q==p&&t.adj[p].size()==2)g=legal(prune(t,{z}),p);else g=3;if(g>I.best)I.best=g;}}};e.run(0,id,T);}
  unordered_map<u64,Info> A;for(auto&Q:P)for(auto&k:Q){auto&I=A[k.first];if(I.name.empty())I.name=k.second.name;I.cnt+=k.second.cnt;I.best=max(I.best,k.second.best);I.weak=max(I.weak,k.second.weak);}
  long ct[4]={0};for(auto&k:A)ct[k.second.best]++;printf("n=%d rows %zu; leaf step strict %ld, only R* %ld, only free %ld, none %ld\n",n,A.size(),ct[3],ct[2],ct[1],ct[0]);fflush(stdout);
  unordered_map<u64,vector<Line>> R,W1,W2;for(auto&k:A)if(k.second.best<3)R[k.first];if(R.empty())continue;needed(n,R);
  struct It{int g;u64 h;Cut c;int off;};vector<pair<u64,vector<It>>> jobs;
  for(auto&k:R){vector<It> its;Tree t;for(auto&M:k.second){build(M,N,t);int p=0;unsigned m=readyMask(M.a,N);for(int q=1;q<=N;q++)if(m>>q&1&&hsh(t,0,-1,q)==k.first){p=q;break;}
     vector<int> nd;for(int z=1;z<=N;z++)if(z!=p)nd.push_back(z);
     for(int z:nd)if(t.adj[z].size()==1){Tree u=prune(t,{z});int g=legal(u,p);if(g){u64 h=hsh(u,0,-1,p);W1[h];its.push_back({g,h,liftS(M,N,{z}),1});}
       for(int y:nd)if(y!=z&&u.adj[y].size()==1&&(t.adj[y].size()>1||y>z)){Tree w=prune(u,{y});int g2=legal(w,p);if(g2){u64 h=hsh(w,0,-1,p);W2[h];its.push_back({g2,h,liftS(M,N,{z,y}),2});}}}}
     jobs.push_back({k.first,its});}
  needed(n-1,W1);needed(n-2,W2);vector<string> out;map<string,int> tally;
  #pragma omp parallel for schedule(dynamic,1)
  for(size_t i=0;i<jobs.size();i++){int g[3][4];for(auto&r:g)for(int&x:r)x=99;for(auto&I:jobs[i].second){auto&S=I.off==1?W1[I.h]:W2[I.h];for(auto&L:S){int d=N-I.off-same(I.c,L);for(int q=1;q<=I.g;q++)g[I.off][q]=min(g[I.off][q],d);}}
     auto&I=A[jobs[i].first];char bf[300];auto s=[&](int x){return x==99?string("-"):to_string(x);};
     string q=" leaf "+s(g[1][3])+"/"+s(g[1][2])+"/"+s(g[1][1])+"  pair "+s(g[2][3])+"/"+s(g[2][2])+"/"+s(g[2][1]);
     #pragma omp critical
     {out.push_back("  "+q+"  lines "+to_string(I.cnt)+(I.weak?"":"  NOWEAK")+"  "+I.name);tally["strict leaf>0, pair "+s(g[2][3])+", least of both "+s(min(g[1][3],g[2][3]))]++;}}
  for(auto&k:tally)printf("  %s: %d\n",k.first.c_str(),k.second);sort(out.begin(),out.end());for(auto&o:out)puts(o.c_str());fflush(stdout);}}
