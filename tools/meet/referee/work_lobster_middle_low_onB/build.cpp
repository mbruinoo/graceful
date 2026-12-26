// build MODE SECONDS SEED C : whole labellings by following the proof literally, tested from the definition
// MODE opp (random words, ends on opposite sides), steep (1 0 1 0 1 0 ... 0 1 0 1 0 1), tree (one word round every ending of my tables), one (both ends on one side)
#include "tables.hpp"
#include "tlab.hpp"
#include "jump.hpp"
#include <chrono>
typedef long long ll;
static map<string,ll> cn;static ll wrong=0;static ll lo=1e9,hi=0;
static void bad(const char*m,const string&w,int p,int q){if(wrong++<15)printf("PROBLEM %s %s p=%d q=%d\n",m,w.c_str(),p,q);}
struct W{string w;int n;V a,b;W(const string&s):w(s),n(s.size()),a(n+1),b(n+1){for(int i=0;i<n;i++){a[i+1]=a[i]+on(w[i],i&1,0);b[i+1]=b[i]+on(w[i],i&1,1);}}
  int A()const{return a[n];}int B()const{return b[n];}};
static int lastlet=0;
// definition test: distinct places filling both sides, sums 0..n-2, graceful differences, ends
static bool right(const string&w,const V&pl,int p,int q){int m=w.size();int A=cnt(w,0,0),B=cnt(w,0,1),n=A+B;if((int)pl.size()!=n)return false;
  vector<int> g(n),used(n,0),dif(n,0);int o=0,ps=-1,first=-1,last=-1;auto edge=[&](int x,int y){int d=abs(g[x]-g[y]);if(d<1||d>=n||dif[d]++)return false;return true;};
  for(int i=0;i<m;i++){int k=w[i]-'0'+1;for(int j=0;j<k;j++){int s=(i+j)&1;int x=pl[o+j];if(x<0||x>=(s?B:A))return false;g[o+j]=s?n-1-x:x;if(used[g[o+j]]++)return false;}
    if(ps>=0&&!edge(ps,o))return false;for(int j=1;j<k;j++)if(!edge(o+j-1,o+j))return false;ps=o;if(!i)first=pl[o];last=pl[o];o+=k;}
  return first==p&&last==q;}
// stack: segments of the word [from,to) on layers. add() puts places of a piece (own order) with offsets
struct Stack{const W&X;V off;V pl;int h[2]={0,0};Stack(const W&x):X(x),off(x.n+1,0){for(int i=0;i<x.n;i++)off[i+1]=off[i]+x.w[i]-'0'+1;pl.assign(off[x.n],-1);}
  void put(int f,int t,const V&p,size_t from=0){size_t o=from;for(int i=f;i<t;i++)for(int k=0;k<=X.w[i]-'0';k++)pl[off[i]+k]=p[o++]+h[(i+k)&1];}
  void up(int f,int t){h[0]+=X.a[t]-X.a[f];h[1]+=X.b[t]-X.b[f];}};
static bool cutmet(const W&X,int p,int q,int sq,int&c,int&d,int&e){for(c=1;c<X.n;c++){d=X.a[c]-1-p;e=q-(sq?X.b[c]:X.a[c]);if(d<0||e<0)continue;if((d==0&&e>=5)||(e==0&&d>=5))continue;
    if(X.a[c]+X.b[c]>=20&&X.A()+X.B()-X.a[c]-X.b[c]>=20)return true;}return false;}
static bool buildCut(const W&X,int c,int de,int ep,V&out){int d;if(de>=1&&ep>=1){d=1;while(d==de||d==ep)d++;}else d=5;V x,y;
  if(!labT(X.w.substr(0,c),de,d,true,x)||!labT(X.w.substr(c),d,ep,false,y))return false;Stack S(X);S.put(0,c,x);S.up(0,c);S.put(c,X.n,y);out=S.pl;return true;}
static bool layout3(const W&X,int i,const Lay&l,V&out){int nx=l.nx,ms=i+l.f,me=X.n-l.k;if(!(nx<ms&&ms<me)){return false;}V M,N;
  if(!labT(X.w.substr(ms,me-ms),l.d1,l.d2,true,M)||!labT(X.w.substr(nx,ms-nx),l.g,l.n0,false,N))return false;
  Stack S(X);S.put(ms,me,M);S.up(ms,me);S.put(0,nx,l.pl);S.put(me,X.n,l.pl,S.off[nx]);S.up(0,nx);S.up(me,X.n);S.put(nx,ms,N);out=S.pl;return true;}
static Tables TB;
static bool walk(const W&X,int i,int si,int a0,int b0,string L,string T,V&out,const char*&why){
  St U{si,a0,b0,"","",L,T};if(!TB.start.count(U.key())){why="ending not in my list";return false;}
  for(;;){auto it=TB.tree.find(U.key());if(it==TB.tree.end()){why="state not in tree";return false;}
    if(it->second.kind==4){if(!layout3(X,i,it->second.l,out)){why="layout pieces";return false;}return true;}
    int k=it->second.kind;if(k==0)U.X+=X.w[U.X.size()];if(k==1)U.pre=X.w[i-1-U.pre.size()]+U.pre;if(k==2)U.L+=X.w[i+U.L.size()];if(k==3)U.T=X.w[X.n-1-U.T.size()]+U.T;}}
// one reading. 1 built, 0 no room, -1 problem
static int reading(const W&X,int p,int q,V&out){auto&a=X.a;auto&b=X.b;int n=X.n,B=X.B();const char*why="";
  int is=-1;for(int i=0;i<n;i++)if(B-b[i]>=q+1)is=i;for(int i=0;i<=is;i++)if(X.A()-a[i]<p+1){bad("C1",X.w,p,q);return -1;}
  if(is+1<15){bad("i*",X.w,p,q);return -1;}
  int i,e=0;bool hv=false,g=false;for(i=is;i>=is-6;i--){e=i;while(a[e+1]-a[i]<=p)e++;if(b[e+1]-b[i]>q){hv=true;break;}
    int m=e;while(m>i&&a[m]-a[i]>=p){if(a[m]-a[i]==p&&b[m]-b[i]<=q-1){g=true;break;}m--;}if(g){e=m;break;}}
  if(!hv&&!g){bad("no good or heavy letter",X.w,p,q);return -1;}
  int si=i&1;
  if(hv){cn["heavy"]++;if(!walk(X,i,si,X.A()-a[i]-p,B-b[i]-q,X.w.substr(i,is-i+1),X.w.substr(e-1),out,why)){bad(why,X.w,p,q);return -1;}return 1;}
  string y=X.w.substr(e);int u=X.A()-a[e],v=B-b[e],t=q-(b[e]-b[i]);char x=X.w[0];int ax=on(x,0,0),bx=on(x,0,1),q1=t-bx;
  auto four=[&](int n0,const V&ply,int h){ // M,x,y,N ; ply = places of y, or empty: ask T
    int xs[2]={ax,bx},ys[2]={u,v};int s=(i-1)&1,vv=(e-1)&1;int gg=u+ax-1,d1=xs[s]+ys[s]+n0,d2=h-xs[vv];V M,N,Y=ply;
    if(!labT(X.w.substr(i,e-i),d1,d2,true,M)||!labT(X.w.substr(1,i-1),gg,n0,false,N))return false;
    if(Y.empty()&&!labT(y,h,q1,false,Y))return false;
    Stack S(X);S.put(i,e,M);S.up(i,e);V px=x=='0'?V{0}:x=='1'?V{0,0}:V{0,0,1};S.put(0,1,px);S.up(0,1);S.put(e,n,Y);S.up(e,n);S.put(1,i,N);out=S.pl;return true;};
  if(u+v<=18){string k=y+"|";if(u+v>=11&&TB.piece.count(k+to_string(t))&&TB.piece.count(k+to_string(t-1))){cn["good, y 11..18, four layers"]++;V py=TB.piece[k+to_string(q1)];if(!four(1,py,py[0])){bad("four layers n0=1",X.w,p,q);return -1;}return 1;}
    cn["good, y<=18, tree"]++;if(!walk(X,i,si,u,v-t,"",y,out,why)){bad(why,X.w,p,q);return -1;}return 1;}
  if(p>=v+bx+1&&b[e]-b[i]>=u+ax+1&&b[i]-bx>=u+ax){cn["good, y>=19, room"]++;int h=q1==0?5:q1==2?3:2;if(!four(0,V(),h)){bad("four layers",X.w,p,q);return -1;}return 1;}
  return 0;}
static bool oppose(const string&w,int p,int q,V&out){W X(w);string rw(w.rbegin(),w.rend());W Y(rw);int c,d,e;V r;
  if(cutmet(X,p,q,1,c,d,e)){cn["cut"]++;return buildCut(X,c,d,e,out);}
  if(cutmet(Y,q,p,1,c,d,e)){cn["cut, backwards"]++;if(!buildCut(Y,c,d,e,r))return false;out=revplaces(w,r);return true;}
  int z=reading(X,p,q,out);if(z)return z>0;
  cn["FIRST READING WITHOUT ROOM"]++;z=reading(Y,q,p,r);if(z<=0){if(!z)bad("both without room",w,p,q);return false;}out=revplaces(w,r);return true;}
static bool oneside(const string&w,int p,int q,V&out,Jump&J){ // p<q
  W X(w);int A=X.A();int c;auto cut=[&](int v){for(c=1;c<X.n;c++)if(X.a[c]==v)return true;return false;};
  if(q>=p+2){bool ok=q-p<=5?(cut(p+1)||cut(p+2)):(cut(p+2)||cut(p+3));if(!ok)return false;cn["one side, q>=p+2"]++;return buildCut(X,c,X.a[c]-1-p,q-X.a[c],out);}
  if(cut(p+1)){cn["one side, q=p+1, cut"]++;return buildCut(X,c,0,0,out);}
  string u,v;const JL*l=0;for(;;){auto&n=J.T.at(u+"|"+v);if(n.kind==2){l=&n.l;break;}if(n.kind==0)u+=w[u.size()];else v=w[w.size()-1-v.size()]+v;}
  int k=0;while(X.a[k+1]<=p)k++;if(X.a[k]!=p||X.a[k+1]!=p+2||w[k]!='2'||(k&1)){bad("jump letter",w,p,q);return false;}
  int me=k+l->j,nv=X.n-l->nv;V M1,M2;(void)A;cn["one side, jump"]++;
  if(!labT(w.substr(l->nu,me-l->nu),l->d1,l->d2,true,M1)||!labT(w.substr(me,nv-me),l->e,l->f,false,M2))return false;
  Stack S(X);S.put(l->nu,me,M1);S.up(l->nu,me);S.put(0,l->nu,l->pl);S.put(nv,X.n,l->pl,S.off[l->nu]);S.up(0,l->nu);S.up(nv,X.n);S.put(me,nv,M2);out=S.pl;return true;}
static void test(const string&w,int p,int q,const V&o,bool ok){int n=nodes(w);lo=min<ll>(lo,n);hi=max<ll>(hi,n);if(!ok){bad("not built",w,p,q);return;}if(!right(w,o,p,q))bad("WRONG LABELLING",w,p,q);else cn["ALL RIGHT"]++;}
static void grow(string&w,const string&s){if(irr(w+s))w+=s;else{string u=w+char('0'+rng()%3);if(irr(u))w=u;}}
int main(int c,char**v){string mode=v[1];double sec=atof(v[2]);int seed=atoi(v[3]);C=atoi(v[4]);auto t0=chrono::steady_clock::now();auto run=[&]{return chrono::duration<double>(chrono::steady_clock::now()-t0).count()<sec;};
  set<string> words;
  if(mode=="one"){Jump J;bool r=false;for(int d=2;d<8&&!r;d++)r=J.solve("","",d,C);rng.seed(seed);
    while(run()){string w;int t=4*C+rng()%30;while(nodes(w)<t||w.size()%2==0)grow(w,string(1,'0'+(rng()%3?rng()%3:2)));W X(w);int A=X.A();if(A<2*C+2)continue;
      int p=C+rng()%(A-2*C-1);if(rng()%3==0)p=C;int q=rng()%4?p+1:p+1+rng()%(A-1-C-p);if(q>A-1-C)continue;words.insert(w);V o,z;
      if(rng()&1){bool ok=oneside(w,p,q,o,J);test(w,p,q,o,ok);}else{string rw(w.rbegin(),w.rend());bool ok=oneside(rw,p,q,z,J);if(ok)o=revplaces(w,z);test(w,q,p,o,ok);}}
  }else{TB.make(1,false);if(TB.open){printf("tables open\n");return 1;}rng.seed(seed);t0=chrono::steady_clock::now();
   if(mode=="tree"){ // every layout of my trees, one word each
    vector<string> ks;for(auto&x:TB.tree)if(x.second.kind==4)ks.push_back(x.first);int part=seed%4;
    for(size_t z=part;z<ks.size();z+=4){vector<string> f;string cur;for(char ch:ks[z]+","){if(ch==','){f.push_back(cur);cur="";}else cur+=ch;}int si=atoi(f[0].c_str()),a0=atoi(f[1].c_str()),b0=atoi(f[2].c_str());auto&l=TB.tree[ks[z]].l;
      bool done=false;for(int tr=0;tr<3000&&!done;tr++){string w=f[3];int t=2*C-10+rng()%12;while(nodes(w)<t||((w.size()+f[4].size())&1)!=(size_t)si)grow(w,string(1,'0'+rng()%3));w+=f[4];int i=w.size();w+=f[5];if(!irr(w))continue;int t2=nodes(w)+2*C-8-nodes(f[5])+rng()%12;
        while(nodes(w)<t2||(w.size()+f[6].size())%2)grow(w,string(1,'0'+rng()%3));w+=f[6];if(!irr(w))continue;W X(w);int p=X.A()-X.a[i]-a0,q=X.B()-X.b[i]-b0;if(min({p,q,X.A()-1-p,X.B()-1-q})<C)continue;if(min({p,q,X.A()-1-p,X.B()-1-q})>C+tr/8)continue;
        V o;bool ok=layout3(X,i,l,o);test(w,p,q,o,ok);words.insert(w);done=true;}
      if(!done)cn["no word made"]++;}
   }else while(run()){string w;int t=4*C+2+rng()%30;int m=mode=="steep"?1:rng()%5;
      if(m==1)w="101010";
      while(nodes(w)<t||w.size()%2){bool lowh=nodes(w)<t/2;int z=rng()%12;string s(1,'0'+rng()%3);if(m==1&&z<10)s=lowh?"10":"01";if(m==2&&z<9)s=lowh?"01":"10";if(m==3&&z<8)s=z&1?"20":"02";if(m==4&&z<8)s=lowh?"1010":"0101";grow(w,s);}
      if(mode=="steep"){if(w.size()%2||w.substr(w.size()-6)!="010101"){while(w.size()%2)grow(w,"1");if(!irr(w+"010101"))continue;w+="010101";}}
      W X(w);string rw(w.rbegin(),w.rend());W Y(rw);int A=X.A(),B=X.B();if(A<2*C+1||B<2*C+1)continue;
      vector<array<int,2>> P;for(int p=C;p<=A-1-C;p++)for(int q=C;q<=B-1-C;q++)if(min({p,q,A-1-p,B-1-q})==C||rng()%8==0)P.push_back({p,q});
      shuffle(P.begin(),P.end(),rng);int got=0;
      for(auto&x:P){int p=x[0],q=x[1];bool fl=2*(p+q)<A+B-2;int p1=fl?A-1-p:p,q1=fl?B-1-q:q;int a,b,d;bool ct=cutmet(X,p1,q1,1,a,b,d)||cutmet(Y,q1,p1,1,a,b,d);if(ct&&rng()%50)continue;
        if(mode=="steep"&&!ct){ // look for a first reading without room
          auto&aa=X.a;auto&bb=X.b;int is=0;for(int i=0;i<X.n;i++)if(B-bb[i]>=q1+1)is=i;bool nr=false;for(int i=is;i>=is-6;i--){int e=i;while(aa[e+1]-aa[i]<=p1)e++;if(bb[e+1]-bb[i]>q1)break;int g=-1;for(int k=e;k>i;k--)if(aa[k]-aa[i]==p1&&bb[k]-bb[i]<=q1-1){g=k;break;}if(g<0)continue;
            int u=A-aa[g],vv=B-bb[g],ax=on(w[0],0,0),bx=on(w[0],0,1);nr=u+vv>=19&&!(p1>=vv+bx+1&&bb[g]-bb[i]>=u+ax+1&&bb[i]-bx>=u+ax);break;}
          if(!nr&&rng()%20)continue;}
        V o;bool ok=oppose(w,p1,q1,o);if(ok&&fl){int k=0;for(int i=0;i<X.n;i++)for(int j=0;j<=w[i]-'0';j++){o[k]=(((i+j)&1)?B:A)-1-o[k];k++;}}test(w,p,q,o,ok);words.insert(w);if(min({p,q,A-1-p,B-1-q})==C)cn["at distance exactly C"]++;if(++got>=4)break;}}
  }
  printf("%s C=%d seed %d: %zu words of %lld to %lld nodes;",mode.c_str(),C,seed,words.size(),lo,hi);for(auto&x:cn)printf(" [%s %lld]",x.first.c_str(),x.second);printf(" PROBLEMS %lld\n",wrong);}
