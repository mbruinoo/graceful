// recbig.cpp lamlo lamhi rule seconds seed [mode]: random inner trees, lam at e, random margins (R>=e+1, L>=1); BFS with the short cast only (rule bits as recipe.cpp). Winning = slot below e under e.
// bit 256: ways out of the owners of all d<=e
// mode 0 uniform order random; 1 longest first (deep hub-hung long brackets); 2 greedy hostile: prefers seats keeping slots < e away from e and out at the hub
#include <bits/stdc++.h>
using namespace std; typedef vector<signed char> P; int l,L,R,E,rule;
int sl(int x){return x<0||x>=l?l:x;}
struct T{int par[80],own[80],who[80];};
void tree(const P&a,T&t){ static int g[80][160],gd[80][160],dg[80];for(int i=0;i<=l;i++)dg[i]=0;for(int d=1;d<=l;d++){int u=sl(a[d]),v=sl(a[d]+d);g[u][dg[u]]=v;gd[u][dg[u]++]=d;g[v][dg[v]]=u;gd[v][dg[v]++]=d;}
  int q[80],n=0;bool s[80]={};q[n++]=l;s[l]=1;for(int h=0;h<n;h++){int u=q[h];for(int k=0;k<dg[u];k++){int w=g[u][k];if(!s[w])s[w]=1,t.par[w]=u,t.own[w]=gd[u][k],t.who[gd[u][k]]=w,q[n++]=w;}}}
bool win(T&t){for(int z=0;z<E;z++){int y=z;while(y!=l&&y!=E)y=t.par[y];if(y==E)return 1;}return 0;}
int solve(const P&s0,int cap,int&seen){ set<P> S{s0};vector<P> q{s0};vector<int> d{0};T t;tree(s0,t);if(win(t))return 0;
  for(size_t h=0;h<q.size();h++){if((int)q.size()>cap){seen=q.size();return -2;}tree(q[h],t);bool al[80]={};auto way=[&](int z){while(z!=l&&z!=E){al[t.own[z]]=1;z=t.par[z];}};auto top=[&](int z){while(t.par[z]!=l)z=t.par[z];return z;};
    if(rule&1)al[1]=1;if(rule&2)way(E-1);if(rule&4)for(int z=0;z<E;z++)way(z);if(rule&8)for(int k=1;k<=E;k++)al[k]=1;if(rule&16)for(int z=0;z<l;z++)if(t.par[z]==l)al[t.own[z]]=1;if(rule&32)al[t.own[top(E-1)]]=1;if(rule&64)way(t.who[1]);if(rule&256)for(int k=1;k<=E;k++)way(t.who[k]);if(rule&128)for(int k=1;k<l;k++)al[k]=1;al[l]=0;
    for(int k=1;k<l;k++)if(al[k]){int o=t.who[k];bool in[80]={};for(int z=0;z<l;z++){int y=z;while(y!=l&&y!=o)y=t.par[y];in[z]=y==o;}P a=q[h];int p0=a[k];for(int x=-L;x+k<=l-1+R;x++)if(x!=p0&&in[sl(x)]!=in[sl(x+k)]){a[k]=x;if(!S.insert(a).second)continue;T u;tree(a,u);if(win(u))return d[h]+1;q.push_back(a);d.push_back(d[h]+1);}}}
  seen=q.size();return -1;}
int main(int c,char**v){int lo=atoi(v[1]),hi=atoi(v[2]);rule=atoi(v[3]);double sec=atof(v[4]);mt19937 g(atoi(v[5]));int mode=c>6?atoi(v[6]):0;int show=c>7?atoi(v[7]):99;map<int,long>H;int sh=0;auto t0=chrono::steady_clock::now();long n=0;
  while(chrono::duration<double>(chrono::steady_clock::now()-t0).count()<sec){l=lo+g()%(hi-lo+1);E=1+g()%min(l-1,mode?4:l-1);R=E+1+(g()%2?0:g()%l);L=1+(g()%2?g()%3:g()%l);
    P a(l+1);vector<int>p(l+1);iota(p.begin(),p.end(),0);auto f=[&](int x){while(p[x]!=x)x=p[x]=p[p[x]];return x;};a[l]=E;p[E]=l;vector<int>lab;for(int k=l-1;k;k--)lab.push_back(k);if(mode==0)shuffle(lab.begin(),lab.end(),g);bool ok=1;
    for(int k:lab){vector<int>o,o2;for(int x=-L;x+k<=l-1+R;x++)if(f(sl(x))!=f(sl(x+k))){o.push_back(x);int u=sl(x),w=sl(x+k);bool bad=(u==E||w==E);if(!bad)o2.push_back(x);}if(o.empty()){ok=0;break;}auto&w=(mode==2&&!o2.empty())?o2:o;a[k]=w[g()%w.size()];p[f(sl(a[k]))]=f(sl(a[k]+k));}
    if(!ok)continue;n++;int seen=0,r=solve(a,20000,seen);H[r]++;if((r==-1||r>=show)&&sh++<4){printf("  %d: lam %d L %d R %d e %d (seen %d):",r,l,L,R,E,seen);for(int k=l;k;k--)printf(" %d:%d~%d",k,a[k],a[k]+k);puts("");}}
  printf("lam %d..%d rule %d mode %d n %ld:",lo,hi,rule,mode,n);for(auto&x:H)printf(" %d:%ld",x.first,x.second);puts("");}
