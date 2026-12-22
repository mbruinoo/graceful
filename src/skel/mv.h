// Lines of T' (v on slot 0) as arrays a[l] = left end of the arc of length l; steps that put j new slots in and re-place at most k old arcs.
#pragma once
#include <bits/stdc++.h>
#include <omp.h>
using namespace std; typedef unsigned long long u64;
static inline u64 mix(u64 x){x^=x>>30;x*=0xbf58476d1ce4e5b9ULL;x^=x>>27;x*=0x94d049bb133111ebULL;return x^(x>>31);}
const int MXN=130;
typedef vector<short> Arr;                 // a[1..N]
struct Tgt{string code,sk;int s,p,N;vector<int> par,L;vector<vector<int>> K;vector<u64> h;array<short,MXN> hist;int dv,dp;   // tree T' = skeleton with leaf numbers
 static u64 comb(bool m,u64 sum){return mix((m?0x9e3779b97f4a7c15ULL:0x1234567ULL)+sum);}
 bool parse(const string&c){code=c;K.clear();L.clear();par.clear();sk="";vector<int> S;p=-1;for(size_t i=0;i<c.size();){if(c[i]=='('||c[i]=='['){int u=K.size();K.push_back({});par.push_back(S.empty()?-1:S.back());if(S.size())K[S.back()].push_back(u);if(c[i]=='[')p=u;S.push_back(u);sk+=c[i];i++;int x=0;while(isdigit(c[i]))x=x*10+c[i++]-'0';L.push_back(x);}else{sk+=c[i];S.pop_back();i++;}}
  s=K.size();N=s-1;for(int x:L)N+=x;if(N>=MXN-4)return false;h.assign(s,0);u64 lf=mix(comb(false,0)*3+0x77);for(int u=s-1;u>=0;u--){u64 t=lf*L[u];for(int w:K[u])t+=mix(h[w]*3+0x77);h[u]=comb(u==p,t);}
  hist.fill(0);for(int u=0;u<s;u++){int d=K[u].size()+L[u]+(u>0);hist[d]++;hist[1]+=L[u];if(!u)dv=d;if(u==p)dp=d;}return true;}};
struct G{int N;vector<int> adj[MXN];void build(const Arr&a,int n){N=n;for(int i=0;i<=N;i++)adj[i].clear();for(int l=1;l<=N;l++){adj[a[l]].push_back(a[l]+l);adj[a[l]+l].push_back(a[l]);}}
 u64 hs(int x,int par,int m){u64 t=0;for(int c:adj[x])if(c!=par)t+=mix(hs(c,x,m)*3+0x77);return Tgt::comb(x==m,t);} };
// gaps g (between slot g-1 and g, 1..N+1) at which a new leaf fits, with the node it hangs on: f(g,node)
template<class F> static void readyGaps(const Arr&a,int N,F f){static thread_local int cov[MXN+2],mn[MXN+2];for(int g=0;g<=N+1;g++){cov[g]=0;mn[g]=0;}for(int l=N;l>=1;l--)for(int g=a[l]+1;g<=a[l]+l;g++){cov[g]++;mn[g]=l;}
 for(int g=1;g<=N+1;g++){int k=cov[g];if(k==0||mn[g]==N-k+1){int q=g-(N+1-k);if(q>=0&&q<g)f(g,q);q=g+N-k;if(q<=N)f(g,q);}}}
static int readyAt(const Arr&a,const Tgt&T,G&g){int N=T.N,r=0;int last=-1;vector<int> c;readyGaps(a,N,[&](int,int q){if(q>0)c.push_back(q);});if(c.empty())return 0;sort(c.begin(),c.end());g.build(a,N);if((int)g.adj[0].size()!=T.dv)return 0;for(int q:c)if(q!=last){last=q;if((int)g.adj[q].size()==T.dp&&g.hs(0,-1,q)==T.h[0]){r=q;break;}}return r;}
// text of T = T' + y in the format of src/ready/cert ("slot:leaves .. y")
static string fmt(const Arr&a,const Tgt&T,int p,G&g){int N=T.N,gp=-1;readyGaps(a,N,[&](int x,int q){if(q==p&&gp<0)gp=x;});auto up=[&](int x){return x>=gp?x+1:x;};g.build(a,N);vector<int> at(T.s);vector<string> o(T.s);
 function<void(int,int,int)> rec=[&](int u,int x,int px){at[u]=x;vector<int> ch;vector<int> lf;for(int c:g.adj[x])if(c!=px){if(g.adj[c].size()==1)lf.push_back(up(c));else ch.push_back(c);}sort(lf.begin(),lf.end());o[u]=to_string(up(x))+":";for(size_t i=0;i<lf.size();i++)o[u]+=(i?",":"")+to_string(lf[i]);vector<char> us(ch.size(),0);for(int w:T.K[u])for(size_t i=0;i<ch.size();i++)if(!us[i]&&g.hs(ch[i],x,p)==T.h[w]){us[i]=1;rec(w,ch[i],x);break;}};
 rec(0,0,-1);string r=T.code+" |";for(auto&q:o)r+=" "+q;return r+" "+to_string(gp);}
// read a line of T, give T' (drop y); keepy: leave y in (then p has one leaf more)
static bool readT(const string&ln,Arr&a,int&N,bool keepy,string&code){size_t b=ln.find(" |");code=ln.substr(0,b);Tgt T;if(!T.parse(code))return false;stringstream ss(ln.substr(b+2));string t;vector<int> X(T.s);vector<pair<int,int>> E;for(int u=0;u<T.s;u++){ss>>t;size_t k=t.find(':');X[u]=stoi(t.substr(0,k));stringstream q(t.substr(k+1));string e;while(getline(q,e,','))E.push_back({X[u],stoi(e)});}int y;ss>>y;for(int u=1;u<T.s;u++)E.push_back({X[T.par[u]],X[u]});if(keepy)E.push_back({X[T.p],y});N=E.size();a.assign(N+1,-1);for(auto&e:E){int i=e.first,j=e.second;if(!keepy){i-=i>y;j-=j>y;}int l=abs(i-j);if(l<1||l>N||a[l]>=0)return false;a[l]=min(i,j);}return true;}
struct Stepper{ // old arcs O (stretched) ; choose R of size k to take out; put missing lengths back so that the tree is T and the line is ready at p
 const Tgt&T;int N;G g;function<bool(const Arr&,int)> f;Arr a;int comp[MXN];int deg[MXN];array<short,MXN> hd;int dist;long work=0,cap;bool stop=false;vector<int> miss;mt19937_64*rnd=nullptr;
 Stepper(const Tgt&t,function<bool(const Arr&,int)> F,long c):T(t),N(t.N),f(F),cap(c){a.assign(N+1,-1);}
 void ch(int x,int d){int o=deg[x];auto b=[&](int i,int e){dist-=abs(hd[i]);hd[i]+=e;dist+=abs(hd[i]);};b(o,1);b(o+d,-1);deg[x]=o+d;}   // hd = target - have
 void add(size_t i){if(stop)return;if(i==miss.size()){if(dist==0&&deg[0]==T.dv){int p=readyAt(a,T,g);if(p&&f(a,p))stop=true;}return;}
  int rem=miss.size()-i;if(dist>4*rem||deg[0]>T.dv||deg[0]+rem<T.dv)return;if(++work>cap){stop=true;return;}int l=miss[i];for(int x=0;x+l<=N;x++){int A=comp[x],B=comp[x+l];if(A==B)continue;ch(x,1);ch(x+l,1);if(dist<=4*(rem-1)){int sv[MXN];bool last=rem==1;if(!last){memcpy(sv,comp,sizeof(int)*(N+1));for(int q=0;q<=N;q++)if(comp[q]==B)comp[q]=A;}a[l]=x;add(i+1);a[l]=-1;if(!last)memcpy(comp,sv,sizeof(int)*(N+1));}ch(x+l,-1);ch(x,-1);if(stop)return;}}
 void base(const vector<pair<int,int>>&F){ // forest arcs (left,len), distinct lengths
  fill(a.begin(),a.end(),-1);int uf[MXN];for(int i=0;i<=N;i++){uf[i]=i;deg[i]=0;}hd=T.hist;hd[0]-=N+1;function<int(int)> fd=[&](int x){while(uf[x]!=x)x=uf[x]=uf[uf[x]];return x;};for(auto&e:F){a[e.second]=e.first;deg[e.first]++;deg[e.first+e.second]++;uf[fd(e.first)]=fd(e.first+e.second);}for(int i=0;i<=N;i++){hd[0]++;hd[deg[i]]--;comp[i]=fd(i);}dist=0;for(int i=0;i<MXN;i++)dist+=abs(hd[i]);
  miss.clear();for(int l=N;l>=1;l--)if(a[l]<0)miss.push_back(l);}
 // O: all old arcs after stretching (left,len); take out exactly k of them
 void run(vector<pair<int,int>> O,int k){if(rnd)shuffle(O.begin(),O.end(),*rnd);int m=O.size();vector<vector<int>> by(N+2);for(int i=0;i<m;i++)by[O[i].second].push_back(i);vector<int> col;for(int l=1;l<=N;l++){if(by[l].size()>2)return;if(by[l].size()==2)col.push_back(l);}if((int)col.size()>k)return;vector<char> out(m,0);int fre=k-col.size();
  function<void(size_t,int,int)> rec=[&](size_t c,int fromi,int left){if(stop)return;if(c<col.size()){for(int q=0;q<2;q++){int i=by[col[c]][q];out[i]=1;rec(c+1,0,left);out[i]=0;}return;}if(left){for(int i=fromi;i<m;i++)if(!out[i]&&by[O[i].second].size()==1){out[i]=1;rec(c,i+1,left-1);out[i]=0;if(stop)return;}
     // also both of a colliding pair
     for(int l:col)for(int q=0;q<2;q++)if(!out[by[l][q]]&&by[l][q]>=fromi){int i=by[l][q];out[i]=1;rec(c,i+1,left-1);out[i]=0;if(stop)return;}return;}
    vector<pair<int,int>> F;for(int i=0;i<m;i++)if(!out[i])F.push_back(O[i]);base(F);if(dist<=4*(int)miss.size())add(0);};rec(0,0,fre);}
 // j new slots at gaps (between slot g-1 and g; g=1..n+1), old line b with n arcs
 void step(const Arr&b,int n,int j,int k){vector<int> gs(j);long c0=cap;int off=0;if(rnd&&j){off=(*rnd)()%(n+1);cap=max(c0/(n+1),20000L);}function<void(int,int)> ins=[&](int i,int from){if(stop)return;if(i==j){vector<pair<int,int>> O;for(int l=1;l<=n;l++){int x=b[l],y=x+l,X=x,Y=y;for(int g:gs){X+=x>=g;Y+=y>=g;}O.push_back({X,Y-X});}run(O,k);return;}for(int g=from;g<=n+1;g++){int G0=g;if(off&&i==0){G0=1+(g-1+off)%(n+1);work=0;}gs[i]=G0;ins(i+1,G0);if(off&&i==0&&work>cap)stop=false;}};ins(0,1);}
};
