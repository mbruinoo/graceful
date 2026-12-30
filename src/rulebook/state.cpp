// Which bounded state can every tree keep between star cuts? Rule S (leaves of each cut star consecutive, lengths left
// in at most LB blocks = 2), any cut order, chosen as we go. Extra conditions on EVERY rest:
//   N=b  the numbers left form at most b blocks        E  one block of lengths starts at 1 or ends at n-1
//   K=k  at most k nodes of the rest carry a number already (they must be remembered)
//   W=w  the numbers already on nodes of the rest form at most w blocks
//   M    within each block of waiting numbers, the sizes of the cut-off branches are monotone
//   O    as M, but one direction across ALL waiting numbers
//   J    every joint already numbered sits at an end of a block of numbers left (counting itself as left)
//   P    rule S+ (leaves and joint on one side of the centre), extra column only
// Usage: ./state flags nmax            all trees 4..nmax, first trees that break ("flags" e.g. N2E or N3EJ)
//        ./state flags rand n count seconds    random trees; a failure there means "not found"
#include <bits/stdc++.h>
#include <omp.h>
using namespace std; typedef uint64_t u; typedef vector<vector<int>> G;
struct Flags{int nb=64,k=64,w=64;bool M=false,O=false;bool E=false,J=false,P=false;} F;
static inline int runs(u x){return __builtin_popcountll(x&~(x<<1));}
struct Solver{const G&g;int n;vector<int>lab;u in=0,num=0,len=0;/* numbers and lengths LEFT */long long budget=LLONG_MAX;unordered_set<string>dead;mt19937 rg;bool rnd=false;
 Solver(const G&g_):g(g_),n(g_.size()),lab(n,-1){in=n==64?~0ull:(1ull<<n)-1;num=in;len=in&~1ull;}
 int deg(int v){int d=0;for(int w:g[v])d+=in>>w&1;return d;}
 int far(int s,int*d){vector<int>q{s};for(int i=0;i<n;i++)d[i]=-1;d[s]=0;for(size_t i=0;i<q.size();i++)for(int w:g[q[i]])if((in>>w&1)&&d[w]<0){d[w]=d[q[i]]+1;q.push_back(w);}return q.back();}
 string key(){string k((char*)&in,8);k.append((char*)&num,8);k.append((char*)&len,8);for(int v=0;v<n;v++)if((in>>v&1)&&lab[v]>=0){k+=(char)v;k+=(char)lab[v];}return k;}
 bool stateOK(u N,u L,u keep){ // the conditions on a rest: N numbers left, L lengths left, keep = its nodes
  if(runs(L)>2)return false;
  if(F.M){ // within a block of waiting numbers, the sizes of what was cut from them only go up, or only go down
   int sz[64];u z=0;for(u m=keep;m;m&=m-1){int v=__builtin_ctzll(m);if(lab[v]<0)continue;int c=0;u seen=keep,st_=1ull<<v;while(st_){int a=__builtin_ctzll(st_);st_&=st_-1;for(int b:g[a])if(!(seen>>b&1)){seen|=1ull<<b;st_|=1ull<<b;c++;}}sz[lab[v]]=c;z|=1ull<<lab[v];}
   bool up=true,dn=true;int prev=-2,ps=0;for(u m=z;m;m&=m-1){int x=__builtin_ctzll(m);if(x!=prev+1&&!F.O){up=dn=true;}else if(prev>=0){if(sz[x]<ps)up=false;if(sz[x]>ps)dn=false;if(!up&&!dn)return false;}prev=x;ps=sz[x];}}
  if(F.w<64){u z=0;for(u m=keep;m;m&=m-1){int v=__builtin_ctzll(m);if(lab[v]>=0)z|=1ull<<lab[v];}if(runs(z)>F.w)return false;}
  if(F.k<64){int c=0;for(u m=keep;m;m&=m-1)c+=lab[__builtin_ctzll(m)]>=0;if(c>F.k)return false;}
  if(F.E&&L&&!(L>>1&1)&&!(L>>(n-1)&1))return false;
  if(F.nb<64){u free=N;for(u m=keep;m;m&=m-1){int v=__builtin_ctzll(m);if(lab[v]>=0)free|=1ull<<lab[v];}if(runs(free)>F.nb)return false;}
  if(F.J){u free=N;for(u m=keep;m;m&=m-1){int v=__builtin_ctzll(m);if(lab[v]>=0)free|=1ull<<lab[v];}for(u m=keep;m;m&=m-1){int v=__builtin_ctzll(m);int x=lab[v];if(x>=0&&x>0&&x<n-1&&(free>>(x-1)&1)&&(free>>(x+1)&1))return false;}}
  return true;}
 // last stage: diameter <= 2, any numbers; lengths used by the star must be exactly those left
 bool core(){vector<int>nodes;for(u m=in;m;m&=m-1)nodes.push_back(__builtin_ctzll(m));int c=nodes[0];for(int v:nodes)if(deg(v)>deg(c))c=v;
  vector<int>rest;int fixedn=0;for(int v:nodes)if(v!=c){if(lab[v]>=0)rest.insert(rest.begin()+fixedn++,v);else rest.push_back(v);}
  for(int x=0;x<n;x++){if(lab[c]>=0?x!=lab[c]:!(num>>x&1))continue;u N=num&~(lab[c]>=0?0:1ull<<x),L=len;bool ok=true;
   for(int i=0;i<fixedn;i++){int l=abs(lab[rest[i]]-x);if(!(L>>l&1)){ok=false;break;}L&=~(1ull<<l);}
   if(!ok)continue;
   // the free leaves: any distinct free numbers using up the remaining lengths
   int need=rest.size()-fixedn;if(__builtin_popcountll(L)!=need)continue;
   function<bool(u,u,int)>rec=[&](u Lr,u Nr,int i)->bool{if(!Lr)return true;if(--budget<0)return false;int l=63-__builtin_clzll(Lr);for(int y:{x-l,x+l})if(y>=0&&y<n&&(Nr>>y&1)){lab[rest[i]]=y;if(rec(Lr&~(1ull<<l),Nr&~(1ull<<y),i+1))return true;lab[rest[i]]=-1;}return false;};
   if(rec(L,N,fixedn)){lab[c]=x;return true;}}
  return false;}
 bool solve(){
  int d[64];int s=__builtin_ctzll(in);int x=far(s,d);int y=far(x,d);int D=d[y];if(D<=2)return core();
  if(--budget<0)return false;string k;bool memo=n<=20;if(memo){k=key();if(dead.count(k))return false;}
  int e[64];far(y,e);u cs=0;for(int v=0;v<n;v++)if((in>>v&1)&&(d[v]==D||e[v]==D))for(int w:g[v])if(in>>w&1)cs|=1ull<<w;
  vector<int>C;for(u m=cs;m;m&=m-1)C.push_back(__builtin_ctzll(m));
  stable_sort(C.begin(),C.end(),[&](int a,int b){return deg(a)>deg(b);});
  struct M{int c,x,s,j;vector<int>L;u big;};vector<M>mv;
  for(int c:C){vector<int>L;int j=-1;for(int w:g[c])if(in>>w&1){if(deg(w)==1)L.push_back(w);else j=w;}
   // leaves already numbered (they were joints): the block must be exactly theirs plus free numbers
   int k_=L.size();u got=0;for(int v:L)if(lab[v]>=0)got|=1ull<<lab[v];
   for(int cv=0;cv<n;cv++){if(lab[c]>=0?cv!=lab[c]:!(num>>cv&1))continue;u N1=num&~(lab[c]>=0?0:1ull<<cv);
    for(int st=0;st+k_<=n;st++){u R=((1ull<<k_)-1)<<st;if(R>>cv&1)continue;if((got&R)!=got)continue;u newR=R&~got;if((N1&newR)!=newR)continue;
     int lo=st>cv?st-cv:cv-(st+k_-1);u FL=((1ull<<k_)-1)<<lo;if((len&FL)!=FL)continue;u L1=len&~FL,N2=N1&~newR;
     for(int xv=0;xv<n;xv++){if(lab[j]>=0?xv!=lab[j]:!(N2>>xv&1))continue;int l=abs(cv-xv);if(!(L1>>l&1))continue;if(F.P&&((st>cv)!=(xv>cv)))continue;
      u keep=in&~(1ull<<c);for(int v:L)keep&=~(1ull<<v);int old=lab[j];lab[j]=xv;u N3=lab[j]==old?N2:N2; // the joint stays in the rest
      bool ok=stateOK(N3&~(old<0?1ull<<xv:0),L1&~(1ull<<l),keep);lab[j]=old;if(ok)mv.push_back({c,cv,st,j,L,(FL|1ull<<l)});}}}}
  if(rnd)shuffle(mv.begin(),mv.end(),rg);
  stable_sort(mv.begin(),mv.end(),[](const M&a,const M&b){return a.big>b.big;}); // longest lengths first
  if(rnd&&mv.size()>1)for(size_t i=0;i+1<mv.size();i++)if(rg()%8==0)swap(mv[i],mv[i+1+rg()%min<size_t>(6,mv.size()-i-1)]);
  for(auto&m:mv){u in0=in,num0=num,len0=len;vector<int>lab0=lab;
   int k_=m.L.size();u got=0;for(int v:m.L)if(lab[v]>=0)got|=1ull<<lab[v];
   // give the block's free numbers to the unnumbered leaves (every way, when more than one leaf is free)
   vector<int>un;for(int v:m.L)if(lab[v]<0)un.push_back(v);vector<int>vals;for(int q=m.s;q<m.s+k_;q++)if(!(got>>q&1))vals.push_back(q);
   if(lab[m.c]<0){lab[m.c]=m.x;num&=~(1ull<<m.x);}if(lab[m.j]<0){}
   for(size_t i=0;i<un.size();i++){lab[un[i]]=vals[i];num&=~(1ull<<vals[i]);}
   int l=abs(m.x-(lab[m.j]>=0?lab[m.j]:-1));(void)l;
   int xv=-1;(void)xv;
   in&=~(1ull<<m.c);for(int v:m.L)in&=~(1ull<<v);
   u FL=m.big;len&=~FL;
   // the joint's number is the one that gives the joining length in FL
   u star=0;for(int v:m.L){int q=abs(lab[v]-m.x);star|=1ull<<q;}int jl=__builtin_ctzll(FL&~star);
   vector<int>tries;if(lab0[m.j]>=0)tries={lab0[m.j]};else for(int q:{m.x-jl,m.x+jl})if(q>=0&&q<n&&(num>>q&1)&&(!F.P||((m.s>m.x)==(q>m.x))))tries.push_back(q);
   for(int q:tries){u num1=num;if(lab0[m.j]<0){lab[m.j]=q;num&=~(1ull<<q);}else if(abs(m.x-q)!=jl)continue;
    if(stateOK(num,len,in)&&solve())return true;num=num1;if(budget<0)break;}
   in=in0;num=num0;len=len0;lab=lab0;if(budget<0)return false;}
  if(memo&&budget>=0)dead.insert(k);return false;}
 bool verify(){u a=0,b=0;for(int v=0;v<n;v++){if(lab[v]<0||(a>>lab[v]&1))return false;a|=1ull<<lab[v];for(int w:g[v])if(w>v){int l=abs(lab[v]-lab[w]);if(b>>l&1)return false;b|=1ull<<l;}}return true;}
};
string ahu(const G&g,int v,int p){vector<string>c;for(int w:g[v])if(w!=p)c.push_back(ahu(g,w,v));sort(c.begin(),c.end());string s="(";for(auto&x:c)s+=x;return s+")";}
string canon(const G&g){int n=g.size();vector<int>d(n),q;for(int i=0;i<n;i++){d[i]=g[i].size();if(d[i]<=1)q.push_back(i);}int left=n;size_t h=0;while(left>2){size_t e=q.size();left-=e-h;for(;h<e;h++)for(int w:g[q[h]])if(--d[w]==1)q.push_back(w);}string best;for(size_t i=h;i<q.size();i++){string s=ahu(g,q[i],-1);if(best.empty()||s<best)best=s;}return best;}
string edges(const G&g){string s;for(size_t i=0;i<g.size();i++)for(int j:g[i])if(j>(int)i)s+=to_string(i)+"-"+to_string(j)+" ";return s;}
int main(int ac,char**av){string f=av[1];for(size_t i=0;i<f.size();i++){if(f[i]=='N')F.nb=f[++i]-'0';else if(f[i]=='E')F.E=1;else if(f[i]=='K')F.k=f[++i]-'0';else if(f[i]=='W')F.w=f[++i]-'0';else if(f[i]=='J')F.J=1;else if(f[i]=='M')F.M=1;else if(f[i]=='O')F.M=F.O=1;else if(f[i]=='P')F.P=1;}
 if(string(av[2])=="rand"){int n=atoi(av[3]),cnt=atoi(av[4]);double T=atof(av[5]);vector<G>V;mt19937 r(n);for(int q=0;q<cnt;q++){G g(n);for(int i=1;i<n;i++){int p=r()%i;g[i].push_back(p);g[p].push_back(i);}V.push_back(g);}int ok=0;
  #pragma omp parallel for num_threads(4) schedule(dynamic,1) reduction(+:ok)
  for(int q=0;q<cnt;q++){double t0=omp_get_wtime();for(int it=0;omp_get_wtime()-t0<T;it++){Solver S(V[q]);S.rnd=it>0;S.rg.seed(it);S.budget=3000;if(S.solve()){if(!S.verify()){puts("BUG");exit(1);}ok++;break;}}}
  printf("%s random trees of %d nodes: found %d of %d (%.0f s each at most)\n",f.c_str(),n,ok,cnt,T);return 0;}
 if(string(av[2])=="tree"){stringstream ss(av[3]);vector<pair<int,int>>E;string t;int n=0;while(ss>>t){int a=stoi(t),b=stoi(t.substr(t.find('-')+1));E.push_back({a,b});n=max({n,a+1,b+1});}G g(n);for(auto&e:E){g[e.first].push_back(e.second);g[e.second].push_back(e.first);}
  double T=atof(av[4]),t0=omp_get_wtime();if(T==0){Solver S(g);bool r=S.solve();if(r&&!S.verify())puts("BUG");puts(r?"found":"NONE (exhaustive)");return 0;}for(int it=0;omp_get_wtime()-t0<T;it++){Solver S(g);S.rnd=it>0;S.rg.seed(it);S.budget=3000+200*(it%20);if(S.solve()){if(!S.verify()){puts("BUG");return 1;}puts("found");return 0;}}puts("not found");return 0;}
 int nmax=atoi(av[2]);vector<G>V{G(1)};double start=omp_get_wtime();
 for(int n=2;n<=nmax;n++){vector<G>nx;unordered_set<string>seen;for(auto&g:V)for(int v=0;v<(int)g.size();v++){G h=g;h.push_back({v});h[v].push_back(h.size()-1);if(seen.insert(canon(h)).second)nx.push_back(h);}V=nx;if(n<4)continue;
  vector<char>bad(V.size(),0);
  #pragma omp parallel for num_threads(4) schedule(dynamic,4)
  for(int i=0;i<(int)V.size();i++){Solver S(V[i]);if(!S.solve())bad[i]=1;else if(!S.verify()){puts("BUG");exit(1);}}
  int c=0;for(char b:bad)c+=b;printf("%s n %d trees %zu no build %d (%.0f s)\n",f.c_str(),n,V.size(),c,omp_get_wtime()-start);
  int sh=0;for(size_t i=0;i<V.size();i++)if(bad[i]&&sh<5){printf("B %d %s\n",n,edges(V[i]).c_str());sh++;}fflush(stdout);
  if(c)break;}}
