// Referee A, independent program for ALLCAT.md. Written before opening any program in src/catpos/allcat/.
// Method: no joinings. Labellings are built from the outside in: the smallest and the largest edge sum still
// missing are looked at, all ways to realise each are listed, and the shorter list is branched on. Every
// labelling is tested from the definition (verify) before it counts; one labelling settles n (node, place)
// pairs, its inside out n more.
//   witness all N [limit] [seed]    every caterpillar with max degree 3 on N nodes
//   witness complete N              the same, search without limit, exceptions not skipped
//   witness words [limit] [seed]    words from stdin (interior letters; the two end leaves are added)
//   witness pairs [first limit] [total]   lines 'word node place' from stdin; prints the labelling found
// A word is the interior of a longest path: 1 = has a leaf, 0 = bare. n = 2 + letters + ones, n <= 64.
#include <bits/stdc++.h>
#include <omp.h>
using namespace std; typedef unsigned long long u64;
struct Rng{u64 s; u64 operator()(){s^=s<<13;s^=s>>7;s^=s<<17;return s;} int below(int k){return (*this)()%k;}};
struct Tree{int n; vector<array<int,3>> nb; vector<int> deg,side; int sz[2]; vector<pair<int,int>> E; string w;
 Tree(const string&w):w(w){int L=w.size()+2; n=L; for(char c:w)n+=c=='1'; nb.assign(n,{-1,-1,-1});deg.assign(n,0);side.assign(n,0);
  auto add=[&](int a,int b){nb[a][deg[a]++]=b;nb[b][deg[b]++]=a;};
  for(int i=0;i+1<L;i++)add(i,i+1); int k=L; for(int i=0;i<L-2;i++)if(w[i]=='1')add(i+1,k++);
  for(int i=0;i<L;i++)side[i]=i&1; for(int i=L;i<n;i++)side[i]=!side[nb[i][0]];
  sz[0]=sz[1]=0; for(int s:side)sz[s]++;
  for(int a=0;a<n;a++)for(int j=0;j<deg[a];j++)if(side[a]==0)E.push_back({a,nb[a][j]});}};
// the definition, nothing shared with the search
bool verify(const Tree&T,const int*pl){vector<char> a(T.sz[0]),b(T.sz[1]),s(T.n-1); int m=0;
 for(int v=0;v<T.n;v++){auto&q=T.side[v]?b:a; if(pl[v]<0||pl[v]>=(int)q.size()||q[pl[v]])return false; q[pl[v]]=1;}
 for(int v=0;v<T.n;v++)for(int j=0;j<T.deg[v];j++){int u=T.nb[v][j]; if(u>v){if(T.side[u]==T.side[v])return false;int x=pl[u]+pl[v]; if(x>=T.n-1||s[x])return false; s[x]=1;m++;}}
 return m==T.n-1;}
struct Opt{signed char x,px,y,py;};
struct Search{const Tree&T; Rng&R; int pl[64]; int at[2][64]; u64 S=0,full; long nodes=0,lim; 
 Search(const Tree&T,Rng&R,long lim):T(T),R(R),lim(lim){fill(pl,pl+64,-1);memset(at,-1,sizeof at);full=(T.n-1==64)?~0ull:((1ull<<(T.n-1))-1);}
 bool ok1(int w,int p,int except=-1){for(int j=0;j<T.deg[w];j++){int u=T.nb[w][j]; if(u!=except&&pl[u]>=0&&(S>>(p+pl[u])&1))return false;}return true;}
 u64 put(int w,int p){u64 m=0;pl[w]=p;at[T.side[w]][p]=w;for(int j=0;j<T.deg[w];j++){int u=T.nb[w][j];if(pl[u]>=0)m|=1ull<<(p+pl[u]);}S|=m;return m;}
 void unput(int w,u64 m){at[T.side[w]][pl[w]]=-1;pl[w]=-1;S&=~m;}
 int list(int s,Opt*o,int cap){int c=0; int lo=max(0,s-(T.sz[1]-1)),hi=min(s,T.sz[0]-1);
  for(int a=lo;a<=hi;a++){int b=s-a,u=at[0][a],v=at[1][b];
   if(u>=0&&v>=0)continue;
   if(u>=0||v>=0){int t=u>=0?u:v,p=u>=0?b:a; for(int j=0;j<T.deg[t];j++){int w=T.nb[t][j]; if(pl[w]<0&&ok1(w,p)){if(c>=cap)return cap;o[c++]={(signed char)w,(signed char)p,-1,0};}}}
   else for(auto&e:T.E)if(pl[e.first]<0&&pl[e.second]<0&&ok1(e.first,a)&&ok1(e.second,b)){
     // the two new nodes may not create equal sums with their other placed neighbours
     u64 m=0;bool g=true;for(int k=0;k<2;k++){int w=k?e.second:e.first,p=k?b:a;for(int j=0;j<T.deg[w];j++){int z=T.nb[w][j];if(pl[z]>=0){u64 q=1ull<<(p+pl[z]);if(m&q||p+pl[z]==s)g=false;m|=q;}}}
     if(!g)continue; if(c>=cap)return cap; o[c++]={(signed char)e.first,(signed char)a,(signed char)e.second,(signed char)b};}}
  return c;}
 int go(){ // 1 found, 0 none, -1 limit
  if(S==full)return 1; if(++nodes>lim)return -1;
  Opt A[400],B[400],*o=A; int lo=__builtin_ctzll(~S),hi=63-__builtin_clzll(full&~S);
  int c=list(lo,A,400); if(!c)return 0; if(c==400)abort();
  if(hi!=lo){int d=list(hi,B,c); if(d<c){o=B;c=d;}} 
  for(int i=0;i<c;i++){swap(o[i],o[i+R.below(c-i)]); Opt q=o[i]; u64 m=put(q.x,q.px),m2=0; if(q.y>=0)m2=put(q.y,q.py);
   int r=go(); if(r==1)return 1; if(q.y>=0)unput(q.y,m2); unput(q.x,m); if(r<0)return r;}
  return 0;}};
struct Res{long pairs=0,labs=0,bad=0,excused=0;vector<string> imp,open;};
bool excused(const Tree&T,int v,int p){int two=0,L=0;for(int d:T.deg)two+=d==2; if(two==1&&T.deg[v]==2)return p&1;
 if(two==T.n-2&&T.n%4==1&&T.deg[v]==1)return p==T.n/4; return false;}
void run(const Tree&T,Rng&R,long lim,bool skip,Res&r){int n=T.n; vector<vector<char>> cov(n); for(int v=0;v<n;v++)cov[v].assign(T.sz[T.side[v]],0);
 vector<pair<int,int>> todo; for(int v=0;v<n;v++)for(int p=0;p<(int)cov[v].size();p++){r.pairs++; if(excused(T,v,p)){r.excused++; if(skip)continue;} todo.push_back({v,p});}
 for(int i=(int)todo.size()-1;i>0;i--)swap(todo[i],todo[R.below(i+1)]);
 for(auto[v,p]:todo){if(cov[v][p])continue; int res=-1; long l=60,used=0; int M=T.sz[T.side[v]];
  while(res<0&&used<lim){Search s(T,R,l); s.put(v,p); res=s.go(); used+=s.nodes; l=l+l/8;
   if(res==1){int q[64]; if(!verify(T,s.pl)||s.pl[v]!=p){r.bad++;res=-2;break;} r.labs++; for(int u=0;u<n;u++)cov[u][s.pl[u]]=1;
    for(int u=0;u<n;u++)q[u]=T.sz[T.side[u]]-1-s.pl[u]; if(!verify(T,q))r.bad++; else for(int u=0;u<n;u++)cov[u][q[u]]=1;}}
  if(res<=0){string t=T.w+" node "+to_string(v)+" place "+to_string(p)+" of "+to_string(M)+(excused(T,v,p)?" excused":""); (res==0?r.imp:r.open).push_back(t);}}}
int main(int c,char**v){string mode=v[1];
 if(mode=="pairs"){string w;int x,p;long l0=c>2?atol(v[2]):20000,tot=c>3?atol(v[3]):200000000;while(cin>>w>>x>>p){Tree T(w);Rng R{0x9E3779B97F4A7C15ull^(x*977+p+1)};long used=0,l=l0;int r=-1;string o;
   while(r<0&&used<tot){Search s(T,R,l);s.put(x,p);r=s.go();used+=s.nodes;l+=l/16; if(r==1){if(!verify(T,s.pl)||s.pl[x]!=p)abort();for(int i=0;i<T.n;i++)o+=" "+to_string(s.pl[i]);}}
   cout<<w<<" "<<x<<" "<<p<<(r==1?" found":r==0?" IMPOSSIBLE":" open")<<" steps "<<used<<o<<endl;}return 0;} vector<string> W; long lim=2000000; u64 seed=1; bool skip=true;
 if(mode=="words"){string s;while(cin>>s)W.push_back(s); if(c>2)lim=atol(v[2]); if(c>3)seed=atol(v[3]);}
 else{int N=atoi(v[2]); if(c>3)lim=atol(v[3]); if(c>4)seed=atol(v[4]); if(mode=="complete"){lim=4e18;skip=false;}
  function<void(string&,int)> f=[&](string&s,int m){if(m==0){string t(s.rbegin(),s.rend()); if(s<=t)W.push_back(s);return;} s+='0';f(s,m-1);s.pop_back(); if(m>1){s+='1';f(s,m-2);s.pop_back();}}; string s; f(s,N-2);}
 Res tot; double t0=omp_get_wtime();
 #pragma omp parallel for schedule(dynamic,4)
 for(size_t i=0;i<W.size();i++){Tree T(W[i]); if(T.n>64)abort(); Rng R{(seed*1000003+i+1)*0x9E3779B97F4A7C15ull}; for(int k=0;k<5;k++)R(); Res r; run(T,R,lim,skip,r);
  #pragma omp critical
  {tot.pairs+=r.pairs;tot.labs+=r.labs;tot.bad+=r.bad;tot.excused+=r.excused; for(auto&x:r.imp){tot.imp.push_back(x);} for(auto&x:r.open){tot.open.push_back(x);cout<<"OPEN "<<x<<endl;}}}
 long ie=0;for(auto&x:tot.imp){if(x.find("excused")!=string::npos)ie++; else cout<<"IMPOSSIBLE "<<x<<"\n";}
 printf("%s %s trees %zu pairs %ld excused %ld labellings %ld failed-verify %ld impossible %zu (excused %ld) open %zu  %.1fs\n",mode.c_str(),c>2?v[2]:"",W.size(),tot.pairs,tot.excused,tot.labs,tot.bad,tot.imp.size(),ie,tot.open.size(),omp_get_wtime()-t0);}
