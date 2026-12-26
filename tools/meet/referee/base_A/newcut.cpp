// aprime_24dec.md section 5 followed literally (main cut, T1, F, T3; Case 2 with the short end piece). Own code.
// Every piece is tested: kinds A, C, Z, E with the formula thresholds, parity rule, and for short ends the Tail Lemma's hypotheses.
// all n0 n1 k: every word with at most k bare inner steps, every demand. rnd n0 n1 N: random words.  carry: also label both pieces and join (n <= 100).
#include "../sum_A/word.h"
static int mu(int n){return 8*n/25-3;}
static bool comb(const string&w){return w.find('0')==string::npos;}
static bool isZ(const string&w){return w[0]=='0'&&w.size()>1&&w.find('0',1)==string::npos;}
static bool isE(const string&w){size_t L=w.size();return L>2&&w[L-2]=='0'&&w[L-1]=='1'&&w.find('0')==L-2;}
static bool kinds(const string&w,int p,int q){int A,B;sides(w,A,B);int n=A+B,T=((w.size()-1)&1)?B:A;if(n<24||p<0||p>=A||q<0||q>=T)return false;
  if(p<=1&&q>=mu(n))return true;if(comb(w)&&p<=2&&q>=mu(n)-1)return true;if(isZ(w)&&p<=1&&q>=mu(n)-1)return true;return isE(w)&&p==2&&q>=mu(n);}
static string rev(string s){reverse(s.begin(),s.end());return s;}
struct C{string x,y;int g,P,Gx,xn,yn;};
static C cutAt(const string&w,int k){C c;c.x=w.substr(0,k);c.y=w.substr(k);int S[2],R[2];sides(c.x,S[0],S[1]);sides(c.y,R[0],R[1]);c.g=(w.size()-1)&1;c.P=S[(k-1)&1];c.Gx=S[c.g];c.xn=S[0]+S[1];c.yn=R[0]+R[1];return c;}
static bool T1(const C&c,int p){return p==1&&c.x.size()>1&&c.x.back()=='0'&&c.x.find('0')==c.x.size()-1;}
static bool T2(const C&c,int e){return (e&1)&&isZ(c.y);}
static bool picks(const string&x,int p){if(x.back()=='0')return false;size_t f=x.find('1');return x.find('0',f)==string::npos&&(f<=1||p==0);}
static bool T3(const C&c,int p,int e){size_t L=c.y.size();return e==0&&L>2&&c.y.substr(L-2)=="00"&&c.y.find('0')==L-2&&picks(c.x,p);}
static map<string,ll> BR;static ll fails=0,joined=0,wrong=0,unl=0;static bool CARRY=false;
static void bad(const char*m,const string&w,int p,int q,const C&c,int e){
  #pragma omp critical
  {if(fails++<12)printf("FAIL %s: %s p=%d q=%d cut %s|%s e=%d\n",m,w.c_str(),p,q,c.x.c_str(),c.y.c_str(),e);}}
static void join(const string&w,int p,int q,const C&c,int d,int e){Search X,Y,W;X.init(c.x);Y.init(c.y);W.init(w);int k=c.x.size(),L=w.size();
  if(X.solve(k,p,c.P-1-d,3000)!=1||Y.solve(L-k,d,e,3000)!=1){
    #pragma omp atomic
    unl++;return;}
  int S[2];sides(c.x,S[0],S[1]);W.pl.assign(W.n,-1);int a=k,b=L-k,id=L;for(int i=0;i<L;i++){int s=i&1;W.pl[i]=i<k?X.pl[i]:Y.pl[i-k]+S[s];if(w[i]=='1')W.pl[id++]=i<k?X.pl[a++]:Y.pl[b++]+S[1-s];}
  bool g=W.check()&&W.pl[0]==p&&W.pl[L-1]==q;
  #pragma omp atomic
  joined++;
  if(!g){
  #pragma omp atomic
  wrong++;}}
// final cut: d from the two lowest (Case 1) or from 1..6 of a parity (Case 2)
static void finish(const string&w,int p,int q,int k,bool tail,const char*br,map<string,ll>&loc){C c=cutAt(w,k);int e=q-c.Gx;loc[br]++;
  int R[2];sides(c.y,R[0],R[1]);int T=R[(c.y.size()-1)&1],U=R[0];if(e<0||e>=T){bad("place of last step",w,p,q,c,e);return;}
  if(!tail){int ty=comb(c.y)&&e<=2?mu(c.yn)-1:mu(c.yn);// lowest threshold the text gives y: C only when w is C or Z
    if(!(comb(w)||isZ(w)))ty=mu(c.yn);int got=-1;
    for(int d=ty;d<=ty+1;d++){if(d<1||d>U-2||!kinds(c.x,p,c.P-1-d)||!kinds(rev(c.y),e,d)){bad("range",w,p,q,c,e);return;}if(allowed(c.x,p,c.P-1-d)&&allowed(c.y,d,e))got=d;}
    if(got<0){bad("parity",w,p,q,c,e);return;}if(CARRY)join(w,p,q,c,got,e);
  }else{if(c.yn<25||c.yn>32){bad("size of y",w,p,q,c,e);return;}if(c.yn>=30)for(size_t i=5;i+2<=c.y.size();i++)if(c.y[i-1]!='1'){bad("shape of y",w,p,q,c,e);return;}
    if(2*c.P<c.xn-1){bad("side of z",w,p,q,c,e);return;}
    bool any=false;for(int pi=0;pi<2&&!any;pi++){int d0=pi?1:2;if(!allowed(c.y,d0,e))continue;bool all=true;for(int d=d0;d<=6;d+=2){if(!kinds(c.x,p,c.P-1-d)){bad("room in x",w,p,q,c,e);return;}all&=allowed(c.x,p,c.P-1-d);}if(all){any=true;if(CARRY)for(int d=d0;d<=6;d+=2){Search Y;Y.init(c.y);if(((c.y.size()&1)&&d==e)||Y.solve(c.y.size(),d,e,2000)!=1)continue;join(w,p,q,c,d,e);break;}}}
    if(!any)bad("parity tail",w,p,q,c,e);}}
static void one(const string&w,int p,int q,map<string,ll>&loc){int L=w.size(),g=(L-1)&1;int k=0;for(int j=g+1;j<L;j+=2)if(cutAt(w,j).Gx<=q)k=j;C c=cutAt(w,k);int e=q-c.Gx;
  if(k==0||e<0||e>1||(e==1&&c.y[0]!='1')){bad("main cut",w,p,q,c,e);return;}
  if(c.yn>=26){if(T2(c,e)){bad("T2 at main cut",w,p,q,c,e);return;}
    if(T1(c,p)){if(e==1){finish(w,p,q,k+1,false,"1:T1 c=1",loc);return;}C b=cutAt(w,k-1);if(T2(b,q-b.Gx)){finish(w,p,q,k-2,false,"1:F",loc);return;}finish(w,p,q,k-1,false,"1:T1 c=0",loc);return;}
    if(T3(c,p,e)){finish(w,p,q,k-1,false,"1:T3",loc);return;}finish(w,p,q,k,false,"1:main",loc);return;}
  int m=0;for(int j=1;j<L;j++)if(nodes(w.substr(j))>=25)m=j;c=cutAt(w,m);if(2*c.P<c.xn){m--;c=cutAt(w,m);}e=q-c.Gx;
  if(T1(c,p)){C b=cutAt(w,m-1);if(T2(b,q-b.Gx)){finish(w,p,q,m-2,true,"2:T1,T2",loc);return;}finish(w,p,q,m-1,true,"2:T1",loc);return;}
  if(T2(c,e)){C b=cutAt(w,m-2);if(T1(b,p)){finish(w,p,q,m-1,true,"2:T2,T1",loc);return;}finish(w,p,q,m-2,true,"2:T2",loc);return;}
  if(T3(c,p,e)){finish(w,p,q,m-2,true,"2:T3",loc);return;}finish(w,p,q,m,true,"2:main",loc);}
static ll word(const string&w,mt19937*g,map<string,ll>&loc){int A,B;sides(w,A,B);int n=A+B,T=((w.size()-1)&1)?B:A;ll d=0;
  for(int p=0;p<3;p++){int lo=p<2?((comb(w)||isZ(w))?mu(n)-1:mu(n)):comb(w)?mu(n)-1:isE(w)?mu(n):1<<20;for(int q=lo;q<T;q++){if(g&&q>lo+2&&q<T-3&&(*g)()%(T/4+1))continue;if(!allowed(w,p,q))continue;d++;one(w,p,q,loc);}}return d;}
int main(int c,char**v){string m=v[1];int n0=atoi(v[2]),n1=atoi(v[3]);ll K=atoll(v[4]);CARRY=c>5;ll D=0,NW=0;vector<string>W;
  if(m=="all")for(int n=n0;n<=n1;n++)for(int e=0;e<4;e++)for(int b=0;b<=K;b++){int r=n-b-(e&1?2:1)-(e&2?2:1);if(r<0||r%2)continue;int in=r/2+b;string base(in,'1');function<void(int,int)>f=[&](int k,int s){if(k==b){string w=string(1,e&1?'1':'0')+base+(e&2?'1':'0');if(no000(w))W.push_back(w);return;}for(int i=s;i<in;i++){base[i]='0';f(k+1,i+1);base[i]='1';}};f(0,0);}
  ll N=m=="all"?W.size():K;
  #pragma omp parallel reduction(+:D,NW)
  {map<string,ll>loc;
   #pragma omp for schedule(dynamic,16)
   for(ll i=0;i<N;i++){if(m=="all"){D+=word(W[i],nullptr,loc);NW++;continue;}
    mt19937 g(i*17+n0);int n=n0+i%(n1-n0+1);string u;int kind=i/7%4;int c1=g()%n,s0=g()%2;double a=(g()%95)/100.;int seg=0;bool lf=g()%2;
    for(;;){u.clear();int r=n;while(r>0){int s=u.size();bool o;if(kind==0)o=g()%1000<a*1000;else if(kind==1)o=((s&1)==((n-r<c1)^s0))!=(g()%40==0);else if(kind==2){if(seg--<=0){lf=!lf;seg=lf?10+g()%60:2+g()%25;}o=g()%100<(lf?1u:55u);}else o=g()%200==0||(r<30&&g()%8==0)||(s<2&&g()%2);
      if(r==1)o=true;if(o&&s>1&&u[s-1]=='0'&&u[s-2]=='0')o=false;u+=o?'0':'1';r-=o?1:2;}if(!r)break;}
    D+=word(u,&g,loc);NW++;}
   #pragma omp critical
   for(auto&k:loc)BR[k.first]+=k.second;}
  printf("%s %d..%d: words %lld demands %lld failures %lld",m.c_str(),n0,n1,NW,D,fails);if(CARRY)printf(" | joined %lld wrong %lld not labelled within the limit %lld",joined,wrong,unl);puts("");for(auto&k:BR)printf("  %s %lld",k.first.c_str(),k.second);puts("");}
