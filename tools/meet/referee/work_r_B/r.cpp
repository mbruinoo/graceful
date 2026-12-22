// r.cpp n [def|list]: ("list": only prints T = T' + y for every row outside the exception of R*) referee B's own count.  Rows (T', v, p), deg v >= 3, p != v up to symmetry, come from a separate generator of rooted trees (level sequences), not from the
// lines, so a tree without a line would show as a zero.  Every graceful tree line on n nodes is gone through (v = slot 0).  No Lemma 1.
// "def": readiness is tested by putting y in at every slot and looking at the lengths; default: sorted-gap rule (the two are compared for small n).
// Output: one line per row: code(p marked []), deg v, p leaf in T'?, most leaves on a node other than v, count I.
#include <bits/stdc++.h>
#include <atomic>
#include <thread>
using namespace std; typedef unsigned long long U;
static inline U mx(U x){x^=x>>31;x*=0x7fb5d329728ea185ULL;x^=x>>27;x*=0x81dadef4bc2dd44dULL;return x^(x>>33);}
int n,N; bool DEF;
struct Row{int tree,p;}; vector<vector<signed char>> trees; vector<Row> rows; vector<U> key; vector<int> val; U mask; atomic<U>*cnt; atomic<U> total{0},miss{0};
int look(U k){U i=k&mask;while(key[i]){if(key[i]==k)return val[i];i=(i+1)&mask;}return -1;}
void put(U k,int v){U i=k&mask;while(key[i]){if(key[i]==k){puts("COLLISION");exit(1);}i=(i+1)&mask;}key[i]=k;val[i]=v;}
void tdown(const int*ord,const int*par,U*ok){U h[20];for(int i=0;i<n;i++)h[i]=0x51ed27;for(int i=n-1;i>=0;i--){int u=ord[i];h[u]=mx(h[u]+0x1234567890abcdULL);if(i)h[par[u]]+=mx(h[u]^0x5555);}
  ok[0]=mx(h[0]+7);for(int i=1;i<n;i++){int u=ord[i];ok[u]=mx(ok[par[u]]*3+h[u]);}}
struct W{int lo[20],p[20],deg0=0;unsigned over[20];U tot=0;
 int f(int x){while(p[x]!=x)x=p[x];return x;}
 void line(){if(deg0<3)return;tot++;int c[20]={0};bool any=false;
  if(!DEF){for(int g=1;g<=N;g++){unsigned m=over[g];int k=__builtin_popcount(m);if(m!=(((1u<<k)-1)<<(N-k)))continue;int x=g-(N-k+1);if(x>0)c[x]++,any=true;x=g+N-k;if(x<=N)c[x]++,any=true;}}
  else for(int q=1;q<=N;q++)for(int s=1;s<=N+1;s++){unsigned m=0;for(int l=1;l<=N;l++){int a=lo[l],b=a+l;a+=a>=s;b+=b>=s;m|=1u<<(b-a);}int a=q+(q>=s);m|=1u<<abs(a-s);if(m==((1u<<(N+2))-2))c[q]++,any=true;}
  if(!any)return;
  int a[20][20],d[20]={0},ord[20],par[20];for(int l=1;l<=N;l++){int i=lo[l];a[i][d[i]++]=i+l;a[i+l][d[i+l]++]=i;}
  int z=0;ord[z++]=0;par[0]=-1;for(int i=0;i<z;i++){int u=ord[i];for(int j=0;j<d[u];j++){int w=a[u][j];if(w!=par[u]){par[w]=u;ord[z++]=w;}}}
  U ok[20];tdown(ord,par,ok);for(int q=1;q<=N;q++)if(c[q]){int r=look(ok[q]);if(r<0)miss++;else cnt[r].fetch_add(c[q],memory_order_relaxed);}}
 void rec(int l){if(!l){line();return;}if(deg0+l<3)return;for(int i=0;i+l<=N;i++){int x=f(i),y=f(i+l);if(x==y)continue;p[x]=y;lo[l]=i;for(int g=i+1;g<=i+l;g++)over[g]|=1u<<(l-1);if(!i)deg0++;
   rec(l-1);if(!i)deg0--;for(int g=i+1;g<=i+l;g++)over[g]&=~(1u<<(l-1));p[x]=x;}}};
int main(int c,char**v){n=atoi(v[1]);N=n-1;DEF=c>2;
 vector<int>L(n);for(int i=0;i<n;i++)L[i]=i;                       // Beyer-Hedetniemi
 vector<vector<U>> oks;vector<array<int,4>> info;
 while(1){int par[20],ord[20],d[20]={0};par[0]=-1;ord[0]=0;for(int i=1;i<n;i++){ord[i]=i;int j=i-1;while(L[j]!=L[i]-1)j--;par[i]=j;d[j]++;}

  if(d[0]>=3){vector<signed char>P(n);for(int i=0;i<n;i++)P[i]=par[i];trees.push_back(P);U ok[20];tdown(ord,par,ok);set<U>S;int lv[20]={0};for(int i=1;i<n;i++)if(!d[i])lv[par[i]]++;int mo=0;for(int i=1;i<n;i++)mo=max(mo,lv[i]);
   for(int i=1;i<n;i++)if(S.insert(ok[i]).second){rows.push_back({(int)trees.size()-1,i});oks.push_back({ok[i]});info.push_back({d[0],d[i]==0,mo,0});}}
  int p=n-1;while(p>=0&&L[p]<=1)p--;if(p<0)break;int q=p-1;while(L[q]!=L[p]-1)q--;for(int i=p;i<n;i++)L[i]=L[i-(p-q)];}
 if(c>2&&string(v[2])=="list"){for(size_t i=0;i<rows.size();i++){if(info[i][1]&&info[i][2]>=2)continue;auto&P=trees[rows[i].tree];vector<vector<int>>ch(n);for(int j=1;j<n;j++)ch[P[j]].push_back(j);function<void(int)>g=[&](int u){putchar(40);for(int w:ch[u])g(w);if(u==rows[i].p)fputs("[]",stdout);putchar(41);};g(0);puts("");}return 0;}
 U sz=1;while(sz<rows.size()*3)sz*=2;mask=sz-1;key.assign(sz,0);val.assign(sz,0);for(size_t i=0;i<rows.size();i++)put(oks[i][0],i);
 cnt=new atomic<U>[rows.size()];for(size_t i=0;i<rows.size();i++)cnt[i]=0;
 atomic<int> job{0};vector<thread>T;int D=min(4,N);for(int t=0;t<4;t++)T.emplace_back([&]{W w;while(1){int z=job++;if(z>=120)break;for(int i=0;i<n;i++)w.p[i]=i;memset(w.over,0,sizeof w.over);w.deg0=0;
   int s[5]={0,z%2,z/2%3,z/6%4,z/24};bool ok=true;if(D<4&&z)break;if(D<4){w.rec(N);continue;}
   for(int q=0;q<5&&ok;q++){int l=N-q;if(l<1){ok=(s[q]==0);continue;}if(s[q]+l>N){ok=false;break;}int a=w.f(s[q]),b=w.f(s[q]+l);if(a==b){ok=false;break;}w.p[a]=b;w.lo[l]=s[q];if(!s[q])w.deg0++;for(int g=s[q]+1;g<=s[q]+l;g++)w.over[g]|=1u<<(l-1);}
   if(ok)w.rec(max(0,N-5));}total+=w.tot;});for(auto&t:T)t.join();
 fprintf(stderr,"n %d trees %zu rows %zu lines(deg v>=3) %llu misses %llu\n",n,trees.size(),rows.size(),(U)total,(U)miss);
 for(size_t i=0;i<rows.size();i++){auto&P=trees[rows[i].tree];vector<vector<int>>ch(n);for(int j=1;j<n;j++)ch[P[j]].push_back(j);
  function<string(int)>g=[&](int u){vector<string>q;for(int w:ch[u])q.push_back(g(w));sort(q.begin(),q.end());string s=u==rows[i].p?"[":"(";for(auto&x:q)s+=x;return s+(u==rows[i].p?"]":")");};
  printf("%s %d %d %d %llu\n",g(0).c_str(),info[i][0],info[i][1],info[i][2],(U)cnt[i]);}}
