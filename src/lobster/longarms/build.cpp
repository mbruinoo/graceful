// build.cpp: whole trees of the class of LONG_ARMS.md, labelled by the proof's own rule and tested from the definition.
// Class K: (base) a mixed lobster word of >= 26 nodes rooted at its last spine node; (step) new node u joined to the roots of
// T and B (both in K) and to the first spine node of a lobster word S with nodes(S) >= nodes(B)+16; new root = last spine node of S.
// usage: build nmin nmax trees seed [chain=0: random recursive; 1: a main path with 3..10 arms]
#include "../../../notes/proofs/check_lobster_every_B/lib.h"
struct X{bool base;W w;shared_ptr<X>T_,B;int n;};
typedef shared_ptr<X> P;
struct L{vector<int>col,pl;vector<pair<int,int>>E;int root=0;int cnt(int c)const{int k=0;for(int x:col)k+=x==c;return k;}};
static L fromPiece(const W&w,const vector<int>&pl,int c0){T t(w);L l;l.col.resize(t.n);for(int v=0;v<t.n;v++)l.col[v]=t.side[v]^c0;l.pl=pl;l.E=t.E;return l;}
// stack pieces from low to high; a place moves up by the nodes of its colour below
static L stacked(const vector<L>&ps,vector<int>&off){L o;int c[2]={0,0};for(auto&p:ps){int b=o.col.size();off.push_back(b);for(size_t v=0;v<p.col.size();v++){o.col.push_back(p.col[v]);o.pl.push_back(p.pl[v]+c[p.col[v]]);}for(auto&e:p.E)o.E.push_back({e.first+b,e.second+b});c[0]+=p.cnt(0);c[1]+=p.cnt(1);}return o;}
static bool mixed(const W&w){if(w.size()<12)return false;W m=w.substr(3,w.size()-7);bool a13=1,a02=1,a20=1;for(size_t i=0;i<m.size();i++){a13&=m[i]=='1'||m[i]=='3';a02&=m[i]==((i&1)?'2':'0');a20&=m[i]==((i&1)?'0':'2');}return !(a13||a02||a20);}
static W word(int n){for(;;){W w=randomWord(n,-1);if(mixed(w)&&w.size()>2&&mixed(w.substr(1))&&mixed(w.substr(2))&&w.find("000")==W::npos)return w;}}
static map<pair<int,int>,long> used;static long pieces,failU;
static bool lab_(const W&w,int p,int q,vector<int>&out){for(int r=0;r<30;r++){labCalls=0;if(label(w,p,q,out)){pieces++;T t(w);return isAlpha(t,out)&&out[t.sp[0]]==p&&out[t.sp.back()]==q;}}if(nodes(w)<=40){T t(w);out=solve(t,{{t.sp[0],p},{t.sp.back(),q}},t.n-2,200,20000);if(!out.empty()&&isAlpha(t,out)){pieces++;return true;}}
  fprintf(stderr,"piece not found n=%d p=%d q=%d %s\n",nodes(w),p,q,w.c_str());return false;}
// labelling of x with its root (colour 0) at depth e
static bool lab(const P&x,int e,L&out){
  if(x->base){const W&w=x->w;auto a=sides(w);int la=(w.size()-1)&1,A=a[0],B=a[la];vector<int>pl;int h=(int)(RNG()%2)+5;if(!lab_(w,A-1-h,B-1-e,pl))return false;
    out=fromPiece(w,pl,la);T t(w);out.root=t.sp.back();return true;}
  const W&S=x->w;int nb=x->B->n;
  // count the colours of B first (root colour 0)
  L probe;int cb[2];{ function<array<int,2>(const P&)>cnt=[&](const P&y)->array<int,2>{if(y->base){auto a=sides(y->w);int la=(y->w.size()-1)&1;return {a[la],a[1-la]};}
      auto t=cnt(y->T_),b=cnt(y->B);auto s=sides(y->w);int la=(y->w.size()-1)&1; // colours relative to S's last spine node
      int r0=s[la],r1=s[1-la];int cu=(y->w.size())&1; // colour of u
      array<int,2>o{r0,r1};o[cu]++;int cx=cu^1;o[cx]+=t[0]+b[0];o[cx^1]+=t[1]+b[1];return o;};auto c=cnt(x->B);cb[0]=c[0];cb[1]=c[1];}
  int m=0;int st=1+RNG()%2;for(int j=0;j<2;j++){int k=j?3-st:st;W A2=S.substr(k);if(sides(A2)[0]>=cb[k==1?0:1]+(k==1?6:8)){m=k;break;}}
  if(!m){fprintf(stderr,"no m: S=%d B=%d,%d\n",nodes(S),cb[0],cb[1]);return false;}
  W U="0"+S.substr(0,m);T tu(U);int xl=tu.sp.back();int d=-1,p=-1,dl=0;vector<int>plu;
  for(int de=0;de<=(m==1?0:2)&&d<0;de++)for(int dd=0;dd<=4&&d<0;dd++){int pp=tu.sz[0]-1-dd;if(pp<0||pp>4||tu.sz[tu.side[xl]]-1-de<0)continue;vector<int>r=solve(tu,{{tu.sp[0],dd},{xl,tu.sz[tu.side[xl]]-1-de}},tu.n-2,30);if(!r.empty()&&isAlpha(tu,r)){d=dd;p=pp;dl=de;plu=r;}}
  if(d<0){failU++;if(failU<4)fprintf(stderr,"U fail %s n=%d sz=%d,%d\n",U.c_str(),tu.n,tu.sz[0],tu.sz[1]);return false;}used[{(int)std::stoi("1"+S.substr(0,m)),d*10+p}]++;
  L LT,LB;if(!lab(x->T_,d,LT)||!lab(x->B,p,LB))return false;
  // B turned inside out: its root on place p
  {int c[2]={LB.cnt(0),LB.cnt(1)};for(size_t v=0;v<LB.col.size();v++)LB.pl[v]=c[LB.col[v]]-1-LB.pl[v];}
  // colours in W: u = 0, b and s1 = 1
  L lu=fromPiece(U,plu,0);for(auto&c:LB.col)c^=1;
  W A2=S.substr(m);int acol=(m+1)&1;int off_=LB.cnt((m)&1)+dl; // x' = s_m has colour m&1; a = s_{m+1}
  auto a2=sides(A2);int la=(A2.size()-1)&1;vector<int>pa;if(!lab_(A2,off_,a2[la]-1-e,pa))return false;L la2=fromPiece(A2,pa,acol);
  vector<int>off;L Wl=stacked({lu,LB,la2},off);T t2(A2);
  Wl.E.push_back({0,off[1]+LB.root});Wl.E.push_back({xl,off[2]+t2.sp[0]});Wl.root=off[2]+t2.sp.back();
  // join: T below (its root x at depth d), W above (u on place d); x takes the colour opposite u
  for(auto&c:LT.col)c^=1;vector<int>off2;L all=stacked({LT,Wl},off2);for(auto&e2:Wl.E){} 
  all.E.push_back({LT.root,off2[1]+0});int rootc=all.col[off2[1]+Wl.root];all.root=off2[1]+Wl.root;if(rootc)for(auto&c:all.col)c^=1;out=all;
  return true;}
static bool alpha(const L&l){int n=l.col.size();if((int)l.E.size()!=n-1)return false;int k[2]={l.cnt(0),l.cnt(1)};vector<char>a(k[0]),b(k[1]),s(n);for(int v=0;v<n;v++){auto&u=l.col[v]?b:a;if(l.pl[v]<0||l.pl[v]>=(int)u.size()||u[l.pl[v]])return false;u[l.pl[v]]=1;}
  vector<int>par(n),deg(n);for(int i=0;i<n;i++)par[i]=i;function<int(int)>f=[&](int i){return par[i]==i?i:par[i]=f(par[i]);};
  for(auto&e:l.E){if(l.col[e.first]==l.col[e.second])return false;int q=l.pl[e.first]+l.pl[e.second];if(q>n-2||s[q])return false;s[q]=1;deg[e.first]++;deg[e.second]++;if(f(e.first)==f(e.second))return false;par[f(e.first)]=f(e.second);}
  for(int d:deg)if(d>3)return false;return true;}
static int R(int a,int b){return a+RNG()%(b-a+1);}
static P base(int n){P x(new X{true,word(n),0,0,0});x->n=nodes(x->w);return x;}
static P step(P T_,P B,int extra){W S=word(B->n+18+extra);while(nodes(S)<B->n+18)S=word(B->n+19+extra);P x(new X{false,S,T_,B,0});x->n=T_->n+B->n+nodes(S)+1;return x;}
static P random_(int budget){if(budget<150)return base(R(26,max(27,budget)));int b=R(26,(budget-60)/3);P B=random_(b);int rest=budget-B->n;int e=RNG()%2==0?0:R(0,max(1,rest/3));int sn=B->n+18+e;int tn=max(26,budget-B->n-sn-1);P T_=random_(tn);return step(T_,B,e);}
static int armsOf(const P&x){return x->base?0:1+armsOf(x->T_);} static int depthOf(const P&x){return x->base?0:1+max(depthOf(x->T_),depthOf(x->B));}
int main(int c,char**v){int n0=atoi(v[1]),n1=atoi(v[2]),cnt=atoi(v[3]),seed=atoi(v[4]),chain=c>5?atoi(v[5]):0;RNG.seed(seed);long ok=0,bad=0,nodesTot=0;int maxn=0,maxd=0,maxa=0,minn=1<<30;
  for(int i=0;i<cnt;i++){P x;for(;;){if(chain){int k=R(3,10),N=R(n0,n1);x=base(R(26,80));for(int a=0;a<k;a++){int each=max(26,(N/k-20)/2);P B=base(R(26,max(27,each)));x=step(x,B,RNG()%2?0:R(0,40));}}else x=random_(R(n0,n1));if(x->n>=n0&&x->n<=n1)break;}
    int e=R(0,4);L l;bool r=lab(x,e,l);if(r){r=alpha(l)&&(int)l.col.size()==x->n;if(r){int m=l.cnt(l.col[l.root]);r=l.pl[l.root]==m-1-e;}}
    if(r)ok++;else{bad++;if(bad<5)fprintf(stderr,"FAILED tree %d n=%d\n",i,x->n);if(bad>20)break;}
    nodesTot+=x->n;maxn=max(maxn,x->n);minn=min(minn,x->n);maxd=max(maxd,depthOf(x));maxa=max(maxa,armsOf(x));}
  printf("chain=%d seed=%d: %ld trees right, %ld wrong; %d..%d nodes (%ld in all); grafts along the main line up to %d, nesting depth up to %d; %ld long pieces; U failures %ld\nU used (1+letters : d p : times):",chain,seed,ok,bad,minn,maxn,nodesTot,maxa,maxd,pieces,failU);
  for(auto&u:used)printf(" %d:%d%d:%ld",u.first.first,u.first.second/10,u.first.second%10,u.second);puts("");return bad>0;}
