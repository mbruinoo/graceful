// Referee A of BASE.md. A demand (first on P0, last on Q0) is followed over all words of given sizes.
// A piece of at most TN nodes: exact table. A larger one: Statement A' for smaller sizes, with the parity rule of sum_A.md section 2.
#pragma once
#include "../sum_A/word.h"
#include <omp.h>
static int TN=25;
static unordered_map<uint32_t,array<uint32_t,20>> TAB;
static void load(){for(int n=1;n<=TN;n++){FILE*f=fopen(("out/t"+to_string(n)).c_str(),"rb");if(!f){printf("no table %d\n",n);exit(1);}uint32_t k;array<uint32_t,20>a;while(fread(&k,4,1,f)==1){if(fread(a.data(),4,20,f)!=20)exit(1);TAB[k]=a;}fclose(f);}}
static uint32_t code(const string&w){uint32_t k=1;for(char c:w)k=2*k+(c=='1');return k;}
static inline int mu(int n){return n>=28?8*n/25-3:n>=18?4:1<<20;}
static inline bool form(int a,int b,int A,int B,int n){int m=mu(n);return (a<=1&&b>=m)||(b<=1&&a>=m)||(A-1-a<=1&&B-1-b>=m)||(B-1-b<=1&&A-1-a>=m);}
struct Pc{ // a piece: sides counted from ITS first step
  string w;int n=0,S[2]={0,0},last=0;bool fr=false,exact=true;const array<uint32_t,20>*t=nullptr;};
// a bare inner step not beside a bare end: never known, so parity excludes nothing
static bool freeBare(const string&w){int L=w.size();for(int i=1;i<L-1;i++)if(w[i]=='0'&&!(i==1&&w[0]=='0')&&!(i==L-2&&w[L-1]=='0'))return true;return false;}
static Pc mk(const string&w){Pc x;x.w=w;sides(w,x.S[0],x.S[1]);x.n=x.S[0]+x.S[1];x.last=(w.size()-1)&1;x.fr=freeBare(w);if(x.n<=TN)x.t=&TAB.at(code(w));return x;}
static inline bool ok(const Pc&x,int a,int b){ // first on a, last on b
  int A=x.S[0],B=x.S[x.last];if(a<0||b<0||a>=A||b>=B)return false;
  if(x.t)return (*x.t)[a]>>b&1;
  return form(a,b,A,B,x.n)&&(x.fr||allowed(x.w,a,b));}
// y known only by its sizes, taken to have a free bare step
static inline bool okFree(int A,int B,int n,int a,int b){return n>=18&&a>=0&&b>=0&&a<A&&b<B&&form(a,b,A,B,n);}
// cut after x. T0,T1: sizes of the whole; lastSide: side of the last step of the whole. y==nullptr: unknown y with a free bare step
static bool cutWorks(const Pc&x,const Pc*y,int T0,int T1,int g,int P0,int Q0){
  int T[2]={T0,T1};int R[2]={T0-x.S[0],T1-x.S[1]};int us=1-x.last;int U=R[us],P=x.S[x.last];int yn=R[0]+R[1];
  for(int d=0;d<min(U,P);d++){
    int e=Q0-x.S[g];                                   // x outside
    if(ok(x,P0,P-1-d)&&(y?ok(*y,d,e):okFree(U,R[g],yn,d,e)))return true;
    int f=P0-R[0];                                     // x inside
    if(ok(x,f,d)&&(y?ok(*y,U-1-d,Q0):okFree(U,R[g],yn,U-1-d,Q0)))return true;}
  (void)T;return false;}
static bool anyCut(const string&w,int P0,int Q0){int A,B;sides(w,A,B);int L=w.size();for(int c=1;c<L;c++){Pc x=mk(w.substr(0,c)),y=mk(w.substr(c));if(cutWorks(x,&y,A,B,(L-1)&1,P0,Q0))return true;}return false;}
static const char*EN[3]={"","0","00"};
struct Left{vector<string> words;bool exact=true;ll states=0;};
// merge: beginnings of more than TN nodes with a free bare step and equal sizes, end letters are one
static Left walk(int T0,int T1,int g,int P0,int Q0,bool merge){
  int n=T0+T1;Left out;vector<map<string,pair<Pc,bool>>> lay(n+1); // bool: is the word itself exact
  auto add=[&](const string&w,bool ex){Pc x=mk(w);if(x.S[0]>T0||x.S[1]>T1)return;
    int r=n-x.n;int R0=T0-x.S[0],R1=T1-x.S[1];if(r&&(3*min(R0,R1)<r-1))return;
    string key=w;if(merge&&x.n>TN&&x.fr){int L=w.size();key="#"+to_string(x.S[0])+","+to_string(x.last)+w.substr(L-2);}
    auto it=lay[x.n].find(key);if(it==lay[x.n].end())lay[x.n].emplace(key,make_pair(x,ex));else it->second.second=false;};
  add("0",true);add("1",true);
  for(int m=1;m<=n;m++){for(auto&kv:lay[m]){const Pc&x=kv.second.first;bool ex=kv.second.second;out.states++;
      if(m==n){if(x.last==g){out.words.push_back(x.w);if(!ex)out.exact=false;}continue;}
      bool stop=cutWorks(x,nullptr,T0,T1,g,P0,Q0);
      if(stop){ // endings without a free bare step, one by one
        int r=n-m;set<string>Y;for(auto a:EN)for(auto b:EN){int z=strlen(a)+strlen(b);if(r<z||(r-z)%2)continue;Y.insert(string(a)+string((r-z)/2,'1')+b);}
        // very short endings can also be 0 1^j 0 forms already covered; anything else has a free bare step
        for(auto&ys:Y){string w=x.w+ys;if(!no000(x.w.substr(max(0,(int)x.w.size()-2))+ys))continue;int A,B;sides(w,A,B);if(A!=T0||B!=T1||(int)((w.size()-1)&1)!=g)continue;
          bool done=false;for(size_t k=0;k<ys.size()&&!done;k++){Pc x2=k?mk(x.w+ys.substr(0,k)):x;Pc y=mk(ys.substr(k));done=cutWorks(x2,&y,T0,T1,g,P0,Q0);}
          if(!done){out.words.push_back(w);if(!ex)out.exact=false;}}
        continue;}
      int L=x.w.size();add(x.w+'1',ex);if(!(L>1&&x.w[L-1]=='0'&&x.w[L-2]=='0'))add(x.w+'0',ex);}
    lay[m].clear();}
  return out;}
