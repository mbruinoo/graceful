// Statement N, the hand step (from 95 nodes) followed literally. rnd n0 n1 N [carry] | all n0 n1 k | pure n0 n1 (every pair by search alone) | odd (0 1^k at odd places, complete search)
#include "../sum_A/word.h"
static int mu(int n){return 8*n/25-3;}
static bool z1(const string&w){return w[0]=='0'&&w.size()>1&&w.find('0',1)==string::npos;}
static ll fails=0,joined=0,wrong=0,unl=0;static map<string,ll>BR;static int minCnt=99;
struct C{string x,y;int S[2],R[2],P,U,e,T,xn,yn;};
static C cut(const string&w,int k,int q){C c;c.x=w.substr(0,k);c.y=w.substr(k);sides(c.x,c.S[0],c.S[1]);sides(c.y,c.R[0],c.R[1]);int g=(w.size()-1)&1;c.P=c.S[(k-1)&1];c.U=c.R[0];c.T=c.R[(c.y.size()-1)&1];c.e=q-c.S[g];c.xn=c.S[0]+c.S[1];c.yn=c.R[0]+c.R[1];return c;}
static bool xN(const C&c,int d){return c.xn>=18&&d>=0&&d<c.P&&(!z1(c.x)||(c.P-1-d)%2==0);}
static int free1(Search&s,int L,int a,int b){for(int t=0;t<300;t++){s.clear();s.cut=false;s.rnd=t>0;s.rng.seed(t+1);s.left=t<100?1500:20000;if(a>=0&&!s.put(0,a))return 0;if(b>=0&&!s.put(L-1,b))return 0;if(s.go())return s.check()?1:-2;if(!s.cut)return 0;}return -1;}
static bool join(const string&w,int q,const C&c,int d){Search X,Y,W;X.init(c.x);Y.init(c.y);W.init(w);int k=c.x.size(),L=w.size();if(free1(X,k,-1,c.P-1-d)!=1||free1(Y,L-k,d,c.e)!=1)return false;
  W.pl.assign(W.n,-1);int a=k,b=L-k,id=L;for(int i=0;i<L;i++){int s=i&1;W.pl[i]=i<k?X.pl[i]:Y.pl[i-k]+c.S[s];if(w[i]=='1')W.pl[id++]=i<k?X.pl[a++]:Y.pl[b++]+c.S[1-s];}
  bool g=W.check()&&W.pl[L-1]==q;
  #pragma omp atomic
  joined++;
  if(!g){
  #pragma omp atomic
  wrong++;}return true;}
static void bad(const char*m,const string&w,int q){
  #pragma omp critical
  if(fails++<10)printf("FAIL %s %s q=%d\n",m,w.c_str(),q);}
static void one(const string&w,int q,bool carry,map<string,ll>&loc){int L=w.size(),g=(L-1)&1,A,B;sides(w,A,B);int G=g?B:A;if(q<G-1-q)q=G-1-q; // inside out
  if(z1(w)&&q%2){bad("inside out changes the parity",w,q);return;}
  int k=0;for(int j=g+1;j<L;j+=2)if(cut(w,j,q).S[g]<=q)k=j;if(!k){bad("no main cut",w,q);return;}C c=cut(w,k,q);if(c.e<0||c.e>1||(c.e==1&&c.y[0]!='1')){bad("main cut",w,q);return;}
  auto t3=[&](const C&c){size_t l=c.y.size();return l>2&&c.e==0&&c.y.substr(l-2)=="00"&&c.y.find('0')==l-2&&z1(c.x);};auto t2=[&](const C&c){return (c.e&1)&&z1(c.y);};
  bool tail=c.yn<26;const char*br="1:main";
  if(!tail){if(t2(c)){bad("T2",w,q);return;}if(t3(c)){c=cut(w,k-1,q);br="1:T3";}
    int m=mu(c.yn),cnt=min(c.P-1,c.U-2)-m+1;
    #pragma omp critical
    minCnt=min(minCnt,cnt);
    if(cnt<2||c.e<0||c.e>1||c.yn<24){bad("count",w,q);return;}loc[br]++;
    for(int d=m;d<=m+1;d++)if(allowed(c.y,d,c.e)&&xN(c,d)){if(carry&&!join(w,q,c,d)){
        #pragma omp atomic
        unl++;}return;}
    bad("parity",w,q);return;}
  int j=0;for(int i=1;i<L;i++)if(nodes(w.substr(i))>=25)j=i;c=cut(w,j,q);if(2*c.P<c.xn){j--;c=cut(w,j,q);}br="2:main";
  if(t2(c)){c=cut(w,j-2,q);br="2:T2";}else if(t3(c)){c=cut(w,j-2,q);br="2:T3";}
  loc[br]++;if(c.e<0||c.e>=c.T||c.yn<25||c.yn>32||2*c.P<c.xn-1){bad("tail sizes",w,q);return;}if(c.yn>=30)for(size_t i=5;i+2<=c.y.size();i++)if(c.y[i-1]!='1'){bad("tail shape",w,q);return;}
  for(int pi=0;pi<2;pi++){int d0=pi?1:2;if(!allowed(c.y,d0,c.e))continue;bool a=true;for(int d=d0;d<=6;d+=2)a&=xN(c,d);if(!a)continue;if(carry){bool o=false;for(int d=d0;d<=6&&!o;d+=2)if(!((c.y.size()&1)&&d==c.e))o=join(w,q,c,d);if(!o){
        #pragma omp atomic
        unl++;}}return;}
  bad("tail parity",w,q);}
int main(int ac,char**v){string m=v[1];if(m=="odd"){for(int k=2;k<=9;k++){string w="0"+string(k,'1');Search s;s.init(w);int A,B;sides(w,A,B);int G=(k&1)?B:A;printf("0 1^%d:",k);for(int q=0;q<G;q++){s.clear();s.cut=false;s.left=400000000;s.put(k,q);bool r=s.go();printf(" %d%s",q,r?"yes":s.cut?"?":"no");}puts("");}return 0;}
  int n0=atoi(v[2]),n1=atoi(v[3]);ll K=ac>4?atoll(v[4]):0;bool carry=ac>5;vector<string>W;
  if(m=="pure"){for(int n=n0;n<=n1;n++){W.clear();string w;function<void(int)>g=[&](int r){if(!r){W.push_back(w);return;}int L=w.size();if(r>=2){w+='1';g(r-2);w.pop_back();}if(!(L>1&&w[L-1]=='0'&&w[L-2]=='0')){w+='0';g(r-1);w.pop_back();}};g(n);ll a=0,b=0;
    #pragma omp parallel for schedule(dynamic,8) reduction(+:a,b)
    for(size_t i=0;i<W.size();i++){int A,B;sides(W[i],A,B);int L=W[i].size(),G=((L-1)&1)?B:A;Search s;s.init(W[i]);for(int q=0;q<G;q++){if(z1(W[i])&&q%2)continue;free1(s,L,-1,q)==1&&s.pl[L-1]==q?a++:b++;}}
    printf("pure search n=%d words=%zu pairs met=%lld not met=%lld\n",n,W.size(),a,b);}return 0;}
  if(m=="all")for(int n=n0;n<=n1;n++)for(int e=0;e<4;e++)for(int b=0;b<=K;b++){int r=n-b-(e&1?2:1)-(e&2?2:1);if(r<0||r%2)continue;int in=r/2+b;string base(in,'1');function<void(int,int)>f=[&](int k,int s){if(k==b){string w=string(1,e&1?'1':'0')+base+(e&2?'1':'0');if(no000(w))W.push_back(w);return;}for(int i=s;i<in;i++){base[i]='0';f(k+1,i+1);base[i]='1';}};f(0,0);}
  ll N=m=="all"?W.size():K,D=0;
  #pragma omp parallel reduction(+:D)
  {map<string,ll>loc;
   #pragma omp for schedule(dynamic,16)
   for(ll i=0;i<N;i++){string u;mt19937 g(i*19+n0);if(m=="all")u=W[i];else{int n=n0+i%(n1-n0+1),kind=i/5%4,c1=g()%n,s0=g()%2,seg=0;double a=(g()%95)/100.;bool lf=g()%2;
      for(;;){u.clear();int r=n;while(r>0){int s=u.size();bool o;if(kind==0)o=g()%1000<a*1000;else if(kind==1)o=((s&1)==((n-r<c1)^s0))!=(g()%60==0);else if(kind==2){if(seg--<=0){lf=!lf;seg=lf?10+g()%60:2+g()%25;}o=g()%100<(lf?1u:55u);}else o=(r<4&&g()%2)||s==0||g()%400==0;
        if(r==1)o=true;if(o&&s>1&&u[s-1]=='0'&&u[s-2]=='0')o=false;u+=o?'0':'1';r-=o?1:2;}if(!r)break;}}
     int A,B;sides(u,A,B);int G=((u.size()-1)&1)?B:A;for(int q=0;q<G;q++){if(z1(u)&&q%2)continue;if(carry&&g()%8)continue;D++;one(u,q,carry,loc);}}
   #pragma omp critical
   for(auto&k:loc)BR[k.first]+=k.second;}
  printf("%s %d..%d: words %lld pairs %lld failures %lld least number of d %d",m.c_str(),n0,n1,N,D,fails,minCnt);if(carry)printf(" | joined %lld wrong %lld not labelled %lld",joined,wrong,unl);puts("");for(auto&k:BR)printf("  %s %lld",k.first.c_str(),k.second);puts("");}
