// The cut of SUM.md section 3, literally. For every allowed demand (p in {0,1}, lambda <= q <= G-1):
// 1 sizes and places land as the Lemma says; 2 for some offered d both smaller demands are allowed by the mod 2 rule;
// 3 if not: which of T1..T3 as worded explains it; does any single cut with two demands of the form A help?
#include "word.h"
#include <omp.h>
struct R{ll dem=0,exc=0,c1=0,c2=0,arith=0,par=0,resc=0;map<string,ll> why,lost;ll minv=1e9;map<string,string> ex;};
static bool small(int a,int b,int A,int B,int n){int l=lam(n);return (a<=1&&b>=l)||(b<=1&&a>=l)||(A-1-a<=1&&B-1-b>=l)||(B-1-b<=1&&A-1-a>=l);}
static string shape(const string&w,int p,int q){string s;char b=0;int k=0;for(char c:w+"$"){if(c==b)k++;else{if(b)s+=string(1,b)+(k>1?"^"+to_string(k):"")+" ";b=c;k=1;}}return s+"p="+to_string(p)+" q="+to_string(q)+" n="+to_string(nodes(w));}
struct Pc{int n,S[2];};
static Pc pc(const string&w){int A,B;sides(w,A,B);return{A+B,{A,B}};}
static void one(const string&w,R&r,bool full){
  int L=w.size(),n=nodes(w),A,B;sides(w,A,B);int gs=(L-1)&1,G=gs?B:A;
  vector<Pc> X(L),Y(L); // cut after step c (0-based): x = [0..c]
  for(int c=0;c<L-1;c++){X[c]=pc(w.substr(0,c+1));Y[c]=pc(w.substr(c+1));}
  int l=lam(n);
  // which q to test: all, or ends plus some
  vector<int> Q;if(full)for(int q=l;q<G;q++)Q.push_back(q);else{set<int>s{l,l+1,G-1,G-2,G-3,(l+G)/2};static thread_local mt19937 g(7);for(int i=0;i<3;i++)s.insert(l+g()%(G-l));for(int q:s)if(q>=l&&q<G)Q.push_back(q);}
  for(int p=0;p<2;p++)for(int q:Q){
    if(!allowed(w,p,q)){r.exc++;continue;}r.dem++;
    // y's sides: step c+1 is its first step, on side 0 of y. last is on side (L-2-c)&1 of y
    bool ok=false,ar=false;string why;int nc=0;
    auto trial=[&](int c,int lo,int hi,bool c1){ // d from lo to hi
      nc++;const Pc&x=X[c],&y=Y[c];string xs=w.substr(0,c+1),ys=w.substr(c+1);
      int gx=(gs==0)?x.S[0]:x.S[1];int e=q-gx;int P=x.S[c&1];int U=y.S[0],T=y.S[(L-2-c)&1];
      int cnt=0;bool land=x.n>=24&&y.n>=24&&e>=0&&e<T&&x.n<n&&y.n<n;
      for(int d=lo;d<=hi;d++){int z=P-1-d;
        bool good=land&&d>=0&&d<U&&z>=0&&z>=lam(x.n)&&(c1?(e<=1&&d>=lam(y.n)):(d<=1&&e>=lam(y.n)));
        if(good){cnt++;bool ax=allowed(xs,p,z),ay=allowed(ys,d,e);if(ax&&ay)ok=true;
          if(!ax)why+='x';if(!ay)why+='y';why+=',';}}
      if(cnt<2)ar=true;r.minv=min(r.minv,(ll)cnt);
      // causes as worded
      auto in0=[&](const string&s){for(size_t i=1;i+1<s.size();i++)if(s[i]=='0')return true;return false;};
      if(xs[0]=='1'&&xs.back()=='0'&&!in0(xs)&&p==1)why+=" T1";
      if(ys[0]=='0'&&ys.back()=='1'&&!in0(ys)&&(e&1))why+=e==1?" T2":" T2far";
      if(!c1&&(ys.substr(0,2)=="00"||xs.substr(xs.size()-2)=="00"))why+=" runAtCut";
      if(ys.size()>2&&ys.substr(ys.size()-2)=="00"&&(e==0||e==T-1))why+=" T3";
      if(xs.substr(0,2)=="00"&&p==0)why+=" T3left";
    };
    bool case2=false,case1=false;
    for(int c=gs;c<L-1;c+=2){int gx=X[c].S[gs];if(gx!=q&&gx!=q-1)continue;
      if(Y[c].n>=24){case1=true;int lo=lam(Y[c].n),hi=gx-1-lam(X[c].n);hi=min(hi,lo+1);trial(c,lo,hi,true);} else case2=true;}
    if(case2){ if(!case1){} for(int c=0;c<L-1;c++)if(Y[c].n==58||Y[c].n==59)trial(c,0,1,false);}
    if(case1)r.c1++;else if(case2)r.c2++;
    if(!nc||ar){r.arith++;r.ex["arith"]=shape(w,p,q);}
    if(ok)continue;
    r.par++;
    // reduce the cause to a set
    string key;for(string t:{" T1"," T2far"," T3left"," runAtCut"," T3"}){size_t i=why.find(t);if(i!=string::npos&&!(t==" T3"&&why.find(" T3 ")==string::npos&&why.substr(max(0,(int)why.size()-3))!=" T3"))key+=t;}
    for(size_t i=0;(i=why.find(" T2",i))!=string::npos;i++)if(why.compare(i,6," T2far")){key+=" T2";break;}
    if(key.empty())key=" none";
    // rescue: any cut, both demands of the form A
    bool re=false;bool near=getenv("NEAR");set<int> nb;if(near){for(int c=0;c<L-1;c++){if(case1&&(c&1)==gs&&Y[c].n>=24&&(X[c].S[gs]==q||X[c].S[gs]==q-1))for(int j:{-1,1,2})nb.insert(c+j);if(Y[c].n<=59&&Y[c].n>=54)nb.insert(c);}}
    for(int c=0;c<L-1&&!re;c++){if(near&&!nb.count(c))continue;const Pc&x=X[c],&y=Y[c];if(x.n<24||y.n<24)continue;int gx=x.S[gs],e=q-gx;int T=y.S[(L-2-c)&1],U=y.S[0],P=x.S[c&1],F=x.S[0];if(e<0||e>=T)continue;
      for(int d=0;d<U&&d<P&&!re;d++){int sx=0;if(near){string xs=w.substr(0,c+1);size_t f=xs.find('1');if(f<=2&&xs.find('0',f)==string::npos)sx=24;} // family words: lambda-1
        auto sm=[&](int a,int b,int A,int B,int n,bool fam){return small(a,b,A,B,n)||(fam&&a<=1&&b>=lam(n)-1);};
        if(near&&d>1&&(d<lam(y.n)||e>1))continue;
        if(!sm(p,P-1-d,F,P,x.n,sx)||!small(d,e,U,T,y.n))continue;if((c==0&&p!=P-1-d))continue;if(allowed(w.substr(0,c+1),p,P-1-d)&&allowed(w.substr(c+1),d,e))re=true;}}
    r.why[key]++;string s=shape(w,p,q);if(!r.ex.count(key)||s.size()<r.ex[key].size())r.ex[key]=s;
    if(re)r.resc++;else{r.lost[key]++;string k2="LOST"+key;if(!r.ex.count(k2)||s.size()<r.ex[k2].size())r.ex[k2]=s;
      if(getenv("LIST"))
      #pragma omp critical
      printf("%s %d %d\n",w.c_str(),p,q);}
  }}
static void merge(R&a,const R&b){a.dem+=b.dem;a.exc+=b.exc;a.c1+=b.c1;a.c2+=b.c2;a.arith+=b.arith;a.par+=b.par;a.resc+=b.resc;a.minv=min(a.minv,b.minv);for(auto&k:b.why)a.why[k.first]+=k.second;for(auto&k:b.lost)a.lost[k.first]+=k.second;for(auto&k:b.ex)if(!a.ex.count(k.first)||k.second.size()<a.ex[k.first].size())a.ex[k.first]=k.second;}
static string gen(int n,int kind,mt19937&g){ // random word of exactly n nodes, no 000
  uniform_real_distribution<double>U(0,1);
  for(;;){string w;int r=n;double dens=kind==0?.5:kind==1?.05+.9*U(g):.5;int side=g()%2;int flip=5+g()%25;int seg=0;bool leafed=g()%2;
    while(r>0){int i=w.size();bool z;
      if(kind<=1)z=U(g)<dens;
      else if(kind==2){if(seg--<=0){leafed=!leafed;seg=leafed?10+g()%35:3+g()%20;}z=leafed?U(g)<.02:U(g)<.55;}  // long leafed stretches
      else {z=((i/flip+side)&1)==(i&1);if(U(g)<.04)z=!z;}                                     // bare nodes on one side, side switches
      if(z&&i>1&&w[i-1]=='0'&&w[i-2]=='0')z=false; w+=z?'0':'1';r-=z?1:2;}
    if(r==0)return w;}}
int main(int c,char**v){string m=v[1];int n0=atoi(v[2]),n1=atoi(v[3]);ll cnt=c>4?atoll(v[4]):0;
  if(m=="rnd"){for(int k=0;k<4;k++){R t;
    #pragma omp parallel
    {R r;mt19937 g(1000*k+omp_get_thread_num());
     #pragma omp for schedule(dynamic,16)
     for(ll i=0;i<cnt;i++){int n=n0+i%(n1-n0+1);one(gen(n,k,g),r,false);}
     #pragma omp critical
     merge(t,r);}
    const char*nm[]={"even","any density","leafed stretches","sides switching"};
    printf("[%s] words=%lld demands=%lld excluded=%lld case1=%lld case2=%lld arithmetic failures=%lld least number of d=%lld parity failures=%lld rescued by another cut=%lld\n",nm[k],cnt,t.dem,t.exc,t.c1,t.c2,t.arith,t.minv,t.par,t.resc);
    for(auto&a:t.why)printf("   cause%s: %lld (not rescued %lld) e.g. %s\n",a.first.c_str(),a.second,t.lost[a.first],t.ex[a.first].c_str());for(auto&e:t.ex)if(e.first.substr(0,4)=="LOST"||e.first=="arith")printf("   %s: %s\n",e.first.c_str(),e.second.c_str());}
  }else{int mb=atoi(m.c_str()+3); // few<k>: all words with at most k letters 0 at steps 2..L-1
    for(int n=n0;n<=n1;n++){vector<string>W;for(int e=0;e<4;e++)for(int b=0;b<=mb;b++){ // ends letters
        int ends=(e&1?2:1)+(e>>1?2:1);int rest=n-ends-b;if(rest<0||rest%2)continue;int in=rest/2+b;string base(in,'1');
        vector<int>ix(b);function<void(int,int)>f=[&](int k,int s){if(k==b){string w=base;for(int i:ix)w[i]='0';w=string(1,e&1?'1':'0')+w+(e>>1?'1':'0');if(no000(w))W.push_back(w);return;}for(int i=s;i<in;i++){ix[k]=i;f(k+1,i+1);}};f(0,0);}
      R t;
      #pragma omp parallel
      {R r;
       #pragma omp for schedule(dynamic,16)
       for(size_t i=0;i<W.size();i++)one(W[i],r,true);
       #pragma omp critical
       merge(t,r);}
      if(getenv("LIST"))continue;
      printf("n=%d words=%zu demands=%lld excluded=%lld arith=%lld least d=%lld parity=%lld rescued=%lld\n",n,W.size(),t.dem,t.exc,t.arith,t.minv,t.par,t.resc);
      for(auto&a:t.why)printf("   cause%s: %lld (not rescued %lld) e.g. %s\n",a.first.c_str(),a.second,t.lost[a.first],t.ex[a.first].c_str());
      for(auto&e:t.ex)if(e.first.substr(0,4)=="LOST")printf("   %s: %s\n",e.first.c_str(),e.second.c_str());fflush(stdout);}}}
