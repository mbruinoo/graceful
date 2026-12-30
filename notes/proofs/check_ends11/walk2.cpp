// Reader B's second walk for ENDS11 (30 Dec 2026).  Written from the argument, shares no code with the writer or referee A.
// Letters d,g,i,j (codes 0..3).  ./walk2 MODE ... ; see run at the bottom.
#include "lab.h"
// whole word z with first spine node on a, last on b (places from 0)
static bool wordOK(const vector<int>&z,int a,int b,long lim,int tries){G g;auto fl=g.word(z,0);Lab L(g);
  if(a>=L.M[g.col[fl.first]]||b>=L.M[g.col[fl.second]])return false;if(fl.first==fl.second&&a!=b)return false;if(fl.first!=fl.second&&g.col[fl.first]==g.col[fl.second]&&a==b)return false;
  int r=L.run({{fl.first,a},{fl.second,b}},lim,tries);if(r!=1)return false;if(!verify(g,L.pos)||L.pos[fl.first]!=a||L.pos[fl.second]!=b){bad_verify++;return false;}return true;}

// block: front word x, back word y (equal numbers of letters), first of x on P, last of y on Q; last of x A below the
// highest used place of its colour, first of y B below.  pi = colour of y's last spine node.
static bool blockOK(const vector<int>&x,const vector<int>&y,int pi,int P,int Q,int A,int B){G g;auto a=g.word(x,0);auto b=g.word(y,(pi+(int)y.size()-1)&1);Lab L(g);
  int xf=a.first,xl=a.second,yf=b.first,yl=b.second;int za=L.M[g.col[xl]]-1-A,zb=L.M[g.col[yf]]-1-B;
  if(za<0||zb<0||P>=L.M[g.col[xf]]||Q>=L.M[g.col[yl]])return false;if(xf==xl&&za!=P)return false;if(yf==yl&&zb!=Q)return false;
  if(L.run({{xf,P},{yl,Q},{xl,za},{yf,zb}},1500,3)!=1)return false;
  if(!verify(g,L.pos)||L.pos[xf]!=P||L.pos[yl]!=Q||L.pos[xl]!=za||L.pos[yf]!=zb){bad_verify++;return false;}return true;}

// ---------------- the walk ----------------
static int R,PI,K0=1;static vector<pair<int,int>>GR;static int NG;
static vector<int> digits(int code,int len){vector<int>v(len);for(int i=len-1;i>=0;i--){v[i]=code&3;code>>=2;}return v;}
static const int OFF[4]={0,0,16,272};                    // block index: L=1: 16, L=2: 256, L=3: 4096
struct Blocks{ // lazy table: (block, start pair) -> set of grid pairs
  vector<atomic<u64>>have,val;int np;
  Blocks(int np):have(4368*np),val(4368*np),np(np){for(auto&a:have)a=0;for(auto&a:val)a=0;}
  u64 get(int id,int L,int xc,int yc,int k,pair<int,int>st,u64 want){size_t i=(size_t)id*np+k;u64 h=have[i].load(memory_order_acquire),need=want&~h;
    if(need){u64 got=0;vector<int>x=digits(xc,L),y=digits(yc,L);for(u64 m=need;m;m&=m-1){int t=__builtin_ctzll(m);int a=GR[t].first,b=GR[t].second;
          if(blockOK(x,y,PI,st.first,st.second,a+1,b)||blockOK(x,y,PI,st.first,st.second,a,b+1))got|=1ull<<t;}
      val[i].fetch_or(got);have[i].fetch_or(need,memory_order_release);}
    return val[i].load()&want;}
};
static const u64 START=1ull<<63;
struct St{u64 r[3];short l1,l2;short n,len;};   // r[2] newest set; l2 newest letter pair
static shared_mutex amu;static unordered_map<u64,char>accmemo;

int main(int argc,char**argv){
  if(argc<5){fprintf(stderr,"usage: walk2 PI R K0 p q [p q ...]   (threads by THREADS, default 2)\n");return 1;}
  PI=atoi(argv[1]);R=atoi(argv[2]);K0=atoi(argv[3]);int TH=getenv("THREADS")?atoi(getenv("THREADS")):2;
  for(int a=0;a<=R;a++)for(int b=0;b<=R;b++)if(!(min(a,b)==0&&max(a,b)<5)&&(PI==1||a!=b))GR.push_back({a,b});NG=GR.size();assert(NG<=63);
  u64 ALL=(1ull<<NG)-1;Blocks T(NG);
  for(int ai=4;ai+1<argc;ai+=2){
    pair<int,int>PQ{atoi(argv[ai]),atoi(argv[ai+1])};time_t t0=time(0);accmemo.clear();
    Blocks S(1);                                  // blocks leaving the requested pair
    // image of the set 'have' under the block (x,y) of L letter pairs, restricted to want
    auto image=[&](u64 set,int L,int xc,int yc,u64 want)->u64{int id=OFF[L]+(L==1?xc*4+yc:L==2?xc*16+yc:xc*64+yc);u64 got=0;
      if(set&START)got|=S.get(id,L,xc,yc,0,PQ,want);
      for(u64 m=set&ALL;m&&(want&~got);m&=m-1){int k=__builtin_ctzll(m);got|=T.get(id,L,xc,yc,k,GR[k],want&~got);}
      return got;};
    auto step=[&](const St&s,int l){St q;int u=l/4,v=l%4;q.l1=s.l2;q.l2=l;q.r[0]=s.r[1];q.r[1]=s.r[2];q.n=min(22,(int)s.n+WT[u]+WT[v]);q.len=s.len+1;
      u64 got=image(s.r[2],1,u,v,ALL);
      if(s.len>=1){int u1=s.l2/4,v1=s.l2%4;got|=image(s.r[1],2,u1*4+u,v*4+v1,ALL&~got);}
      if(s.len>=2){int u0=s.l1/4,v0=s.l1%4,u1=s.l2/4,v1=s.l2%4;got|=image(s.r[0],3,u0*16+u1*4+u,v*16+v1*4+v0,ALL&~got);}
      q.r[2]=got;return q;};
    auto accepts=[&](const St&s)->bool{for(int c=0;c<(PI==0?4:1);c++){int n=s.n+(PI==0?WT[c]:0);if(n<22)continue;bool ok=false;
        for(int j=0;j<=2&&!ok&&j<=s.len;j++){u64 set=s.r[2-j];if(!set)continue;vector<int>z;if(j==2)z.push_back(s.l1/4);if(j>=1)z.push_back(s.l2/4);if(PI==0)z.push_back(c);if(j>=1)z.push_back(s.l2%4);if(j==2)z.push_back(s.l1%4);if(z.empty())continue;
          u64 key=0;for(int l:z)key=key*4+l;key=key*8+z.size();
          for(u64 m=set;m&&!ok;m&=m-1){int b=__builtin_ctzll(m);pair<int,int>a=(b==63)?PQ:GR[b];u64 kk=key*64+b;{shared_lock<shared_mutex>g(amu);auto it=accmemo.find(kk);if(it!=accmemo.end()){ok=it->second;continue;}}
            bool r=wordOK(z,a.first,a.second,4000,4);{unique_lock<shared_mutex>g(amu);accmemo[kk]=r;}ok=r;}}
        if(!ok)return false;}return true;};
    // ---- part 1: every word with fewer than K0 letter pairs and 22 or more nodes, labelled directly
    long direct=0,dmiss=0;vector<vector<int>>words;
    for(int k=0;k<K0;k++){int len=2*k+(PI==0?1:0);if(len==0)continue;for(long c=0;c<(1L<<(2*len));c++){vector<int>w=digits(c,len);int n=0;for(int l:w)n+=WT[l];if(n>=22)words.push_back(w);}}
    {atomic<size_t>nx{0};atomic<long>ok{0};mutex m;vector<thread>th;for(int t=0;t<TH;t++)th.emplace_back([&]{size_t i;while((i=nx++)<words.size()){if(wordOK(words[i],PQ.first,PQ.second,20000,60))ok++;else{lock_guard<mutex>g(m);string s;for(int l:words[i])s+=LET[l];fprintf(stderr,"direct miss %s (%d,%d)\n",s.c_str(),PQ.first,PQ.second);}}});for(auto&x:th)x.join();direct=ok;dmiss=words.size()-ok;}
    // ---- part 2: levels below K0 expanded exactly (identical states merged), from level K0 on a closed set of accepted states
    St s0;s0.r[0]=s0.r[1]=0;s0.r[2]=START;s0.l1=s0.l2=0;s0.n=0;s0.len=0;
    vector<St>front{s0};
    auto expand=[&](const vector<St>&in,size_t a,size_t b,vector<St>&out){out.assign((b-a)*16,St());atomic<size_t>nx{0};vector<thread>th;for(int t=0;t<TH;t++)th.emplace_back([&]{size_t i;while((i=nx++)<(b-a)*16)out[i]=step(in[a+i/16],i%16);});for(auto&x:th)x.join();};
    auto ex=[](const St&s){return to_string(s.r[0])+","+to_string(s.r[1])+","+to_string(s.r[2])+","+to_string(s.l1)+","+to_string(s.l2)+","+to_string(s.n)+","+to_string(min((int)s.len,3));};
    for(int k=0;k<K0;k++){vector<St>out,nxt;expand(front,0,front.size(),out);unordered_set<string>seen;for(auto&q:out)if(seen.insert(ex(q)).second)nxt.push_back(q);front.swap(nxt);}
    unordered_map<int,vector<St>>V;long nV=0,fails=0;vector<St>todo;
    auto covered=[&](const St&q){auto it=V.find(q.l1*16+q.l2);if(it==V.end())return false;for(auto&o:it->second)if(!(o.r[0]&~q.r[0])&&!(o.r[1]&~q.r[1])&&!(o.r[2]&~q.r[2])&&o.n>=q.n)return true;return false;};
    auto offer=[&](vector<St>&cand){ // add the uncovered candidates, each tested for acceptance
      vector<St>fresh;for(auto&q:cand){if(covered(q))continue;V[q.l1*16+q.l2].push_back(q);fresh.push_back(q);}
      atomic<size_t>nx{0};atomic<long>f{0};vector<thread>th;for(int t=0;t<TH;t++)th.emplace_back([&]{size_t i;while((i=nx++)<fresh.size())if(!accepts(fresh[i]))f++;});for(auto&x:th)x.join();
      fails+=f;nV+=fresh.size();todo.insert(todo.end(),fresh.begin(),fresh.end());};
    // larger sets last, so that small ones become the covers
    stable_sort(front.begin(),front.end(),[](const St&a,const St&b){auto c=[](const St&s){return __builtin_popcountll(s.r[0])+__builtin_popcountll(s.r[1])+__builtin_popcountll(s.r[2]);};return c(a)<c(b);});
    size_t nfront=front.size();offer(front);
    size_t head=0;time_t tl=time(0);long followed=0;
    while(head<todo.size()&&!fails&&nV<20000000){size_t end=min(todo.size(),head+1000);vector<St>out;expand(todo,head,end,out);followed+=end-head;head=end;offer(out);
      if(time(0)-tl>=30){tl=time(0);fprintf(stderr,"  (%d,%d) %lds followed %ld kept %ld waiting %zu\n",PQ.first,PQ.second,(long)(tl-t0),followed,nV,todo.size()-head);}}
    printf("walk2 pi=%d R=%d K0=%d pair (%d,%d): %s; frontier %zu kept %ld followed %ld notaccepted %ld; direct words %ld missed %ld; badverify %ld; %lds\n",PI,R,K0,PQ.first,PQ.second,(!fails&&head>=todo.size()&&!dmiss&&!bad_verify)?"CLOSED":"OPEN",nfront,nV,followed,fails,direct,dmiss,(long)bad_verify,(long)(time(0)-t0));fflush(stdout);
  }
}
