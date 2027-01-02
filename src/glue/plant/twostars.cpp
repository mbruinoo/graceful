// T = root v joined to the middles x,y of two stars with p and q leaves; n = p+q+3. All states (A = leaves of x, B = leaves of y) with spare number a, spare length b.
// Sources a=b; targets a=b=n or a+b=n+1. How many nodes must change number from a source to the nearest target? (equal leaves matched as well as possible)
// For fixed x,y,a,b: lengths are points, each free number u is an edge |u-x| -- |u-y|; a labelling = orientation with one edge into every point, so every component has one cycle.
// g++ -O2 -o twostars twostars.cpp; ./twostars p q   or   ./twostars all nmax
#include <bits/stdc++.h>
using namespace std; typedef unsigned long long U;
struct St{int x,y,a,b;U A,B;};
static void solve(int n,int p,int x,int y,int a,int b,vector<St>&out){
 if(x==y||a==x||a==y||b==x||b==y)return; U need=0;for(int i=1;i<=n;i++)if(i!=x&&i!=y&&i!=b)need|=1ull<<i;
 vector<int>us;for(int u=1;u<=n;u++)if(u!=x&&u!=y&&u!=a)us.push_back(u);
 // peel forced choices, then branch
 function<void(U,U,U,U)> go=[&](U un,U left,U A,U B){
  while(1){ if(!un){ if(!left&&__builtin_popcountll(A)==p)out.push_back({x,y,a,b,A,B});return;}
   if(__builtin_popcountll(A)>p||__builtin_popcountll(B)>n-3-p)return; int bu=-1,bo=3;
   for(U t=un;t;t&=t-1){int u=__builtin_ctzll(t),d=abs(u-x),e=abs(u-y);int o=(left>>d&1)+(left>>e&1);if(!o)return;if(o<bo)bo=o,bu=u;if(o==1)break;}
   if(bo>1){ // a length with one candidate?
    for(U t=left;t;t&=t-1){int d=__builtin_ctzll(t),c=0,w=-1,wa=0;for(int k=0;k<4;k++){int ce=k<2?x:y,u=ce+(k&1?-d:d);if(u>0&&u<=n&&(un>>u&1)){c++;w=u;wa=k<2;}}if(!c)return;if(c==1){un^=1ull<<w;left^=1ull<<d;(wa?A:B)|=1ull<<w;bo=0;break;}}
    if(!bo)continue; U m=1ull<<bu; go(un^m,left^(1ull<<abs(bu-x)),A|m,B); un^=m;left^=1ull<<abs(bu-y);B|=m;continue;}
   U m=1ull<<bu;int d=abs(bu-x);if(left>>d&1){un^=m;left^=1ull<<d;A|=m;}else{un^=m;left^=1ull<<abs(bu-y);B|=m;}}};
 U un=0;for(int u:us)un|=1ull<<u; go(un,need,0,0);}
int main(int c,char**v){auto run=[&](int p,int q,bool show){int n=p+q+3;vector<St>S,T;
  for(int x=1;x<=n;x++)for(int y=1;y<=n;y++)for(int a=1;a<=n;a++){solve(n,p,x,y,a,a,S);solve(n,p,x,y,n+1-a,a,T);if(a==n&&n>1)solve(n,p,x,y,n,n,T);}
  int far=-1;St fs{},ft{};for(auto&s:S){int w=99;St wt{};for(auto&t:T){int d=p-__builtin_popcountll(s.A&t.A)+q-__builtin_popcountll(s.B&t.B)+(s.x!=t.x)+(s.y!=t.y);if(p==q)d=min(d,p-__builtin_popcountll(s.A&t.B)+q-__builtin_popcountll(s.B&t.A)+(s.x!=t.y)+(s.y!=t.x));if(d<w)w=d,wt=t;}if(w>far)far=w,fs=s,ft=wt;}
  printf("p=%d q=%d n=%d sources %zu targets %zu farthest %d ratio n*T/S %.2f",p,q,n,S.size(),T.size(),far,S.size()?(double)n*T.size()/S.size():0.);
  if(show){for(auto s:{fs,ft}){printf("\n  x=%d y=%d a=%d b=%d A:",s.x,s.y,s.a,s.b);for(int i=1;i<=n;i++)if(s.A>>i&1)printf(" %d",i);printf(" B:");for(int i=1;i<=n;i++)if(s.B>>i&1)printf(" %d",i);}}puts("");};
 if(!strcmp(v[1],"all")){int N=atoi(v[2]);for(int n=5;n<=N;n++)for(int q=1;q<=(n-3)/2;q++)run(n-3-q,q,0);}else run(atoi(v[1]),atoi(v[2]),1);}
