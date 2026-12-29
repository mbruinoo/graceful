// Referee A's builder and tester for LONG_ARMS.md. Follows the proof's rule exactly (table rows, m by sigma0 >= beta1+7).
// Long pieces are labelled by reader B's labeller (lib.h), used as a black box: every whole tree is tested here from the definition.
#include "../../../../notes/proofs/check_lobster_every_B/lib.h"
struct Row{int d,p,dl;vector<int>pl;}; static map<string,Row>R;
struct G{vector<int>col,pl;vector<pair<int,int>>E;int root=0;
  int cnt(int c)const{int k=0;for(int x:col)k+=x==c;return k;}
  int add(const G&o){int b=col.size();col.insert(col.end(),o.col.begin(),o.col.end());pl.insert(pl.end(),o.pl.begin(),o.pl.end());for(auto&e:o.E)E.push_back({e.first+b,e.second+b});return b;}
  void flipcol(){for(int&c:col)c^=1;} void insideout(){int k[2]={cnt(0),cnt(1)};for(size_t v=0;v<pl.size();v++)pl[v]=k[col[v]]-1-pl[v];}
  void shiftby(const G&low){int k[2]={low.cnt(0),low.cnt(1)};for(size_t v=0;v<pl.size();v++)pl[v]+=k[col[v]];}};
static bool mixedDoc(const W&w){int L=w.size();bool a=1,b=1,c=1;for(int i=5,k=0;i<=L-5;i++,k++){a&=w[i]=='1'||w[i]=='3';b&=w[i]==((k&1)?'2':'0');c&=w[i]==((k&1)?'0':'2');}return !(a||b||c);}
static int rnd(int a,int b){return a+RNG()%(b-a+1);}
// a mixed stretch of exactly n nodes (or n+1, n+2 ...) with a random letter bias
static W stretch(int n){for(;;){int wt[4];for(int i=0;i<4;i++)wt[i]=1+(RNG()%4==0?20:RNG()%4);W w;int tot=0;while(tot<n){int s=wt[0]+wt[1]+wt[2]+wt[3],r=RNG()%s,c=0;while(r>=wt[c])r-=wt[c++];char ch='0'+c;if(c==0&&w.size()>=2&&w[w.size()-1]=='0'&&w[w.size()-2]=='0')continue;w+=ch;tot+=c+1;}
  if(tot==n&&mixedDoc(w))return w;}}
struct X{bool base;W w;shared_ptr<X>T_,B;int n;};typedef shared_ptr<X>P;
static long pieceFail,m1,m2,tightm,exact18,extreme0;
static bool piece(const W&w,int p,int q,vector<int>&out){for(int r=0;r<6;r++){labCalls=0;if(label(w,p,q,out))return true;}
  T t(w);out=solve(t,{{t.sp[0],p},{t.sp.back(),q}},t.n-2,400,3000);if(!out.empty()&&isAlpha(t,out))return true;fprintf(stderr,"piece not found %s %d %d\n",w.c_str(),p,q);pieceFail++;return false;}
static bool lab(const P&x,int e,G&out){
  if(x->base){const W&w=x->w;T t(w);int f=t.sp[0],l=t.sp.back();vector<int>pl;
    if(!piece(w,t.sz[t.side[f]]-1-5,t.sz[t.side[l]]-1-e,pl))return false;out={};out.pl=pl;for(int v=0;v<t.n;v++)out.col.push_back(t.side[v]^t.side[l]);out.E=t.E;out.root=l;return true;}
  const W&S=x->w;
  // count B's colours by building it at depth 0 first is costly; count from the structure instead
  function<array<int,2>(const P&)>cnt=[&](const P&y)->array<int,2>{T t(y->w);int l=t.side[t.sp.back()];array<int,2>s{t.sz[l],t.sz[1-l]};if(y->base)return s;
    auto a=cnt(y->T_),b=cnt(y->B);int cu=(t.side[t.sp[0]]^1)^l; /* colour of u relative to the root */s[cu]++;s[cu^1]+=a[0]+b[0];s[cu]+=a[1]+b[1];return s;};
  auto cb=cnt(x->B);int b0=cb[0],b1=cb[1]; // b0: on b's colour
  int beta1=b0,beta0=b1;
  T ts(S);int sig1=ts.sz[0],sig0=ts.sz[1];
  int m=sig0>=beta1+7?1:2;(m==1?m1:m2)++;if(sig0==beta1+7||sig0==beta1+6)tightm++;if(nodes(S)==x->B->n+18)exact18++;if(e==0)extreme0++;
  if(m==2&&sig1<beta0+12){puts("ROOM CLAIM sigma1 FAILS");exit(1);}
  string key=S.substr(0,m);Row&r=R.at(key);
  G LT,LB;if(!lab(x->T_,r.d,LT)||!lab(x->B,r.p,LB))return false;
  LB.insideout(); // b on place p
  if(LB.cnt(LB.col[LB.root])!=beta1||LB.pl[LB.root]!=r.p){puts("B root wrong");exit(1);}
  // U
  W uw="0"+key;T tu(uw);G U;U.col=tu.side;U.pl=r.pl;U.E=tu.E;int ux=tu.sp.back();
  // colours in W: u = 0, b = s1 = 1
  if(LB.col[LB.root]!=1)LB.flipcol();
  W A=S.substr(m);T ta(A);int acol=(m+1)&1,f=ta.sp[0],l=ta.sp.back();int beta=LB.cnt(U.col[ux]);if(beta!=(m==1?beta1:beta0)){puts("beta wrong");exit(1);}
  int apl=r.dl+beta,asz=ta.sz[ta.side[f]];if(asz-1-apl<5){puts("ROOM: a has depth < 5");exit(1);}if(nodes(A)<26){puts("A short");exit(1);}
  vector<int>pa;if(!piece(A,apl,ta.sz[ta.side[l]]-1-e,pa))return false;G LA;LA.pl=pa;for(int v=0;v<ta.n;v++)LA.col.push_back(ta.side[v]^acol);LA.E=ta.E;
  G w=U;LB.shiftby(w);int ob=w.add(LB);LA.shiftby(w);int oa=w.add(LA);w.E.push_back({0,ob+LB.root});w.E.push_back({ux,oa+f});
  // T below, W above
  if(LT.col[LT.root]!=1)LT.flipcol();G all=LT;w.shiftby(all);int ow=all.add(w);all.E.push_back({LT.root,ow+0});all.root=ow+oa+l;
  if(all.col[all.root])all.flipcol();out=all;return true;}
static const char* check(const G&g,int n,int e){if((int)g.col.size()!=n)return "size";if((int)g.E.size()!=n-1)return "edges";int k[2]={g.cnt(0),g.cnt(1)};vector<char>a(k[0]),b(k[1]),s(n);
  for(int v=0;v<n;v++){auto&u=g.col[v]?b:a;if(g.pl[v]<0||g.pl[v]>=(int)u.size()||u[g.pl[v]])return "places";u[g.pl[v]]=1;}
  vector<int>par(n),deg(n);iota(par.begin(),par.end(),0);function<int(int)>F=[&](int i){return par[i]==i?i:par[i]=F(par[i]);};
  for(auto&ed:g.E){if(g.col[ed.first]==g.col[ed.second])return "colour";int q=g.pl[ed.first]+g.pl[ed.second];if(q>n-2||s[q])return "sum";s[q]=1;if(++deg[ed.first]>3||++deg[ed.second]>3)return "degree";if(F(ed.first)==F(ed.second))return "cycle";par[F(ed.first)]=F(ed.second);}
  if(g.col[g.root]!=0||k[0]-1-g.pl[g.root]!=e)return "root depth";return 0;}
static P base(int n){return P(new X{true,stretch(n),0,0,n});}
static P step(P T_,P B,int extra){W S=stretch(B->n+18+extra);return P(new X{false,S,T_,B,T_->n+B->n+nodes(S)+1});}
static P rand_(int budget,int depth){if(budget<97)return base(rnd(26,max(26,min(budget,60))));P B=rand_(rnd(26,max(26,(budget-19)/3)),depth+1);int extra=RNG()%2?rnd(0,1):rnd(0,40);
  int tb=budget-2*B->n-19-extra;if(tb<26)tb=26;P T_=rand_(tb,depth+1);return step(T_,B,extra);}
static int dep(const P&x){return x->base?0:1+max(dep(x->T_),dep(x->B));}
int main(int c,char**v){int mode=atoi(v[1]),cnt=atoi(v[2]);RNG.seed(atoi(v[3]));
  {ifstream in("/home/user/graceful/src/lobster/longarms/utable.txt");string line;while(getline(in,line)){istringstream s(line);string k;Row r;s>>k>>r.d>>r.p>>r.dl;int y;while(s>>y)r.pl.push_back(y);R[k]=r;}}
  long ok=0,bad=0,fail=0;int mx=0,mn=1<<30,md=0;
  for(int i=0;i<cnt;i++){P x;
    if(mode==0){P T_=base(26+RNG()%3),B=base(26+RNG()%3);x=step(T_,B,RNG()%2);} // smallest members
    else if(mode==1){x=rand_(rnd(200,2000),0);if(x->n>2000){i--;continue;}}
    else {x=base(26+RNG()%6);for(;;){P B=base(26+RNG()%4);P y=step(x,B,0);if(y->n>2000)break;x=y;}}
    for(int e=0;e<5;e++){G g;if(!lab(x,e,g)){fail++;continue;}const char*why=check(g,x->n,e);if(why){bad++;if(bad<5)printf("WRONG %s n=%d e=%d\n",why,x->n,e);}else ok++;}
    mx=max(mx,x->n);mn=min(mn,x->n);md=max(md,dep(x));printf("tree %d n=%d depth=%d: right %ld wrong %ld notbuilt %ld; m1 %ld m2 %ld tight %ld S=B+18 %ld\n",i,x->n,dep(x),ok,bad,fail,m1,m2,tightm,exact18);fflush(stdout);}
  printf("mode %d: %ld right, %ld wrong, %ld not built (piece search); %d..%d nodes, depth to %d; m=1 %ld, m=2 %ld, sigma0 at beta1+6/7 %ld, S exactly B+18 %ld, e=0 %ld\n",mode,ok,bad,fail,mn,mx,md,m1,m2,tightm,exact18,extreme0);}
