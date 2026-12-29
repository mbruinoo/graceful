// point.cpp: whole trees of LONG_ARMS_4.md (any orientation of long stretches), labelled by the rule of the proof and
// tested from the definition. Lobster words are read from the junction nearer the root downwards.
// usage: point junctions trees seed
#include "../../../notes/proofs/check_lobster_every_B/lib.h"
struct L{vector<int>col,pl;vector<pair<int,int>>E;int root=0;int cnt(int c)const{int k=0;for(int x:col)k+=x==c;return k;}};
static L fromPiece(const W&w,const vector<int>&pl,int c0){T t(w);L l;l.col.resize(t.n);for(int v=0;v<t.n;v++)l.col[v]=t.side[v]^c0;l.pl=pl;l.E=t.E;return l;}
static L stacked(const vector<L>&ps,vector<int>&off){L o;int c[2]={0,0};for(auto&p:ps){int b=o.col.size();off.push_back(b);for(size_t v=0;v<p.col.size();v++){o.col.push_back(p.col[v]);o.pl.push_back(p.pl[v]+c[p.col[v]]);}for(auto&e:p.E)o.E.push_back({e.first+b,e.second+b});c[0]+=p.cnt(0);c[1]+=p.cnt(1);}return o;}
static void comp(L&l){int c[2]={l.cnt(0),l.cnt(1)};for(size_t v=0;v<l.col.size();v++)l.pl[v]=c[l.col[v]]-1-l.pl[v];}
static void swapc(L&l){for(auto&c:l.col)c^=1;}
static long pieces;
// spine node on the first (end 0) and last (end 1) letter
static bool lab2(const W&w,int p,int q,vector<int>&out){if(!inD(w,p,q))return false;for(int r=0;r<30;r++){labCalls=0;if(label(w,p,q,out)){T t(w);pieces++;return isAlpha(t,out)&&out[t.sp[0]]==p&&out[t.sp.back()]==q;}}
  if(nodes(w)<=40){T t(w);out=solve(t,{{t.sp[0],p},{t.sp.back(),q}},t.n-2,400,20000);if(!out.empty()&&isAlpha(t,out)){pieces++;return true;}}
  fprintf(stderr,"piece not found %s %d %d\n",w.c_str(),p,q);return false;}
// end `end` on place x, the other end free
static bool lab1(const W&w,int end,int x,vector<int>&out){auto a=sides(w);int la=(w.size()-1)&1,S[2]={a[0],a[la]};
  for(int d:{5,1,2,3,6,7,8}){int y=S[1-end]-1-d;int p=end?y:x,q=end?x:y;if(!inD(w,p,q)||excludedPair(w,p,q))continue;if(lab2(w,p,q,out))return true;}
  fprintf(stderr,"no one-end piece n=%d end=%d x=%d\n",nodes(w),end,x);return false;}
// ---- the tree: a junction has two children; each child is a stretch `down` (from the junction) ending free or at a junction
struct J;struct C{W top,low;shared_ptr<J>v;W all()const{return top+low;}};  // low nonempty only when both ends chose the stretch
struct J{C c[2];int lng;int skip;/* lng: -1 parent stretch, 0/1 child */};
static long sizeB(const C&c){long n=nodes(c.all());if(c.v)n+=1+sizeB(c.v->c[0])+sizeB(c.v->c[1]);return n;}
static long bigT,mUsed[3],nCaseA,nCaseB,nSplit,nUp;
static bool join(const J&u,const W&R,int e,L&out);
// a child branch, rooted at its end next to the junction above (root colour 1), root at depth e
static bool branch(const C&c,int e,L&o){
  if(!c.v){W w=c.all();auto a=sides(w);vector<int>pl;if(!lab1(w,0,a[0]-1-e,pl))return false;o=fromPiece(w,pl,1);o.root=0;return true;}
  W all=c.all(),R(all.rbegin(),all.rend()); // parent stretch read from the lower junction upwards
  if(!join(*c.v,R,e,o))return false;if(o.col[o.root]!=1)swapc(o);return true;}
// W-part at junction u: U (u + first m letters of S), B, then S without those letters, then T' above it.
// farDepth: the depth asked of the last spine node of S when there is no T'. u gets colour 0, place d.
struct Res{L l;int d;int uIdx;int farIdx;};
static bool wpart(const W&S,const C&B,const L*Tp,int TpPlace,int farDepth,Res&res){
  for(int m=1;m<=2;m++){
    W U="0"+S.substr(0,m);T tu(U);int xl=tu.sp.back();int d=-1,p=-1,dl=0;vector<int>plu;
    for(int de=0;de<=(m==1?0:2)&&d<0;de++)for(int dd=0;dd<=4&&d<0;dd++){int pp=tu.sz[0]-1-dd;if(pp<0||pp>4||tu.sz[tu.side[xl]]-1-de<0)continue;vector<int>r=solve(tu,{{tu.sp[0],dd},{xl,tu.sz[tu.side[xl]]-1-de}},tu.n-2,30);if(!r.empty()&&isAlpha(tu,r)){d=dd;p=pp;dl=de;plu=r;}}
    if(d<0){fprintf(stderr,"U fail %s\n",U.c_str());return false;}
    // colour of B's nodes: B's root is coloured 1
    long nb=sizeB(B);L LB;if(!branch(B,p,LB))return false;comp(LB); // root on place p
    if((long)LB.col.size()!=nb){fprintf(stderr,"B size\n");return false;}
    int xc=tu.side[xl];int acol=xc^1;long beta=LB.cnt(xc);
    W A=S.substr(m);auto as=sides(A);if(as[0]<dl+beta+6)continue;
    int off_=dl+beta;vector<int>pa;
    if(Tp){ if(!lab2(A,off_,as[(A.size()-1)&1]-1-TpPlace,pa)){return false;} }
    else if(farDepth>=0){ if(!lab2(A,off_,as[(A.size()-1)&1]-1-farDepth,pa))return false; }
    else { if(!lab1(A,0,off_,pa))return false; }
    L la=fromPiece(A,pa,acol);T ta(A);vector<int>off;vector<L>ps={fromPiece(U,plu,0),LB,la};
    if(Tp){ps.push_back(*Tp);}
    L Wl=stacked(ps,off);Wl.E.push_back({0,off[1]+LB.root});Wl.E.push_back({xl,off[2]+ta.sp[0]});
    int far=off[2]+ta.sp.back();if(Tp){Wl.E.push_back({far,off[3]+Tp->root});}
    res.l=Wl;res.d=d;res.uIdx=0;res.farIdx=far;mUsed[m]++;return true;}
  fprintf(stderr,"no m\n");return false;}
// junction u with parent stretch R (read from u towards the root). R empty: u itself is the root, on the place d returned.
// R nonempty: the far end of R at depth e (e<=4). out.root = that node; colours arbitrary.
static bool join(const J&u,const W&R,int e,L&out){
  if(u.lng<0){ // case (a): the long stretch is R
    const C&B=u.c[u.skip],&X=u.c[1-u.skip];if(R.empty()){fprintf(stderr,"case a without R\n");return false;}
    Res r;if(!wpart(R,B,0,0,e,r))return false;nCaseA++;
    L LT;if(!branch(X,r.d,LT))return false; // root of X at depth d, u on place d: the joining rule
    if(LT.col[LT.root]!=1)swapc(LT);
    vector<int>off;L all=stacked({LT,r.l},off);all.E.push_back({LT.root,off[1]+r.uIdx});all.root=off[1]+r.farIdx;out=all;return true;}
  // case (b): the long stretch is a child; X = R
  const C&Z=u.c[u.lng],&B=u.c[1-u.lng];L Tp;bool has=false;int tpPlace=0;
  if(Z.v){ has=true; if(Z.low.empty()){ if(!join(*Z.v,W(),-1,Tp))return false; if(Tp.col[Tp.root]!=0){} tpPlace=Tp.pl[Tp.root]; nUp++; }
      else{ W low(Z.low.rbegin(),Z.low.rend()); if(!join(*Z.v,low,1,Tp))return false; comp(Tp); tpPlace=1; nSplit++; } }
  // colour of the far end of Z.top: its first node has colour 1
  if(has){int farc=1^((Z.top.size()-1)&1); // parity changes by the m letters are absorbed: the node is the same
    if(Tp.col[Tp.root]!=(farc^1))swapc(Tp);}
  Res r;if(!wpart(Z.top,B,has?&Tp:0,tpPlace,-1,r))return false;nCaseB++;
  if(R.empty()){out=r.l;out.root=r.uIdx;return true;}
  // X = R read from u: near end (colour 1) at depth d, far end on place e
  auto a=sides(R);int la=(R.size()-1)&1,sn=a[0],sf=a[la];vector<int>pr;if(!lab2(R,sn-1-r.d,e,pr))return false;L LR=fromPiece(R,pr,1);T tr(R);
  vector<int>off;L all=stacked({LR,r.l},off);all.E.push_back({off[0]+tr.sp[0],off[1]+r.uIdx});all.root=off[0]+tr.sp.back();comp(all);out=all;return true;}
static bool alpha(const L&l){int n=l.col.size();if((int)l.E.size()!=n-1)return false;int k[2]={l.cnt(0),l.cnt(1)};vector<char>a(k[0]),b(k[1]),s(n);for(int v=0;v<n;v++){auto&u=l.col[v]?b:a;if(l.pl[v]<0||l.pl[v]>=(int)u.size()||u[l.pl[v]])return false;u[l.pl[v]]=1;}
  vector<int>par(n),deg(n);for(int i=0;i<n;i++)par[i]=i;function<int(int)>f=[&](int i){return par[i]==i?i:par[i]=f(par[i]);};
  for(auto&e:l.E){if(l.col[e.first]==l.col[e.second])return false;int q=l.pl[e.first]+l.pl[e.second];if(q>n-2||s[q])return false;s[q]=1;deg[e.first]++;deg[e.second]++;if(f(e.first)==f(e.second))return false;par[f(e.first)]=f(e.second);}
  return true;}
static int R_(int a,int b){return a+RNG()%(b-a+1);}
// every 8 letters in a row: not all 1/3, not 0 and 2 in turn
static bool rich(const W&w){if(w.find("000")!=W::npos)return false;for(size_t i=0;i+8<=w.size();i++){bool a=1,b=1,c=1;for(int k=0;k<8;k++){char x=w[i+k];a&=x=='1'||x=='3';b&=x==((k&1)?'2':'0');c&=x==((k&1)?'0':'2');}if(a||b||c)return false;}return true;}
// a random rich word of at least n nodes: style 0 any letters, 1 heavy on one colour, 2 on the other, 3 mostly leaves
static W word(int n){int style=R_(0,3);for(;;){W w;int i=0;while(nodes(w)<n){bool odd=i&1;char c;
      if(style==0||RNG()%5==0)c='0'+RNG()%4;else if(style==1)c=odd?'3':'0';else if(style==2)c=odd?'0':'3';else c=RNG()%3?'1':'0'+RNG()%3;
      size_t k=w.size();if(c=='0'&&k>1&&w[k-1]=='0'&&w[k-2]=='0')c='1';
      if(k>=7&&!rich(w.substr(k-7)+c))c=rich(w.substr(k-7)+'0')?'0':rich(w.substr(k-7)+'2')?'2':'1';w+=c;i++;}
    if(rich(w))return w;}}
static int pad(){return RNG()%2?0:R_(0,60);}
// random shape, then lengths from the bottom up
static shared_ptr<J> shape(int k){auto u=make_shared<J>();int rest=k-1;int a=rest?R_(0,rest):0;if(RNG()%3==0)a=rest/2;
  if(a)u->c[0].v=shape(a);if(rest-a)u->c[1].v=shape(rest-a);
  u->lng=R_(-1,1);u->skip=u->lng<0?R_(0,1):1-u->lng;return u;}
static void lengths(J&u){for(int i=0;i<2;i++)if(u.c[i].v)lengths(*u.c[i].v);
  // skipped branch first (it never is the long child), then the long child
  int order[2]={u.lng==0?1:0,u.lng==0?0:1};
  for(int k=0;k<2;k++){int i=order[k];C&c=u.c[i];long up=u.lng==i?sizeB(u.c[1-i])+22+pad():0;long dn=0;
    if(c.v&&c.v->lng<0)dn=sizeB(c.v->c[c.v->skip])+22+pad();
    for(;;){long want=max<long>(up+dn,75+pad());W w=word(want);
      if(up&&dn){size_t j=0;while(nodes(w.substr(0,j))<up)j++;c.top=w.substr(0,j);c.low=w.substr(j);if(nodes(c.low)<dn||nodes(c.low)<72){dn+=4;continue;}}
      else{c.top=w;c.low="";}
      break;}}}
int main(int argc,char**argv){int k=atoi(argv[1]),count=atoi(argv[2]),seed=atoi(argv[3]);RNG.seed(seed);long ok=0,bad=0,tot=0,minn=1<<30,maxn=0,caps=0;
  while(ok+bad<count&&bad<5){
    int kk=R_(2,k);auto u=shape(kk);lengths(*u);
    long up=u->lng<0?sizeB(u->c[u->skip])+22+pad():0;W R=word(max<long>(up,75+pad()));
    long n=nodes(R)+1+sizeB(u->c[0])+sizeB(u->c[1]);if(n>9000){caps++;continue;}
    int e=R_(0,4);L o;bool r=join(*u,R,e,o);if(r)r=alpha(o)&&(long)o.col.size()==n;if(r){int m=o.cnt(o.col[o.root]);r=o.pl[o.root]==m-1-e;}
    if(r){ok++;tot+=n;minn=min(minn,n);maxn=max(maxn,n);}else{bad++;fprintf(stderr,"FAILED n=%ld\n",n);}}
  printf("junctions<=%d seed=%d: %ld trees right, %ld wrong; %ld..%ld nodes (%ld in all); (a) %ld, (b) %ld; stretch used from both ends %ld, long child with no lower piece %ld; m=1 %ld, m=2 %ld; shapes over 9000 nodes skipped %ld; long pieces %ld\n",k,seed,ok,bad,minn,maxn,tot,nCaseA,nCaseB,nSplit,nUp,mUsed[1],mUsed[2],caps,pieces);return bad>0;}
