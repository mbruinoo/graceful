// pathB.cpp (referee path_B): written from the statements only. A line is a[d] = left slot of the bracket of length d, d = 1..m-1.
//   ./pathB path M        every graceful tree line on M dots, every dot: path law and the steps of its argument
//   ./pathB graph M       the same law on every placement whose brackets need NOT form a tree
//   ./pathB moves N       every graceful tree line on N dots taken apart: inheritance on its last moves, depth bound on every live sub-line
//   ./pathB big M K SEED  K random lines near M dots: path law, single and two-leaf moves (inheritance, two-leaf up to 22 dots)
#include <bits/stdc++.h>
using namespace std; typedef long long ll; typedef vector<int> V;   // V a: a[0] unused
static mt19937 R(1);
struct U{int p[256];void init(int n){for(int i=0;i<n;i++)p[i]=i;}int f(int x){while(p[x]!=x)x=p[x]=p[p[x]];return x;}};
static bool isTree(const V&a){int m=a.size();U u;u.init(m);for(int d=1;d<m;d++){int x=u.f(a[d]),y=u.f(a[d]+d);if(x==y)return false;u.p[x]=y;}return true;}
// cnt[g], sorted[g]: gap g sits just before slot g, 0..m; bracket (i,j) is over g iff i<g<=j
static void gaps(const V&a,V&cnt,vector<char>&so){int m=a.size();cnt.assign(m+1,0);V mn(m+1,m);for(int d=1;d<m;d++)for(int g=a[d]+1;g<=a[d]+d;g++){cnt[g]++;mn[g]=min(mn[g],d);}
  so.assign(m+1,0);for(int g=0;g<=m;g++)so[g]=cnt[g]==0||mn[g]==m-cnt[g];}
static V ins(const V&a,int s,int g,int k){int m=a.size();V b(m+1,0);auto sh=[&](int x){return x>=g?x+1:x;};
  for(int d=1;d<m;d++){int i=sh(a[d]),j=sh(a[d]+d);b[j-i]=i;}int t=sh(s);b[m-k]=min(t,g);return b;}
static int dist(int s,int g){return g>s?g-s:s+1-g;}
static bool special(const V&a,int s){int m=a.size();if(s==0||s==m-1)return true;if(s!=a[1]&&s!=a[1]+1)return false;int g=a[1]+1;for(int d=1;d<m;d++)if(!(a[d]<g&&g<=a[d]+d))return false;return true;}
static ll badStep=0;
// longest bare path below slot s, not looking past cap. par/first: used to test the steps of the argument
static int longest(const V&a,int s,int cap){if(!cap)return 0;int m=a.size();V c;vector<char>so;gaps(a,c,so);int best=0;
  for(int g=0;g<=m&&best<cap;g++)if(so[g]&&dist(s,g)==m-c[g]){V b=ins(a,s,g,c[g]);best=max(best,1+longest(b,g,cap-1));}return best;}
static void steps(const V&a,int v){int m=a.size();V c;vector<char>so;gaps(a,c,so);              // v not special
  for(int g=0;g<=m;g++)if(so[g]&&dist(v,g)==m-c[g]){int d=m-c[g];V b=ins(a,v,g,c[g]);if(d==1||special(b,g))badStep++;       // claim (2)
    int v1=v>=g?v+1:v;V c1;vector<char>s1;gaps(b,c1,s1);for(int h=0;h<=m+1;h++)if(s1[h]&&dist(g,h)==m+1-c1[h]){int D=m+1-c1[h];
      int lo=min(g,v1),hi=max(g,v1);if(!(lo<h&&h<=hi)||D>d||D==1)badStep++;                                        // step 1 and (4)
      int jl=g<h?g+1:h,jh=g<h?h-1:g-1;if(jh-jl+1!=D-1)badStep++;
      for(int e=1;e<D;e++){bool l=b[e]>=jl&&b[e]<=jh,r=b[e]+e>=jl&&b[e]+e<=jh;if(l!=r||(l&&e>D-2))badStep++;}}}}    // (3)
static ll cntL=0,cntD=0,sp=0,bad=0,H[8];static bool TREE=true;
static void show(const V&a){for(int d=a.size()-1;d;d--)printf(" %d-%d",a[d],a[d]+d);puts("");}
static void law(const V&a,int capS){int m=a.size();cntL++;for(int s=0;s<m;s++){cntD++;if(special(a,s)){sp++;if(longest(a,s,capS)<capS){bad++;printf("BAD special slot %d stops:",s);show(a);}}
    else{int l=longest(a,s,4);H[l]++;if(l>2){if(bad++<3){printf("BAD buried slot %d reaches %d:",s,l);show(a);}}if(TREE)steps(a,s);}}}
template<class F>static void enumT(V&a,int d,array<signed char,16> comp,F&f){int m=a.size();if(!d){f(a);return;}for(int i=0;i+d<m;i++){auto c=comp;int x=c[i],y=c[i+d];if(x==y){if(TREE)continue;}else for(int t=0;t<m;t++)if(c[t]==x)c[t]=y;a[d]=i;enumT(a,d-1,c,f);}}
template<class F>static void all(int m,F f){V a(m,0);array<signed char,16>c;for(int i=0;i<16;i++)c[i]=i;enumT(a,m-1,c,f);}

// ---- taking a line apart: a sub-line is a mask of slots of the full line
struct Full{int n;vector<pair<int,int>>e;V nb;};
static bool grace(const Full&F,int S){unsigned L=0;int c=0;for(auto&x:F.e)if((S>>x.first&1)&&(S>>x.second&1)){int d=__builtin_popcount(S>>x.first&((1<<(x.second-x.first))-1));if(L>>d&1)return false;L|=1u<<d;c++;}return c==__builtin_popcount(S)-1;}
static int specM(const Full&F,int S){int lo=__builtin_ctz(S),hi=31-__builtin_clz(S),r=1<<lo|1<<hi;for(auto&x:F.e)if((S>>x.first&1)&&(S>>x.second&1)&&__builtin_popcount(S>>x.first&((1<<(x.second-x.first))-1))==1){
    for(auto&y:F.e)if((S>>y.first&1)&&(S>>y.second&1)&&!(y.first<=x.first&&y.second>=x.second))return r;return r|1<<x.first|1<<x.second;}return r;}
static int dep(const Full&F,int S,int u,int p){int h=0;for(int w=0;w<F.n;w++)if((F.nb[u]>>w&1)&&w!=p)h=max(h,dep(F,S,w,u));return h+1;}
static ll mv=0,badI=0,badD=0,rowsD=0;static int mxH[2][20];static ll tight[2];
static void inherit(const Full&F,int S,int P){mv++;int a=specM(F,S),b=specM(F,P);if(a&P&~b)badI++;for(int x=0;x<F.n;x++)if((a&~P)>>x&1){int q=F.nb[x]&P;if(!(q&b))badI++;}}
static void apart(const Full&F){int full=(1<<F.n)-1;for(int cls=0;cls<2;cls++){unordered_set<int>seen{full};V st{full};while(st.size()){int S=st.back();st.pop_back();int r=F.n-__builtin_popcount(S);
    if(S!=full){int b=specM(F,S);for(int u=0;u<F.n;u++)if((S>>u&1)&&!(b>>u&1))for(int w=0;w<F.n;w++)if((F.nb[u]&~S)>>w&1){int h=dep(F,S,w,u);rowsD++;mxH[cls][r]=max(mxH[cls][r],h);bool ok=cls?4*h<=3*r+2:3*h<=2*r+2;if(!ok)badD++;}}
    if(__builtin_popcount(S)<=2)continue;V lf;for(int x=0;x<F.n;x++)if((S>>x&1)&&__builtin_popcount(F.nb[x]&S)==1)lf.push_back(x);
    auto go=[&](int P){if(S==full&&(cls||__builtin_popcount(P)==F.n-1))if(cls)inherit(F,S,P);if(seen.insert(P).second)st.push_back(P);};
    for(int x:lf)if(grace(F,S&~(1<<x)))go(S&~(1<<x));
    if(cls&&__builtin_popcount(S)>=4)for(size_t i=0;i<lf.size();i++)for(size_t j=0;j<i;j++){int P=S&~(1<<lf[i])&~(1<<lf[j]);if(grace(F,P))go(P);}}}}
static Full mk(const V&a){Full F;F.n=a.size();F.nb.assign(F.n,0);for(int d=1;d<F.n;d++){int i=a[d],j=i+d;F.e.push_back({i,j});F.nb[i]|=1<<j;F.nb[j]|=1<<i;}return F;}

// ---- large random lines
static bool raw(const V&l,const V&r,V&out){int m=l.size()+1;out.assign(m,-1);out[0]=0;for(size_t i=0;i<l.size();i++){int d=r[i]-l[i];if(out[d]>=0)return false;out[d]=l[i];}return true;}
int main(int c,char**v){string md=v[1];int M=atoi(v[2]);
 if(md=="path"||md=="graph"){TREE=md=="path";all(M,[&](const V&a){if(!TREE&&isTree(a))return;law(a,6);});
   printf("%s %d: lines %lld dots %lld special %lld | buried dots by longest path 0:%lld 1:%lld 2:%lld 3:%lld 4+:%lld | bad %lld bad steps %lld\n",v[1],M,cntL,cntD,sp,H[0],H[1],H[2],H[3],H[4],bad,badStep);}
 if(md=="moves"){all(M,[&](const V&a){apart(mk(a));});printf("moves %d: last moves %lld bad inheritance %lld | live rows %lld bad depth %lld\n deepest branch below a buried dot, by dots missing r=1..: T",M,mv,badI,rowsD,badD);
   for(int k=0;k<2;k++){if(k)printf(" | A");for(int r=1;r<=M-2;r++)printf(" %d",mxH[k][r]);}printf(" | bound T");for(int r=1;r<=M-2;r++)printf(" %d",(2*r+2)/3);printf(" A");for(int r=1;r<=M-2;r++)printf(" %d",(3*r+2)/4);puts("");}
 if(md=="big"){int K=atoi(v[3]);R.seed(atoi(v[4]));ll nm=0,np=0,bi=0;for(int t=0;t<K;t++){int m0=t%4==0?M:4+R()%min(M-3,20);V a(m0,0);   // star, shaken by slides
     ll S=min<ll>(400LL*m0,60000);for(ll i=0;i<S;i++){int d=1+R()%(m0-1);int o=a[d],x=o+(R()%2?1:-1);if(x<0||x+d>=m0)continue;a[d]=x;if(!isTree(a))a[d]=o;}
     int last=-1;while(true){int m=a.size();bool pr=m<=22&&R()%3==0;V sp0(m);for(int s=0;s<m;s++)sp0[s]=special(a,s);
       if(m<=26||m>=M||R()%8==0)law(a,12);if(m>=M)break;
       struct O{V b;int s;};vector<O>o;V cn;vector<char>so;gaps(a,cn,so);
       for(int g=0;g<=m;g++)if(so[g])for(int s=0;s<m;s++)if(dist(s,g)==m-cn[g]){O q{ins(a,s,g,cn[g]),g};nm++;for(int x=0;x<m;x++)if(special(q.b,x>=g?x+1:x)&&!sp0[x])bi++;if(special(q.b,g)&&!sp0[s])bi++;
           int w=(sp0[s]?1:4)+(s==last?6:0);if(cn[g]==0&&m>6)w=1;while(w--)o.push_back(q);}
       if(pr)for(int g=0;g<=m;g++)for(int h=g;h<=m;h++){V P(m);for(int x=0;x<m;x++)P[x]=x+(x>=g)+(x>=h);int y=g,z=h+1;V l(m+1),r(m+1);unsigned L=0;bool ok=true;for(int d=1;d<m&&ok;d++){int i=P[a[d]],j=P[a[d]+d];l[d-1]=i;r[d-1]=j;if(L>>(j-i)&1)ok=false;L|=1u<<(j-i);}if(!ok)continue;
           for(int s=0;s<m;s++){int d=abs(P[s]-y);if(L>>d&1)continue;for(int u=0;u<m;u++){int f=abs(P[u]-z);if((L>>f&1)||f==d)continue;l[m-1]=min(P[s],y);r[m-1]=max(P[s],y);l[m]=min(P[u],z);r[m]=max(P[u],z);V b;if(!raw(l,r,b))continue;np++;
             for(int x=0;x<m;x++)if(special(b,P[x])&&!sp0[x])bi++;if(special(b,y)&&!sp0[s])bi++;if(special(b,z)&&!sp0[u])bi++;if(R()%4==0)o.push_back({b,y});}}}
       if(o.empty())break;auto&q=o[R()%o.size()];a=q.b;last=q.s;}}
   printf("big %d: lines tested %lld, buried by longest path 0:%lld 1:%lld 2:%lld 3+:%lld special %lld, bad %lld bad steps %lld | single moves %lld two-leaf moves %lld bad inheritance %lld\n",M,cntL,H[0],H[1],H[2],H[3]+H[4],sp,bad,badStep,nm,np,bi);}
}
