// brute LEN : every irregular word with up to LEN letters (last letter on side 1), every (p,q), no size condition except those used by the lemma:
//   C1 holds for ends of the word (needed: windows exist), i* >= 7.  Tests Lemma 2, A, E and the two forms of "last letters to enter".
// brute r SEC SEED C : random long words at distance C: also Lemma R, the bounds of section 6, "not both without room", endings are counted elsewhere
#include "lib.hpp"
#include <chrono>
typedef long long ll;
struct R{bool stop=false,heavy=false,room=true;int k,e1,i,is,uy,vy;};
static ll nread=0,nA=0,nE=0,nR=0,nheavy=0,nshort=0,nnoroom=0,kmax=0,nboth=0,bad=0,e1m=0;
static ll kc[5];
static void fail(const char*m,const string&w,int p,int q){if(bad++<10)printf("FAIL %s %s p=%d q=%d\n",m,w.c_str(),p,q);}
// prefix counts
struct W{string w;int n;V a,b;W(const string&s):w(s),n(s.size()),a(n+1),b(n+1){for(int i=0;i<n;i++){a[i+1]=a[i]+on(w[i],i&1,0);b[i+1]=b[i]+on(w[i],i&1,1);}}};
// returns false if preconditions fail
static bool reading(const W&X,int p,int q,int C,R&r){const string&w=X.w;int n=X.n;auto&a=X.a;auto&b=X.b;int A=a[n],B=b[n];
  if(B<q+1)return false;
  int is=-1;for(int i=0;i<n;i++)if(B-b[i]>=q+1)is=i;
  for(int i=0;i<=is;i++)if(A-a[i]<p+1)return false; // C1 violated
  if(is<6)return false; nread++;
  if(C&&is+1<16)fail("i*>=16",w,p,q);
  auto end=[&](int i){int e=i;while(a[e+1]-a[i]<=p)e++;return e;}; // last letter index of window
  auto good=[&](int i){for(int e=i+1;e<=n;e++)if(a[e]-a[i]==p&&b[e]-b[i]<=q-1)return e;return -1;};
  int i;bool hv=false;for(i=is;i>=is-6;i--){int e=end(i);if(b[e+1]-b[i]>q){hv=true;break;}if(good(i)>=0)break;}
  if(i<is-6){fail("Lemma2",w,p,q);return false;}
  r.i=i;r.is=is;r.heavy=hv;int k=0;
  for(int j=i+1;j<is;j++){nA++;if(j&1?w[j]!='0':w[j]!='2')fail("A shape",w,p,q);if(!(j&1))k++;}
  int e1=B-b[i]-q,bL=b[is+1]-b[i];if(e1<1||e1>bL||bL>3+2*k||k>3)fail("A bound",w,p,q);
  r.k=k;r.e1=e1;kc[k]++;
  bool only02=true;string ent;
  for(int j=i+1;j<is;j++){int e=end(j),f=end(j+1);string g=w.substr(e+1,f-e);nE++;
    if(j&1){if(!g.empty())fail("E nothing",w,p,q);}
    else if(g=="02"){}
    else if((g=="10"||g=="20")&&j+1==is&&b[f+1]-b[is]==q)only02=false;
    else fail("E enter",w,p,q);}
  if(hv){nheavy++;int e=end(i);int db=b[e+1]-b[i]-q;if(db>2||B-b[e+1]>8)fail("heavy",w,p,q);return true;}
  int e=good(i);int we=end(i);if(we+1-e<1||we+1-e>2)fail("M=window-1or2",w,p,q);
  int u=A-a[e],v=B-b[e];r.uy=u;r.vy=v;
  int t=q-(b[e]-b[i]);if(t<1||t>v-1)fail("t range",w,p,q);
  if(!C)return true;
  if(u+v<19){nshort++;return true;}
  int ax=on(w[0],0,0),bx=on(w[0],0,1),bN=b[i]-bx,bM=b[e]-b[i];
  if(a[i]-ax+bN<20||p+bM<20||q-bM-bx<0||(q-bM-bx==0&&bx==0))fail("cond 1,2",w,p,q);
  bool room=p>=v+bx+1&&bM>=u+ax+1&&bN>=u+ax;r.room=room;
  if(!room){nnoroom++;if(!(p<=v+1||bM<=u+2||b[i]<=u+2))fail("ABD",w,p,q);
    if(!only02||k>2){fail("R",w,p,q);}nR++;e1m=max(e1m,(ll)e1);}
  return true;}
static bool cutmet(const W&X,int p,int q){for(int c=1;c<X.n;c++){int d=X.a[c]-1-p,e=q-X.b[c];if(d<0||e<0)continue;if((d==0&&e>=5)||(e==0&&d>=5))continue;
    if(X.a[c]+X.b[c]>=20&&X.a[X.n]+X.b[X.n]-X.a[c]-X.b[c]>=20)return true;}return false;}
int main(int c,char**v){
  if(string(v[1])!="r"){int Lm=atoi(v[1]),P0=c>2?atoi(v[2]):0;vector<string> st;ll nw=0;
    function<void(string&)> go=[&](string&w){if(w.size()>=7&&w.size()%2==0){nw++;W X(w);for(int p=P0;p<X.a[X.n];p++)for(int q=1;q<X.b[X.n];q++){R r;reading(X,p,q,0,r);}}
      if((int)w.size()==Lm)return;for(char ch='0';ch<'3';ch++){w+=ch;if(irr(w))go(w);w.pop_back();}};
    string w;go(w);printf("words %lld readings %lld heavy %lld k=0..3: %lld %lld %lld %lld, letters between %lld, FAILS %lld\n",nw,nread,nheavy,kc[0],kc[1],kc[2],kc[3],nA,bad);return 0;}
  double sec=atof(v[2]);rng.seed(atoi(v[3]));int C=atoi(v[4]);auto t0=chrono::steady_clock::now();ll nw=0,pairs=0;
  while(chrono::duration<double>(chrono::steady_clock::now()-t0).count()<sec){
    // random irregular word; blocks favour steep stretches
    string w;int target=4*C+4+rng()%(C+20);int mode=rng()%5;
    while(nodes(w)<target||w.size()%2){int z=rng()%12;string add;int nd=nodes(w);bool lo=nd<target/2;
      if(mode==1&&z<10)add=lo?"10":"01";else if(mode==2&&z<9)add=lo?"01":"10";else if(mode==3&&z<8)add=z&1?"20":"02";else if(mode==4&&z<9)add=lo?"1010":"0101";else add=string(1,'0'+rng()%3);
      if(irr(w+add))w+=add;else{string u=w+char('0'+rng()%3);if(irr(u))w=u;}}
    W X(w);string rw(w.rbegin(),w.rend());W Y(rw);int A=X.a[X.n],B=X.b[X.n];if(A<2*C+1||B<2*C+1)continue;nw++;
    for(int p=C;p<=A-1-C;p++)for(int q=C;q<=B-1-C;q++){if(2*(p+q)<A+B-2)continue;if(cutmet(X,p,q)||cutmet(Y,q,p))continue;pairs++;
      R r,s;if(!reading(X,p,q,C,r))fail("C1",w,p,q);if(!reading(Y,q,p,C,s))fail("C1",w,p,q);
      if(!r.room&&!s.room){nboth++;fail("both without room",w,p,q);}}}
  printf("C=%d words %lld pairs left by cuts %lld readings %lld: heavy %lld, y<=18 nodes %lld, no room %lld (max e1 %lld), both without room %lld, k=0..3: %lld %lld %lld %lld, FAILS %lld\n",C,nw,pairs,nread,nheavy,nshort,nnoroom,e1m,nboth,kc[0],kc[1],kc[2],kc[3],bad);}
