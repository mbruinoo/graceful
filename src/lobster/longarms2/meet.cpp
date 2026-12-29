// meet.cpp: whole trees of LONG_ARMS_2.md, labelled by the rule of the proof and tested from the definition.
// Words are read from the node next to the meeting node u outwards; that first spine node has colour 1, u colour 0.
// usage: meet mode trees seed   (0: three arms, any sizes; 1: any tree of class P + two arms; 2: balanced trees, meets inside meets)
#include "../../../notes/proofs/check_lobster_every_B/lib.h"
struct L{vector<int>col,pl;vector<pair<int,int>>E;int root=0;int cnt(int c)const{int k=0;for(int x:col)k+=x==c;return k;}};
static L fromPiece(const W&w,const vector<int>&pl,int c0){T t(w);L l;l.col.resize(t.n);for(int v=0;v<t.n;v++)l.col[v]=t.side[v]^c0;l.pl=pl;l.E=t.E;return l;}
static L stacked(const vector<L>&ps,vector<int>&off){L o;int c[2]={0,0};for(auto&p:ps){int b=o.col.size();off.push_back(b);for(size_t v=0;v<p.col.size();v++){o.col.push_back(p.col[v]);o.pl.push_back(p.pl[v]+c[p.col[v]]);}for(auto&e:p.E)o.E.push_back({e.first+b,e.second+b});c[0]+=p.cnt(0);c[1]+=p.cnt(1);}return o;}
static void comp(L&l){int c[2]={l.cnt(0),l.cnt(1)};for(size_t v=0;v<l.col.size();v++)l.pl[v]=c[l.col[v]]-1-l.pl[v];}
static void swapc(L&l){for(auto&c:l.col)c^=1;}
static bool mixed(const W&w){if(w.size()<12)return false;W m=w.substr(3,w.size()-7);bool a13=1,a02=1,a20=1;for(size_t i=0;i<m.size();i++){a13&=m[i]=='1'||m[i]=='3';a02&=m[i]==((i&1)?'2':'0');a20&=m[i]==((i&1)?'0':'2');}return !(a13||a02||a20);}
static long pieces,nII,nI,fails;
// a labelled stretch: first spine node on place p, last on q
static bool lab2(const W&w,int p,int q,vector<int>&out){if(!inD(w,p,q))return false;for(int r=0;r<30;r++){labCalls=0;if(label(w,p,q,out)){T t(w);pieces++;return isAlpha(t,out)&&out[t.sp[0]]==p&&out[t.sp.back()]==q;}}
  if(nodes(w)<=40){T t(w);out=solve(t,{{t.sp[0],p},{t.sp.back(),q}},t.n-2,400,20000);if(!out.empty()&&isAlpha(t,out)){pieces++;return true;}}
  fprintf(stderr,"piece not found %s %d %d\n",w.c_str(),p,q);return false;}
// one end asked (end 0 = first spine node, 1 = last), on place x; the other end is free: try depths 5,1,2,3,6
static bool lab1(const W&w,int end,int x,vector<int>&out){auto a=sides(w);int la=(w.size()-1)&1,S[2]={a[0],a[la]};
  for(int d:{5,1,2,3,6,7,8}){int y=S[1-end]-1-d;int p=end?y:x,q=end?x:y;if(!inD(w,p,q)||excludedPair(w,p,q))continue;if(lab2(w,p,q,out))return true;}
  fprintf(stderr,"no one-end piece n=%d end=%d x=%d\n",nodes(w),end,x);return false;}
static int rs(const W&w){return sides(w)[0];} static int os_(const W&w){return sides(w)[1];} // nodes on root colour / other colour
// ---- trees of class P or M, seen from their root
struct X{int kind;W w;shared_ptr<X>G,A,B;}; // 0 stretch (root = far end of w... w read from the root), 1 meet(G?,A,B) with a top stretch w
typedef shared_ptr<X> P;
static bool meet(const function<bool(int,L&)>&G,const P&A,const P&B,L&out,int*gRootAt);
static bool lab(const P&x,int place,bool depth,L&out); // root has colour 0 in out
// number of nodes of root colour / other colour
static array<long,2> cnt(const P&x){if(x->kind==0)return {rs(x->w),os_(x->w)};auto a=cnt(x->A),b=cnt(x->B);auto s=sides(x->w);int k=x->w.size(); // w from root: nodes s[0] on root colour
  int cu=k&1; // colour of u relative to the root
  array<long,2>o{s[0],s[1]};o[cu]++;o[cu^1]+=a[0]+b[0];o[cu]+=a[1]+b[1];return o;}
// Order I: G (root depth d), U = u + first letter of the arm A, arm B (root place p), rest of A. A and B are stretches.
static bool orderI(const function<bool(int,L&)>&G,const W&A,const W&B,L&out){
  W U="0"+A.substr(0,1);T tu(U);int xl=tu.sp.back();int d=-1,p=-1;vector<int>plu;
  for(int dd=0;dd<=4&&d<0;dd++){int pp=tu.sz[0]-1-dd;if(pp<0||pp>4)continue;vector<int>r=solve(tu,{{tu.sp[0],dd},{xl,tu.sz[tu.side[xl]]-1}},tu.n-2,30);if(!r.empty()&&isAlpha(tu,r)){d=dd;p=pp;plu=r;}}
  if(d<0){fprintf(stderr,"U fail\n");return false;}
  L LG;if(!G(d,LG))return false;
  vector<int>plb;if(!lab1(B,0,p,plb))return false;L LB=fromPiece(B,plb,1);
  W A2=A.substr(1);vector<int>pa;if(!lab1(A2,0,rs(B),pa)){return false;}L LA=fromPiece(A2,pa,0); // a is the second spine node: colour 0
  L lu=fromPiece(U,plu,0);vector<int>off;L Wl=stacked({lu,LB,LA},off);T tb(B),ta(A2);
  Wl.E.push_back({0,off[1]+tb.sp[0]});Wl.E.push_back({xl,off[2]+ta.sp[0]});
  swapc(LG);vector<int>off2;out=stacked({LG,Wl},off2);out.E.push_back({LG.root,off2[1]+0});out.root=0;return true;}
// Order II: G (root a on depth h) lowest, U = u + first k letters of arm A, rest of A (b' on place 1), arm B (t on place o(A)-h).
// restA / whole B are given as labellers: restA(place 1), B(place) with their roots on colour 0 in the answer.
static bool orderII(const function<bool(L&)>&G,int h,const W&head,const function<bool(int,L&)>&rest,long oA,const function<bool(long,L&)>&Bf,L&out){
  W U="0"+head;T tu(U);int xl=tu.sp.back();auto a=sides(U);vector<int>plu;if(head.size()%2||!lab2(U,h,a[0]-2,plu)){fprintf(stderr,"U2 fail %s\n",U.c_str());return false;}
  L LG;if(!G(LG))return false;L LR;if(!rest(1,LR))return false;L LB;if(!Bf(oA-h,LB))return false;
  L lu=fromPiece(U,plu,0);swapc(LR);swapc(LB);swapc(LG);vector<int>off;out=stacked({LG,lu,LR,LB},off);
  out.E.push_back({off[0]+LG.root,off[1]+0});out.E.push_back({off[1]+xl,off[2]+LR.root});out.E.push_back({off[1]+0,off[3]+LB.root});out.root=off[0]+LG.root;return true;}
// cut a long stretch w (read from u) into head (even, >=12 letters, u+head >= 26 and mixed) and rest (>=32, mixed)
static int cutAt(const W&w){for(int k=12;k<(int)w.size();k+=2){W U="0"+w.substr(0,k),r=w.substr(k);if(nodes(U)>=26&&mixed(U)&&sides(U)[0]>=7)return (nodes(r)>=32&&mixed(r))?k:0;}return 0;}
static bool stretchAt(const W&w,long place,L&out){ // first spine node on place
  vector<int>pl;if(!lab1(w,0,place,pl))return false;out=fromPiece(w,pl,0);out.root=0;return true;}
// label the tree x with its root (colour 0) on the given place
static bool lab(const P&x,int place,bool depth,L&out){
  if(x->kind==0){auto s=sides(x->w);if(depth)place=s[0]-1-place;return stretchAt(x->w,place,out);}
  // meet: top stretch w (read from the root down to u), branches A (long top stretch) and B
  const W&w=x->w;auto s=sides(w);int k=w.size();W fromU(w.rbegin(),w.rend()); // read from the node next to u
  if(depth){L o;if(!lab(x,place,false,o))return false;comp(o);out=o;return true;}
  long oA=cnt(x->A)[1],rB=cnt(x->B)[0];int K=s[0]-6;
  int acut=cutAt(x->A->w);if(!acut){fprintf(stderr,"no cut\n");return false;}
  int h=4;long t=oA-h,dep=rB-1-t;if(dep<0){fprintf(stderr,"condition: dep<0\n");return false;}
  P Ar(new X(*x->A));Ar->w=x->A->w.substr(acut);
  auto G=[&](L&g)->bool{ // a = last letter of w on depth h, root = first letter of w on the place asked
    T tw(w);int a=tw.sp.back(),cc=tw.side[a];int sa=tw.sz[cc];vector<int>pl;if(!lab2(w,place,sa-1-h,pl))return false;g=fromPiece(w,pl,0);if(cc){swapc(g);} // make a colour 0
    g.root=a;return true;};
  auto rest=[&](int q,L&r)->bool{return lab(Ar,q,false,r);};
  auto Bf=[&](long t_,L&b)->bool{ if(x->B->kind==0)return stretchAt(x->B->w,t_,b);
    int KB=sides(x->B->w)[0]-6;long d=cnt(x->B)[0]-1-t_;if(t_<=KB)return lab(x->B,t_,false,b);if(d<=KB)return lab(x->B,d,true,b);fprintf(stderr,"condition: B range t=%ld d=%ld K=%d\n",t_,d,KB);return false;};
  L o;if(!orderII(G,h,x->A->w.substr(0,acut),rest,oA,Bf,o))return false;nII++;
  // root: first letter of w; make its colour 0
  int rootIdx=0; // G is the first block, spine node order: first spine node of w is node 0
  if(o.col[rootIdx])swapc(o);o.root=rootIdx;out=o;return true;}
static bool alpha(const L&l){int n=l.col.size();if((int)l.E.size()!=n-1)return false;int k[2]={l.cnt(0),l.cnt(1)};vector<char>a(k[0]),b(k[1]),s(n);for(int v=0;v<n;v++){auto&u=l.col[v]?b:a;if(l.pl[v]<0||l.pl[v]>=(int)u.size()||u[l.pl[v]])return false;u[l.pl[v]]=1;}
  vector<int>par(n);for(int i=0;i<n;i++)par[i]=i;function<int(int)>f=[&](int i){return par[i]==i?i:par[i]=f(par[i]);};
  for(auto&e:l.E){if(l.col[e.first]==l.col[e.second])return false;int q=l.pl[e.first]+l.pl[e.second];if(q>n-2||s[q])return false;s[q]=1;if(f(e.first)==f(e.second))return false;par[f(e.first)]=f(e.second);}
  return true;}
static int R(int a,int b){return a+RNG()%(b-a+1);}
// random words; style: 0 any letter, 1 heavy on the other colour, 2 heavy on the root colour, 3 balanced
static W word(int n,int style){for(;;){W w;if(style==0)w=randomWord(n,-1);else{const char*pair_[4]={"",0,0,0};int i=0;while(nodes(w)<n){bool odd=i&1;char c;
        if(RNG()%8==0)c='0'+RNG()%4;else if(style==1)c=odd?'3':'0';else if(style==2)c=odd?'0':'3';else c=RNG()%3?'1':'0'+RNG()%3;if(c=='0'&&w.size()>1&&w[w.size()-1]=='0'&&w[w.size()-2]=='0')c='1';w+=c;i++;}}
    if(mixed(w)&&w.find("000")==W::npos&&nodes(w)>=n)return w;}}
static W armWord(int n,int style){for(;;){W w=word(max(n,80),style);if(cutAt(w)&&mixed(w.substr(1))&&mixed(w.substr(2)))return w;}}
int main(int c,char**v){int mode=atoi(v[1]),count=atoi(v[2]),seed=atoi(v[3]);RNG.seed(seed);long ok=0,bad=0,tried=0;long minn=1<<30,maxn=0,tot=0;int uI=0,uII=0,depthMax=0;
  auto done=[&](bool r,L&o){if(r)r=alpha(o);if(r)ok++;else bad++;long n=o.col.size();if(r){minn=min(minn,n);maxn=max(maxn,n);tot+=n;}};
  while(ok+bad<count&&bad<10){
    if(mode<2){ // G + two long arms
      int sa=R(0,3),sb=R(0,3);W A=armWord(R(80,RNG()%3?200:900),sa),B=armWord(R(80,RNG()%3?200:900),sb);
      P g;if(mode==0){g=P(new X{0,word(R(40,RNG()%3?150:900),R(0,3)),0,0,0});}
      else{ // a tree with property P: a meet with a top stretch, two stretches balanced enough
        for(;;){P a(new X{0,armWord(R(80,200),R(0,3)),0,0,0}),b(new X{0,armWord(R(80,200),R(0,3)),0,0,0});if(cnt(a)[1]<=cnt(b)[0]+3){g=P(new X{1,word(R(40,150),R(0,3)),0,a,b});break;}if(cnt(b)[1]<=cnt(a)[0]+3){g=P(new X{1,word(R(40,150),R(0,3)),0,b,a});break;}}}
      // g read from its own root (away from u)
      auto Gat=[&](int depth,L&o)->bool{return lab(g,depth,true,o);};
      if(os_(A)>rs(B)+3&&os_(B)<=rs(A)+3&&RNG()%2)swap(A,B);
      L o;bool r;if(os_(A)<=rs(B)+3){int k=cutAt(A);W rest_=A.substr(k);
          r=orderII([&](L&x){return Gat(4,x);},4,A.substr(0,k),[&](int q,L&x){return stretchAt(rest_,q,x);},os_(A),[&](long t,L&x){return stretchAt(B,t,x);},o);uII++;}
      else{r=orderI(Gat,A,B,o);uI++;}
      if(r){auto ca=cnt(g);if((long)o.col.size()!=nodes(A)+nodes(B)+1+ca[0]+ca[1]){fprintf(stderr,"node count wrong\n");r=false;}}
      done(r,o);
    }else{ // meets inside meets: a balanced binary shape of the asked height
      function<P(int,int)>build=[&](int h,int top)->P{ if(h==0)return P(new X{0,armWord(top,3),0,0,0});
        for(int tr=0;tr<200;tr++){P a=build(h-1,R(90,130)),b=build(h-1,R(90,130));P x(new X{1,word(top,3),0,a,b});bool good=false;for(int sw=0;sw<2&&!good;sw++){long oA=cnt(x->A)[1],rB=cnt(x->B)[0],t=oA-4,d=rB-1-t;long KB=x->B->kind==0?1000000:sides(x->B->w)[0]-6;good=d>=0&&(t<=KB||d<=KB)&&cutAt(x->A->w);if(!good)swap(x->A,x->B);}
          if(good)return x;tried++;} fprintf(stderr,"no pair h=%d\n",h);exit(1);};
      int h=R(1,4);P x=build(h,R(100,160));depthMax=max(depthMax,h);L o;bool r=lab(x,R(0,max(0,sides(x->w)[0]-6)),false,o);if(r){auto cx=cnt(x);if((long)o.col.size()!=cx[0]+cx[1]){fprintf(stderr,"node count wrong\n");r=false;}}done(r,o);
    }
  }
  printf("mode=%d seed=%d: %ld trees right, %ld wrong; %ld..%ld nodes (%ld in all); order I %d, order II %d; meets labelled inside mode 2: %ld, height up to %d, pairs refused by the condition %ld; long pieces %ld\n",mode,seed,ok,bad,minn,maxn,tot,uI,uII,nII,depthMax,tried,pieces);return bad>0;}
