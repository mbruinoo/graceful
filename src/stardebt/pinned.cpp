// Star slicing: every graceful labelling of every tree on n nodes. Usage: ./chain n [dumpfile]
// For every tree and each of 120 one-sentence rules: is there a labelling and an order of slicing in which every slice obeys the rule?
#include <bits/stdc++.h>
#include <omp.h>
using namespace std; typedef unsigned __int128 B; typedef uint64_t u; typedef unsigned M;
static inline u mix(u x){x+=0x9e3779b97f4a7c15ULL;x=(x^(x>>30))*0xbf58476d1ce4e5b9ULL;x=(x^(x>>27))*0x94d049bb133111ebULL;return x^(x>>31);}
int n; const B ALL=((B)1<<120)-1; B at[3][6]; // at[axis][value]
static inline int runs(M x){return __builtin_popcount(x&~(x<<1));}
static inline int pc(M x){return __builtin_popcount(x);}
struct T{M adj[20];};
u rh(const T&t,int v,int p,M in){u s=0;for(M a=t.adj[v]&in;a;a&=a-1){int w=__builtin_ctz(a);if(w!=p)s+=rh(t,w,v,in);}return mix(s*0x2545F4914F6CDD1DULL+77);}
u rh2(const T&t,int v,int p,M in,int mk){u s=v==mk?12345:0;for(M a=t.adj[v]&in;a;a&=a-1){int w=__builtin_ctz(a);if(w!=p)s+=rh2(t,w,v,in,mk);}return mix(s*0x2545F4914F6CDD1DULL+77);}
void centre(const T&t,M in,int&a,int&b){while(pc(in)>2){M lf=0;for(M x=in;x;x&=x-1){int v=__builtin_ctz(x);if(pc(t.adj[v]&in)==1)lf|=1u<<v;}in&=~lf;}a=__builtin_ctz(in);in&=in-1;b=in?__builtin_ctz(in):-1;}
u th(const T&t,M in){int a,b;centre(t,in,a,b);u x=rh(t,a,-1,in);if(b<0)return x;u y=rh(t,b,-1,in);return x<y?mix(x)+y:mix(y)+x;}
int depth(const T&t,int v,int p,M in,M&deep){int d=0;M dp=1u<<v;for(M a=t.adj[v]&in;a;a&=a-1){int w=__builtin_ctz(a);if(w==p)continue;M q;int e=depth(t,w,v,in,q)+1;if(e>d){d=e;dp=q;}else if(e==d)dp|=q;}deep=dp;return d;}
// ends of longest paths
M ends(const T&t,M in,int&dia){M q,r;int v=__builtin_ctz(in);depth(t,v,-1,in,q);int x=__builtin_ctz(q);dia=depth(t,x,-1,in,q);int y=__builtin_ctz(q);depth(t,y,-1,in,r);return q|r;}
B stepmask(int n,M P,M Pl,M R,M Rl,int c,M L,int a){
  int m=pc(R);B N=at[0][0],E=at[1][0],C=at[2][0];
  if(runs(R)==1)N|=at[0][1];if(runs(R)<=2)N|=at[0][2];
  {M S=P&~R;int lo=__builtin_ctz(S),hi=31-__builtin_clz(S);M btw=((2u<<hi)-1)&~((1u<<lo)-1);if(!(btw&R))N|=at[0][3];}
  if(Rl==((1u<<m)-2))E|=at[1][1];
  if((int)__builtin_ctz(Rl)==n-m+1)E|=at[1][2];
  if(runs(Rl)==1)E|=at[1][3];if(runs(Rl)<=2)E|=at[1][4];
  bool ex=(c==__builtin_ctz(P)||c==31-__builtin_clz(P));if(ex)C|=at[2][1];
  if(runs(L)==1)C|=at[2][2];if(runs(Pl&~Rl)==1)C|=at[2][3];
  if(a==__builtin_ctz(R)||a==31-__builtin_clz(R))C|=at[2][4];
  if(ex){M Q=P&~(1u<<c);int k=pc(L);bool ok=c==__builtin_ctz(P)? (31-__builtin_clz(Q&~L)<(int)__builtin_ctz(L)) : (__builtin_ctz(Q&~L)>31-__builtin_clz(L));(void)k;if(ok)C|=at[2][5];}
  return N&E&C;}
M lens(const T&t,M R){M l=0;for(M x=R;x;x&=x-1){int v=__builtin_ctz(x);for(M a=t.adj[v]&R&~((2u<<v)-1);a;a&=a-1)l|=1u<<(__builtin_ctz(a)-v);}return l;}
template<class F>void slices(const T&t,M P,F f){int dia;M e=ends(t,P,dia);if(dia<=2)return;M cs=0;for(;e;e&=e-1)cs|=t.adj[__builtin_ctz(e)]&P;
  for(;cs;cs&=cs-1){int c=__builtin_ctz(cs);M L=0;int a=-1;for(M x=t.adj[c]&P;x;x&=x-1){int w=__builtin_ctz(x);if(pc(t.adj[w]&P)==1)L|=1u<<w;else a=w;}f(c,L,a);}}
B chain(const T&t,M P,B want){int any=0;B r=0;M Pl=lens(t,P);slices(t,P,[&](int c,M L,int a){any=1;if(!(want&~r))return;M R=P&~L&~(1u<<c);B s=stepmask(n,P,Pl,R,lens(t,R),c,L,a)&want&~r;if(s)r|=chain(t,R,s);});return any?r:want;}
struct Rec{B one=0,all=0;};
int main(int ac,char**av){n=atoi(av[1]);
 for(int i=0;i<4;i++)for(int j=0;j<5;j++)for(int k=0;k<6;k++){B b=(B)1<<(i*30+j*6+k);at[0][i]|=b;at[1][j]|=b;at[2][k]|=b;}
 vector<array<int,3>> jobs;for(int a=0;a<=2;a++)for(int b=0;b<=3;b++)for(int c=0;c<=4;c++)jobs.push_back({a,b,c});
 unordered_map<u,Rec> G; map<tuple<int,M,int,int>,set<u>> D; long long tot=0;bool dump=ac>2;
 #pragma omp parallel
 {unordered_map<u,Rec> g; map<tuple<int,M,int,int>,set<u>> d; long long cnt=0;
  #pragma omp for schedule(dynamic,1)
  for(int J=0;J<(int)jobs.size();J++){T t;memset(&t,0,sizeof t);array<char,20> uf;for(int i=0;i<20;i++)uf[i]=i;
   auto leaf=[&](){cnt++;M P=(1u<<n)-1;u h=th(t,P);Rec&r=g[h];
     if((ALL&~r.one)){M Pl=lens(t,P);slices(t,P,[&](int c,M L,int a){M R=P&~L&~(1u<<c);r.one|=stepmask(n,P,Pl,R,lens(t,R),c,L,a);});int dia;ends(t,P,dia);if(dia<=2)r.one=ALL;}
     if(ALL&~r.all)r.all|=chain(t,P,ALL&~r.all);
     if(dump)for(int fl=0;fl<2;fl++)slices(t,P,[&](int c,M L,int a){int v=fl?n-1:0;M S=L|(1u<<c);if(S>>v&1)return;M R=P&~S;int cc=c,aa=a;if(fl){M S2=0;for(M x=S;x;x&=x-1)S2|=1u<<(n-1-__builtin_ctz(x));S=S2;cc=n-1-c;aa=n-1-a;}d[make_tuple(pc(L),S,cc,aa)].insert(rh2(t,v,-1,R,a));});};
   function<void(int,array<char,20>)> rec=[&](int len,array<char,20> f){if(!len){leaf();return;}
     int dd=n-1-len;for(int i=0;i+len<n;i++){if(dd==1&&i)break;if(dd>=2&&dd<=4&&jobs[J][dd-2]!=i)continue;if(f[i]==f[i+len])continue;auto h=f;char o=h[i],q=h[i+len];for(int x=0;x<n;x++)if(h[x]==o)h[x]=q;t.adj[i]|=1u<<(i+len);t.adj[i+len]|=1u<<i;rec(len-1,h);t.adj[i]&=~(1u<<(i+len));t.adj[i+len]&=~(1u<<i);}};
   rec(n-1,uf);}
  #pragma omp critical
  {tot+=cnt;for(auto&x:g){G[x.first].one|=x.second.one;G[x.first].all|=x.second.all;}for(auto&x:d)D[x.first].insert(x.second.begin(),x.second.end());}}
 printf("n %d trees %zu labellings(up to flip) %lld\n",n,G.size(),tot);
 const char*nn[]={"-","rest one block","rest <=2 blocks","star's numbers adjacent"},*ll[]={"-","rest has shortest","rest has longest","rest one run","rest <=2 runs"},*cc[]={"-","centre extreme","leaves consecutive","star lengths consecutive","joint extreme in rest","centre one end, leaves other"};
 for(int b=0;b<120;b++){int x=0,y=0;for(auto&g:G){x+=!(g.second.one>>b&1);y+=!(g.second.all>>b&1);}printf("R %d|%s|%s|%s|%d|%d\n",b,nn[b/30],ll[b/6%5],cc[b%6],x,y);}
 if(dump){FILE*o=fopen(av[2],"w");for(auto&x:D){auto[k,S,c,a]=x.first;fprintf(o,"%d %u %d %d",k,S,c,a);for(u h:x.second)fprintf(o," %llx",(unsigned long long)h);fprintf(o,"\n");}fclose(o);}}
