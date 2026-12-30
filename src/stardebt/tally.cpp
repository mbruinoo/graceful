// Receipts: what each end star hands back, over every graceful labelling of every tree on n nodes. Usage: ./tally n outprefix [norec]
#include <bits/stdc++.h>
#include <omp.h>
using namespace std; typedef unsigned __int128 B; typedef uint64_t u; typedef unsigned M;
static inline u mix(u x){x+=0x9e3779b97f4a7c15ULL;x=(x^(x>>30))*0xbf58476d1ce4e5b9ULL;x=(x^(x>>27))*0x94d049bb133111ebULL;return x^(x>>31);}
int n; const B ALL=((B)1<<120)-1; B at[3][6]; // at[axis][value]
static inline int runs(M x){return __builtin_popcount(x&~(x<<1));}
static inline int pc(M x){return __builtin_popcount(x);}
struct T{M adj[20];};
u rh(const T&t,int v,int p,M in){u s=0;for(M a=t.adj[v]&in;a;a&=a-1){int w=__builtin_ctz(a);if(w!=p)s+=rh(t,w,v,in);}return mix(s*0x2545F4914F6CDD1DULL+77);}
void centre(const T&t,M in,int&a,int&b){while(pc(in)>2){M lf=0;for(M x=in;x;x&=x-1){int v=__builtin_ctz(x);if(pc(t.adj[v]&in)==1)lf|=1u<<v;}in&=~lf;}a=__builtin_ctz(in);in&=in-1;b=in?__builtin_ctz(in):-1;}
u th(const T&t,M in){int a,b;centre(t,in,a,b);u x=rh(t,a,-1,in);if(b<0)return x;u y=rh(t,b,-1,in);return x<y?mix(x)+y:mix(y)+x;}
int depth(const T&t,int v,int p,M in,M&deep){int d=0;M dp=1u<<v;for(M a=t.adj[v]&in;a;a&=a-1){int w=__builtin_ctz(a);if(w==p)continue;M q;int e=depth(t,w,v,in,q)+1;if(e>d){d=e;dp=q;}else if(e==d)dp|=q;}deep=dp;return d;}
// ends of longest paths
M ends(const T&t,M in,int&dia){M q,r;int v=__builtin_ctz(in);depth(t,v,-1,in,q);int x=__builtin_ctz(q);dia=depth(t,x,-1,in,q);int y=__builtin_ctz(q);depth(t,y,-1,in,r);return q|r;}

template<class FN>void slices(const T&t,M P,FN f){int dia;M e=ends(t,P,dia);if(dia<=2)return;M cs=0;for(;e;e&=e-1)cs|=t.adj[__builtin_ctz(e)]&P;
  for(;cs;cs&=cs-1){int c=__builtin_ctz(cs);M L=0;int a=-1;for(M x=t.adj[c]&P;x;x&=x-1){int w=__builtin_ctz(x);if(pc(t.adj[w]&P)==1)L|=1u<<w;else a=w;}f(c,L,a);}}
string name(const T&t,int v,int p,M in,int mk){vector<string> c;for(M a=t.adj[v]&in;a;a&=a-1){int w=__builtin_ctz(a);if(w!=p)c.push_back(name(t,w,v,in,mk));}sort(c.begin(),c.end());string s=v==mk?"[":"(";for(auto&x:c)s+=x;return s+(v==mk?"]":")");}
const int F=12; struct Tr{long long lab=0,sl=0,f[F]={0},anyf[F]={0};string nm;};
struct Rc{long long cnt=0;string nm;};
int main(int ac,char**av){n=atoi(av[1]);string out=av[2];bool rec_=ac<=3;
 vector<array<int,3>> jobs;for(int a=0;a<=2;a++)for(int b=0;b<=3;b++)for(int c=0;c<=4;c++)jobs.push_back({a,b,c});
 unordered_map<u,Tr> G; map<tuple<u,int,M,int,int>,Rc> D; vector<vector<long long>> LH(n,vector<long long>(n)),CH=LH,JH=LH;
 #pragma omp parallel
 {unordered_map<u,Tr> g; map<tuple<u,int,M,int,int>,Rc> d; auto lh=LH,ch=CH,jh=JH;
  #pragma omp for schedule(dynamic,1)
  for(int J=0;J<(int)jobs.size();J++){T t;memset(&t,0,sizeof t);array<char,20> uf;for(int i=0;i<20;i++)uf[i]=i;
   auto leaf=[&](){M P=(1u<<n)-1;u h=th(t,P);Tr&r=g[h];if(!r.lab){int a,b;centre(t,P,a,b);r.nm=name(t,a,-1,P,-1);}r.lab++;bool an[F]={0};
     slices(t,P,[&](int c,M L,int a){int k=pc(L);r.sl++;M S=L|(1u<<c),R=P&~S;M Dl=1u<<abs(c-a);for(M x=L;x;x&=x-1)Dl|=1u<<abs(c-__builtin_ctz(x));int jl=abs(c-a);
       bool f[F]={(bool)(Dl>>(n-1)&1),c==0||c==n-1,(S&1)||(S>>(n-1)&1),runs(Dl)==1,runs(L)==1,(a>c)?(L>>c)==(L>>c&~1u)&&!(L&((1u<<c)-1)):!(L>>c),
         jl==31-__builtin_clz(Dl),jl==(int)__builtin_ctz(Dl),runs(R)==1,(bool)(Dl>>1&1),a==0||a==n-1,runs(P&~S)<=2};
       for(int i=0;i<F;i++){r.f[i]+=f[i];an[i]|=f[i];}
       for(M x=Dl;x;x&=x-1){lh[k][__builtin_ctz(x)]++;}ch[k][min(c,n-1-c)]++;jh[k][min(a,n-1-a)]++;
       if(rec_){M S2=0;for(M x=S;x;x&=x-1)S2|=1u<<(n-1-__builtin_ctz(x));u q=rh(t,a,-1,R);auto k1=make_tuple(q,k,S,c,a),k2=make_tuple(q,k,S2,n-1-c,n-1-a);Rc&z=d[min(k1,k2)];if(!z.cnt)z.nm=name(t,a,-1,R,-1);z.cnt++;}});
     for(int i=0;i<F;i++)r.anyf[i]+=an[i];};
   function<void(int,array<char,20>)> rec=[&](int len,array<char,20> f){if(!len){leaf();return;}
     int dd=n-1-len;for(int i=0;i+len<n;i++){if(dd==1&&i)break;if(dd>=2&&dd<=4&&jobs[J][dd-2]!=i)continue;if(f[i]==f[i+len])continue;auto h=f;char o=h[i],q=h[i+len];for(int x=0;x<n;x++)if(h[x]==o)h[x]=q;t.adj[i]|=1u<<(i+len);t.adj[i+len]|=1u<<i;rec(len-1,h);t.adj[i]&=~(1u<<(i+len));t.adj[i+len]&=~(1u<<i);}};
   rec(n-1,uf);}
  #pragma omp critical
  {for(auto&x:g){Tr&y=G[x.first];y.nm=min(y.nm.empty()?x.second.nm:y.nm,x.second.nm);y.lab+=x.second.lab;y.sl+=x.second.sl;for(int i=0;i<F;i++){y.f[i]+=x.second.f[i];y.anyf[i]+=x.second.anyf[i];}}
   for(auto&x:d){Rc&y=D[x.first];y.cnt+=x.second.cnt;y.nm=x.second.nm;}for(int i=0;i<n;i++)for(int j=0;j<n;j++){LH[i][j]+=lh[i][j];CH[i][j]+=ch[i][j];JH[i][j]+=jh[i][j];}}}
 const char*N[]={"pays_longest_length","centre_on_an_end","holds_an_end_number","lengths_consecutive","leaves_consecutive","all_arcs_one_direction","joining_arc_longest","joining_arc_shortest","rest_is_a_block","pays_length_1","joint_on_an_end","rest_two_blocks"};
 FILE*o=fopen((out+".trees.csv").c_str(),"w");fprintf(o,"tree,labellings,slices");for(auto x:N)fprintf(o,",%s",x);for(auto x:N)fprintf(o,",some_end_%s",x);fprintf(o,"\n");
 for(auto&x:G){auto&y=x.second;fprintf(o,"%s,%lld,%lld",y.nm.c_str(),y.lab,y.sl);for(auto v:y.f)fprintf(o,",%lld",v);for(auto v:y.anyf)fprintf(o,",%lld",v);fprintf(o,"\n");}fclose(o);
 o=fopen((out+".hist.csv").c_str(),"w");fprintf(o,"what,leaves,value,count\n");for(int k=1;k<n;k++)for(int j=0;j<n;j++){if(LH[k][j])fprintf(o,"length,%d,%d,%lld\n",k,j,LH[k][j]);if(CH[k][j])fprintf(o,"centre_from_end,%d,%d,%lld\n",k,j,CH[k][j]);if(JH[k][j])fprintf(o,"joint_from_end,%d,%d,%lld\n",k,j,JH[k][j]);}fclose(o);
 if(rec_){o=fopen((out+".receipts.csv").c_str(),"w");fprintf(o,"rest_from_joint,leaves,centre,joint,star_leaf_numbers,lengths_paid,solutions\n");
  for(auto&x:D){auto[q,k,S,c,a]=x.first;string l,e;vector<int> v{abs(c-a)};for(M y=S&~(1u<<c);y;y&=y-1){int w=__builtin_ctz(y);l+=(l.empty()?"":" ")+to_string(w);v.push_back(abs(w-c));}sort(v.begin(),v.end());for(int w:v)e+=(e.empty()?"":" ")+to_string(w);fprintf(o,"%s,%d,%d,%d,%s,%s,%lld\n",x.second.nm.c_str(),k,c,a,l.c_str(),e.c_str(),x.second.cnt);}fclose(o);}}
