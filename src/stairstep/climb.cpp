// climb.cpp lam L R e seconds seed cap: hill-climbing for inner trees where sliding lam off e is hard. All brackets < lam may jump. Score = lines looked at by breadth-first search before the first win.
#include <bits/stdc++.h>
using namespace std; typedef vector<short> P; int l,L,R,E; const int M=260;
int sl(int x){return x<0||x>=l?l:x;}
struct T{int par[M],who[M],tin[M],tout[M];};
void tree(const P&a,T&t){static int hd[M],nx[2*M],to[2*M],dd[2*M];int m=0;fill(hd,hd+l+1,-1);auto ad=[&](int u,int v,int d){to[m]=v;dd[m]=d;nx[m]=hd[u];hd[u]=m++;};for(int d=1;d<=l;d++){int u=sl(a[d]),v=sl(a[d]+d);ad(u,v,d);ad(v,u,d);}
  static int st[M],it[M];int n=0,c=0;st[n++]=l;t.par[l]=-1;it[l]=hd[l];t.tin[l]=c++;while(n){int u=st[n-1];int e=it[u];if(e<0){t.tout[u]=c;n--;continue;}it[u]=nx[e];int w=to[e];if(w==t.par[u])continue;t.par[w]=u;t.who[dd[e]]=w;it[w]=hd[w];t.tin[w]=c++;st[n++]=w;}}
bool in(const T&t,int z,int o){return t.tin[z]>=t.tin[o]&&t.tin[z]<t.tout[o];}
bool win(const T&t){for(int z=0;z<E;z++)if(in(t,z,E))return 1;return 0;}
// quick test: does jump k -> x make a win? the cut piece must hold a low slot and its new parent lie below E (or be E)
struct Hs{size_t operator()(const P&a)const{size_t h=1469598103934665603ull;for(short x:a)h=(h^(x+999))*1099511628211ull;return h;}};
pair<int,long> bfs(const P&s,long cap){T t;tree(s,t);if(win(t))return{0,0};unordered_set<P,Hs> S{s};vector<P>q{s};vector<int>d{0};for(size_t h=0;h<q.size();h++){tree(q[h],t);
    for(int k=1;k<l;k++){int o=t.who[k];bool low=0;for(int z=0;z<E;z++)low|=in(t,z,o);if(!low)continue;for(int x=-L;x+k<=l-1+R;x++){int u=sl(x),v=sl(x+k);bool a=in(t,u,o),b=in(t,v,o);if(a!=b&&in(t,a?v:u,E))return{d[h]+1,(long)q.size()};}}
    if((long)q.size()<cap)for(int k=1;k<l;k++){int o=t.who[k],p0=q[h][k];for(int x=-L;x+k<=l-1+R;x++)if(x!=p0&&in(t,sl(x),o)!=in(t,sl(x+k),o)){P a=q[h];a[k]=x;if(S.insert(a).second)q.push_back(a),d.push_back(d[h]+1);}}
    else if(h>200000)return{-2,(long)q.size()};}
  return{(long)q.size()<cap?-1:-2,(long)q.size()};}
int main(int c,char**v){l=atoi(v[1]);L=atoi(v[2]);R=atoi(v[3]);E=atoi(v[4]);double sec=atof(v[5]);mt19937 g(atoi(v[6]));long cap=atol(v[7]);auto t0=chrono::steady_clock::now();auto el=[&]{return chrono::duration<double>(chrono::steady_clock::now()-t0).count();};map<int,long>H;P best;pair<int,long>B{0,0};long tries=0;int rs=0;
  while(el()<sec){rs++;P a(l+1);while(1){vector<int>p(l+1);iota(p.begin(),p.end(),0);auto f=[&](int x){while(p[x]!=x)x=p[x]=p[p[x]];return x;};a[l]=E;p[E]=l;bool ok=1;vector<int>lab;for(int k=l-1;k;k--)lab.push_back(k);if(g()%2)shuffle(lab.begin(),lab.end(),g);for(int k:lab){vector<int>o;for(int x=-L;x+k<=l-1+R;x++)if(f(sl(x))!=f(sl(x+k)))o.push_back(x);if(o.empty()){ok=0;break;}a[k]=o[g()%o.size()];p[f(sl(a[k]))]=f(sl(a[k]+k));}if(ok)break;}
    auto s=bfs(a,cap);tries++;H[s.first]++;int stale=0;while(stale<60+3*l&&el()<sec){P b=a;int m=1+g()%3;for(int i=0;i<m;i++){T t;tree(b,t);for(int y=0;y<20;y++){int k=1+g()%(l-1),x=-L+g()%(l+L+R-k),o=t.who[k];if(x!=b[k]&&in(t,sl(x),o)!=in(t,sl(x+k),o)){b[k]=x;break;}}}
      auto r=bfs(b,cap);tries++;H[r.first]++;auto sc=[](pair<int,long>z){return z.first<0?make_pair(99,z.second):z;};if(sc(r)>=sc(s)){stale=sc(r)>sc(s)?0:stale+1;s=r;a=b;}else stale++;if(sc(s)>sc(B))B=s,best=a;}}
  printf("lam %d L %d R %d e %d: %ld lines, %d restarts, jumps:",l,L,R,E,tries,rs);for(auto&x:H)printf(" %d:%ld",x.first,x.second);printf(" | hardest %d jumps, %ld lines seen",B.first,B.second);if(l<=24&&best.size())for(int k=l;k;k--)printf(" %d:%d~%d",k,best[k],best[k]+k);puts("");}
