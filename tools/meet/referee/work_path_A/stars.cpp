// Referee path_A, second job. Own code.
//   stars two N      every graceful line, v on slot 0, of every tree "v + two stars + spares" on N+1 dots: which star leaves peel alone
//   stars many M     the same question for any number (2 or more) of stars on v, all lines on M dots, with buildability
//   stars onedot M [nopair]   one-dot reduction: every buildable line on M dots with v on slot 0 and 2 or more spares, every f-good (L,f):
//                    add twins and spares, test universal and f-good again from the definitions. nopair = negative control
#include <bits/stdc++.h>
#include <omp.h>
using namespace std; typedef vector<pair<int,int>> Br;
template<class F> static void rec(int m,int l,Br&B,array<int,16> c,F&f){ if(!l){f(B);return;} for(int a=0;a+l<m;a++){int x=c[a],y=c[a+l];if(x==y)continue;auto d=c;for(int i=0;i<m;i++)if(d[i]==y)d[i]=x;B.push_back({a,a+l});rec(m,l-1,B,d,f);B.pop_back();}}
struct Ln{ int n; Br B; vector<int> A; unordered_map<int,char> memo; Ln(int n,const Br&B):n(n),B(B),A(n,0){for(auto&e:B){A[e.first]|=1<<e.second;A[e.second]|=1<<e.first;}}
  bool gr(int S)const{int s=0;for(auto&e:B)if((S>>e.first&1)&&(S>>e.second&1)){int l=0;for(int i=e.first+1;i<=e.second;i++)l+=S>>i&1;if(s>>l&1)return false;s|=1<<l;}return true;}
  bool leaf(int S,int x)const{return (S>>x&1)&&__builtin_popcount(A[x]&S)==1;}
  bool bu(int S){int k=__builtin_popcount(S);auto it=memo.find(S);if(it!=memo.end())return it->second;bool r=false;if(gr(S)){ if(k==2)r=true;else{vector<int>L;for(int i=0;i<n;i++)if(leaf(S,i))L.push_back(i);
      for(int x:L)if(!r&&bu(S&~(1<<x)))r=true; if(k>3)for(size_t i=0;i<L.size()&&!r;i++)for(size_t j=i+1;j<L.size()&&!r;j++)r=bu(S&~(1<<L[i])&~(1<<L[j]));}} return memo[S]=r;}
  string can(int v,int p,int m1,int m2)const{vector<string>k;for(int x=0;x<n;x++)if(x!=p&&(A[v]>>x&1))k.push_back(can(x,v,m1,m2));sort(k.begin(),k.end());string s="(";if(v==m1)s+="f";if(v==m2)s+="w";for(auto&t:k)s+=t;return s+")";}
};
static vector<int> par(const Ln&L){vector<int>p(L.n,-1),q{0};for(size_t i=0;i<q.size();i++)for(int x=1;x<L.n;x++)if((L.A[q[i]]>>x&1)&&x!=p[q[i]]){p[x]=q[i];q.push_back(x);}return p;}
static bool universal(Ln&L){int F=(1<<L.n)-1;auto p=par(L);if(!L.bu(F))return false;set<string>ok;vector<int>lv;for(int x=1;x<L.n;x++)if(L.leaf(F,x))lv.push_back(x);
  auto good=[&](int x){if(L.bu(F&~(1<<x)))return true;for(int y:lv)if(y!=x&&L.bu(F&~(1<<x)&~(1<<y)))return true;return false;};
  for(int x:lv)if(p[x]&&good(x))ok.insert(L.can(0,-1,-1,x)); for(int x:lv)if(p[x]&&!ok.count(L.can(0,-1,-1,x)))return false; return true;}
// returns slot of a leaf y of f making L f-good, or -1
static vector<int> fgood(Ln&L,int f,bool nopair){int F=(1<<L.n)-1;auto p=par(L);vector<int>r,lv;for(int x=1;x<L.n;x++)if(L.leaf(F,x))lv.push_back(x); 
  for(int y:lv)if(p[y]==f&&L.bu(F&~(1<<y))){set<string>ok,all;for(int x:lv)if(p[x]&&p[x]!=f){string s=L.can(0,-1,f,p[x]);all.insert(s);if(ok.count(s))continue;bool g=L.bu(F&~(1<<x));
      for(int q:lv)if(!g&&q!=x&&(nopair||(q!=y&&L.bu(F&~(1<<x)&~(1<<q)&~(1<<y))))&&L.bu(F&~(1<<x)&~(1<<q)))g=true; if(g)ok.insert(s);} if(ok==all)r.push_back(y);} return r;}
static Br ins(const Br&B,int g,int v){Br C;for(auto e:B){if(e.first>=g)e.first++;if(e.second>=g)e.second++;C.push_back(e);}int w=v>=g?v+1:v;C.push_back({min(w,g),max(w,g)});return C;}
int main(int c,char**v){string md=v[1];int M=atoi(v[2]);
 if(md=="two"){int N=M;long long lines=0,one=0,both=0; 
  #pragma omp parallel for collapse(2) schedule(dynamic,1) reduction(+:lines,one,both)
  for(int a=1;a<=N;a++)for(int b=1;b<=N;b++)if(a<b){ vector<int>o;for(int i=1;i<=N;i++)if(i!=a&&i!=b)o.push_back(i); int k=o.size();
   for(int t=1;t<1<<k;t++){int Z=0;vector<int>s;for(int i=0;i<k;i++)if(t>>i&1){Z|=1<<o[i];s.push_back(o[i]);} if(s.size()<2)continue; vector<int>u(s.size());
    function<void(size_t,int)>go=[&](size_t i,int left){ if(i<s.size()){for(int h:{a,b}){int l=abs(h-s[i]);if(left>>l&1){u[i]=h;go(i+1,left&~(1<<l));}}return;}
      bool ha=false,hb=false;for(int h:u)(h==a?ha:hb)=true;if(!ha||!hb)return; lines++; Br B;for(int x=1;x<=N;x++)if(!(Z>>x&1))B.push_back({0,x});for(size_t j=0;j<s.size();j++)B.push_back({min(s[j],u[j]),max(s[j],u[j])});
      bool pa=false,pb=false;for(size_t j=0;j<s.size();j++){ // peel test from the definition: take it out, close up, look at lengths
        long long q=0;bool ok=true;for(size_t e=0;e<B.size();e++)if(e!=B.size()-s.size()+j){int l=B[e].second-B[e].first-(B[e].first<s[j]&&s[j]<B[e].second);if(q>>l&1)ok=false;q|=1LL<<l;}if(ok)(u[j]==a?pa:pb)=true;}
      one+=pa!=pb;both+=pa&&pb; if(pa&&pb){
        #pragma omp critical
        {printf("BOTH ");for(auto&e:B)printf("%d-%d ",e.first,e.second);puts("");}}};
    go(0,Z);} }
  printf("two stars, %d dots: lines %lld, one star has a leaf that peels alone %lld, both %lld\n",N+1,lines,one,both);}
 else{ vector<Br> top;{Br B{{0,M-1}};array<int,16>q;for(int i=0;i<16;i++)q[i]=i;q[M-1]=0;auto f=[&](const Br&x){top.push_back(x);}; 
    function<void(int,Br&,array<int,16>)>pre=[&](int l,Br&X,array<int,16>d){if(l==max(0,M-5)){top.push_back(X);return;}for(int a=0;a+l<M;a++){int x=d[a],y=d[a+l];if(x==y)continue;auto e=d;for(int i=0;i<M;i++)if(e[i]==y)e[i]=x;X.push_back({a,a+l});pre(l-1,X,e);X.pop_back();}};pre(M-2,B,q);}
  bool np=c>3;long long tot=0,good=0,steps=0,bad=0,sl=0,sb=0,sbb=0;map<int,set<string>>allT,okT;map<int,long long>byk;
  #pragma omp parallel for schedule(dynamic,1) reduction(+:tot,good,steps,bad,sl,sb,sbb)
  for(size_t i=0;i<top.size();i++){Br X=top[i];array<int,16>d;for(int j=0;j<16;j++)d[j]=j;for(auto&e:X){int y=d[e.second],x=d[e.first];for(int j=0;j<M;j++)if(d[j]==y)d[j]=x;}
   auto f=[&](const Br&B){Ln L(M,B);int F=(1<<M)-1;auto p=par(L);
    if(md=="many"){vector<int>st;for(int x=1;x<M;x++)if(p[x]&&p[p[x]])return; for(int x=1;x<M;x++)if(!L.leaf(F,x))st.push_back(x); if(st.size()<2)return; sl++;
      set<int>h;for(int x=1;x<M;x++)if(p[x]&&L.gr(F&~(1<<x)))h.insert(p[x]); if(h.size()>1){sb++;bool b=L.bu(F);sbb+=b;
       #pragma omp critical
       {if(b){printf("%zu stars, %zu serve a single peel, buildable: ",st.size(),h.size());for(auto&e:B)printf("%d-%d ",e.first,e.second);puts("");}else byk[st.size()]++;}} return;}
    int sp=0;for(int x=1;x<M;x++)sp+=p[x]==0&&L.leaf(F,x); if(sp<2)return; set<int>fs;for(int x=1;x<M;x++)if(p[x]&&L.leaf(F,x))fs.insert(p[x]); if(fs.empty())return;
    if(sp==2)for(int h:fs){int k=0;for(int x=1;x<M;x++)k+=p[x]==h&&L.leaf(F,x);string s=L.can(0,-1,h,-1);
      #pragma omp critical
      allT[k].insert(s);}
    if(!L.bu(F))return; tot++; bool uni=universal(L);
    for(int h:fs){auto ys=fgood(L,h,np); if(ys.empty())continue; if(!np&&!uni){puts("f-good but not universal");bad++;} if(!uni)continue; good++; if(sp==2){int k=0;for(int x=1;x<M;x++)k+=p[x]==h&&L.leaf(F,x);string s=L.can(0,-1,h,-1);
       #pragma omp critical
       okT[k].insert(s);}
     for(int y:ys)for(int plan=0;plan<2;plan++){Br C=B;int n=M,yy=y,ff=h;for(int s=0;s<3;s++){ bool spare=plan&&s==1; if(spare){C.push_back({0,n});n++;}
         else{int g=yy>ff?yy+1:yy;C=ins(C,g,ff);n++;if(ff>=g)ff++;if(yy>=g)yy++;} steps++; Ln K(n,C);auto r=fgood(K,ff,np); if(!universal(K)||find(r.begin(),r.end(),yy)==r.end()){bad++;
           #pragma omp critical
           if(bad<2){printf("BAD f=%d y=%d plan %d step %d base ",h,y,plan,s);for(auto&e:B)printf("%d-%d ",e.first,e.second);puts("");} break;}}}}};
   rec(M,max(0,M-5),X,d,f);}
  if(md=="many"){printf("many stars, %d dots: lines %lld, two or more stars with a single peel %lld, of these buildable %lld; not buildable by number of stars:",M,sl,sb,sbb);for(auto&x:byk)printf(" %d:%lld",x.first,x.second);puts("");}
  else{printf("one-dot, %d dots: buildable lines %lld, good (line,f) %lld, steps %lld, exceptions %lld; (T,f) with two spares, by leaves on f:",M,tot,good,steps,bad);for(auto&x:allT)printf(" %d: %zu of %zu",x.first,okT[x.first].size(),x.second.size());puts("");}
 }}
