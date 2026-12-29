// ../small/collect.cpp for all 15 letters (LET order edabc0123456789).
// Copy of reader B's walk (tools/meet/referee/work_alpha4_B/walk.cpp) changed only to go on after a refused word and
// write the refused words to the file in REFUSED (at most CAP of them).  Used to grow the table, not to check it.
// Original header: own walk over all words, written from the text (no program of the author or of referee A opened).
// Usage: walk rows.txt walk LETTERS [maxlen]  |  walk rows.txt words MAXNODES out.txt [maxlen]
// In the environment: PMAX=n uses only rows with p and q at most n; TMAX=n / BMAX=n only T / B rows of at most n letters.
#include <bits/stdc++.h>
using namespace std;
typedef uint32_t u32; typedef uint64_t u64;
static const char LET[16] = "edabc0123456789";
static const int WT[15] = {1,2,3,4,5,3,4,5,6,5,6,7,7,8,9};                 // nodes a letter adds
// branches of each letter: number of bare-leaf branches, and the leaf count of the other branch (0 = none)
static int lid(char c){ for(int i=0;i<15;i++) if(LET[i]==c) return i; return -1; }
// merge of two letters at a shared spine node, or -1
static int MERGE[15][15];
static void mkmerge(){
  auto br=[](char c)->vector<int>{ switch(c){case 'e':return {};case 'd':return {0};case 'a':return {1};case 'b':return {2};case 'c':return {3};case '0':return {0,0};case '1':return {0,1};case '2':return {0,2};case '3':return {0,3};case '4':return {1,1};case '5':return {1,2};case '6':return {1,3};case '7':return {2,2};case '8':return {2,3};default:return {3,3};} };
  for(int i=0;i<15;i++) for(int j=0;j<15;j++){ auto v=br(LET[i]); auto w=br(LET[j]); v.insert(v.end(),w.begin(),w.end()); sort(v.begin(),v.end()); MERGE[i][j]=-1;
    for(int k=0;k<15;k++){ auto x=br(LET[k]); sort(x.begin(),x.end()); if(x==v) MERGE[i][j]=k; } }
}
// ---- tries, then merged into the smallest acyclic automaton
struct Tn{ u32 end=0; int ch[15]; Tn(){ memset(ch,-1,sizeof ch);} };
static vector<Tn> T;
struct Node{ u32 end; int ch[15]; };
static vector<Node> N;                        // canonical nodes
static const int NP=32; static int ROOT[NP], TROOT;
static unordered_map<string,int> canon;
static int mini(int t){
  Node x; x.end=T[t].end; for(int l=0;l<15;l++) x.ch[l]= T[t].ch[l]<0?-1:mini(T[t].ch[l]);
  string key((char*)&x,sizeof x); auto it=canon.find(key); if(it!=canon.end()) return it->second;
  int id=N.size(); N.push_back(x); canon[key]=id; return id;
}
static vector<char> HASCH;
static void insert(int root,const string&w,int q){ int t=root; for(char c:w){ int l=lid(c); if(T[t].ch[l]<0){ T[t].ch[l]=T.size(); T.emplace_back(); } t=T[t].ch[l]; } T[t].end|=1u<<q; }
static void load(const char*path,int maxlen){
  ifstream f(path); string line; int roots[NP]; for(int p=0;p<NP;p++){ roots[p]=T.size(); T.emplace_back(); } int troot=T.size(); T.emplace_back();
  long nb=0,nt=0,used=0;
  while(getline(f,line)){
    istringstream s(line); string k,a,w; int q,flag; s>>k>>a>>w>>q>>flag; if((int)w.size()>maxlen) continue;
    { static int tm=getenv("TMAX")?atoi(getenv("TMAX")):99, bm=getenv("BMAX")?atoi(getenv("BMAX")):99; if((int)w.size()>(k=="B"?bm:tm)) continue; }
    { static int pm=getenv("PMAX")?atoi(getenv("PMAX")):99; if(q>pm || (k=="B" && stoi(a)>pm)) continue; } used++;
    vector<int> x; int v; while(s>>v) x.push_back(v);
    bool ok=true; for(char c:w) if(lid(c)<0) ok=false; if(!ok) continue;
    string r(w.rbegin(),w.rend());
    if(k=="B"){ int p=stoi(a); insert(roots[p],w,q); insert(roots[q],r,p); nb++; }           // block and its reversal
    else { if(q<32) insert(troot,w,q); if(!getenv("NOE") && q<NP && x[0]<32) insert(roots[q],r+'e',x[0]); nt++; }   // exits above 31 are dropped (long whole-tree rows)                              // cap block and its reversal (cap = far leaf, x[0] its own number)
  }
  for(int p=0;p<NP;p++) ROOT[p]=mini(roots[p]); TROOT=mini(troot);
  HASCH.resize(N.size()); for(size_t i=0;i<N.size();i++){ HASCH[i]=0; for(int l=0;l<15;l++) if(N[i].ch[l]>=0) HASCH[i]=1; }
  fprintf(stderr,"rows used %ld (B %ld, T %ld), trie %zu, merged nodes %zu\n",used,nb,nt,T.size(),N.size());
  vector<Tn>().swap(T); canon.clear();
}
// ---- one letter
struct Set{ u32 Q=0; vector<int> I; };
struct Scratch{ vector<u32> mark; u32 stamp=0; void init(){ mark.assign(N.size(),0);} };
static vector<pair<int,int>> SPLIT[15];       // (m1,m2) with m1+m2=l
static int SUB[15][15], NSUB[15];               // sub-letters of l, fewest branches first
// NOE=1: no shared node where one side is bare (e+x=x), the join the second program auto/indep.cpp does not use, nor cap rows turned round
static void mksub(){ if(getenv("NOE")) for(int i=0;i<15;i++) MERGE[0][i]=MERGE[i][0]=-1; for(int i=0;i<15;i++) for(int j=0;j<15;j++) if(MERGE[i][j]>=0) SPLIT[MERGE[i][j]].push_back({i,j});
  auto nbr=[](int l){ return l==0?0:(l<=4?1:2); };
  for(int l=0;l<15;l++){ set<pair<int,int>> s; for(auto&pr:SPLIT[l]) s.insert({nbr(pr.first),pr.first}); for(auto&x:s) SUB[l][NSUB[l]++]=x.second; } }
static void step(u32 Q,const int*I,int n,int l,Set&o,Scratch&sc){
  o.Q=0; o.I.clear(); sc.stamp++;
  static thread_local vector<int> src; src.assign(I,I+n); for(u32 m=Q;m;m&=m-1) src.push_back(ROOT[__builtin_ctz(m)]);
  auto take=[&](int c){ o.Q|=N[c].end; if(HASCH[c] && sc.mark[c]!=sc.stamp){ sc.mark[c]=sc.stamp; o.I.push_back(c);} };
  bool zero[15]={0};                               // zero[m]: the open spine node can have letter m with a block ending there on place 0
  for(int k=0;k<NSUB[l];k++){ int m=SUB[l][k];
    for(int t:src){ int c=N[t].ch[m]; if(c>=0 && (N[c].end&1)){ zero[m]=true; break; } }
    // or a further block sharing the same node
    for(int r=0;r<2;r++) for(auto&pr:SPLIT[m]) if(!zero[m] && zero[pr.first]){ int c=N[ROOT[0]].ch[pr.second]; if(c>=0&&(N[c].end&1)) zero[m]=true; } }
  for(int t:src){ int c=N[t].ch[l]; if(c>=0) take(c); }
  for(auto&pr:SPLIT[l]) if(zero[pr.first]){ int c=N[ROOT[0]].ch[pr.second]; if(c>=0) take(c); }
}
// parity kind: 0 X even, 1 X odd, 2 Y even, 3 Y odd, 4 never
static int kstep(int k,int l){ char c=LET[l]; if(k<2) return (c=='e'||c=='0')?k+2:4; if(k<4) return (c=='a'||c=='c')?1-(k-2):4; return 4; }
// ---- the walk with antichain pruning
struct St{ u32 Q; uint16_t n; uint8_t k; u32 len; size_t off; u64 s0,s1; int parent; char let; };
static vector<St> S; static vector<int> pool;
static vector<vector<int>> watch; static vector<int> emptyw; static vector<u32> freq;
static void sig(u32 Q,const vector<int>&I,u64&a,u64&b){ a=b=0; for(int x:I){ u64 h=(x+1)*0x9E3779B97F4A7C15ull; a|=1ull<<(h>>58); b|=1ull<<((h>>48)&63);} for(u32 m=Q;m;m&=m-1){ int x=__builtin_ctz(m); a|=1ull<<(x&63); b|=1ull<<((x+32)&63);} }
static bool covered(const Set&c,int k,int n,Scratch&sc){
  u64 a,b; sig(c.Q,c.I,a,b); sc.stamp++; for(int x:c.I) sc.mark[x]=sc.stamp;
  auto test=[&](int i){ const St&s=S[i]; if(s.n<n || (s.k!=k && s.k!=4)) return false; if((s.s0&~a)||(s.s1&~b)||(s.Q&~c.Q)||s.len>c.I.size()) return false;
      const int*p=pool.data()+s.off; for(u32 j=0;j<s.len;j++) if(sc.mark[p[j]]!=sc.stamp) return false; return true; };
  for(int i:emptyw) if(test(i)) return true;
  for(u32 m=c.Q;m;m&=m-1) for(int i:watch[N.size()+__builtin_ctz(m)]) if(test(i)) return true;
  for(int x:c.I) for(int i:watch[x]) if(test(i)) return true;
  return false;
}
static int add(const Set&c,int k,int n,int parent,char let){
  St s; s.Q=c.Q; s.n=n; s.k=k; s.len=c.I.size(); s.off=pool.size(); sig(c.Q,c.I,s.s0,s.s1); s.parent=parent; s.let=let;
  pool.insert(pool.end(),c.I.begin(),c.I.end()); int id=S.size(); S.push_back(s);
  int best=-1; size_t bl=~0ull; for(int x:c.I) if(watch[x].size()<bl){bl=watch[x].size();best=x;}
  for(u32 m=c.Q;m;m&=m-1){ int x=N.size()+__builtin_ctz(m); if(watch[x].size()<bl){bl=watch[x].size();best=x;} }
  if(best<0) emptyw.push_back(id); else watch[best].push_back(id);
  return id;
}
static string wordof(int i){ string w; while(S[i].parent>=0){ w+=S[i].let; i=S[i].parent; } reverse(w.begin(),w.end()); return w; }
int main(int argc,char**argv){
  mkmerge(); mksub();
  string mode=argv[2]; int maxlen= mode=="walk" ? (argc>4?atoi(argv[4]):99) : (argc>5?atoi(argv[5]):99);
  load(argv[1],maxlen);
  int nth=thread::hardware_concurrency();
  Set init; init.Q=1; if(HASCH[TROOT]) init.I.push_back(TROOT);
  if(mode=="walk"){
    vector<int> letters; for(char c:string(argv[3])) letters.push_back(lid(c));
    watch.assign(N.size()+32,{}); Scratch sm; sm.init();
    vector<Scratch> sc(nth); for(auto&x:sc) x.init();
    priority_queue<pair<long,int>,vector<pair<long,int>>,greater<pair<long,int>>> pq;
    auto size=[&](int i){ return (long)(S[i].len+__builtin_popcount(S[i].Q))*64 + (28-S[i].n); };
    int i0=add(init,0,1,-1,0); pq.push({size(i0),i0});
    long expanded=0, refused=0, bad=0, shortest=1000; time_t t0=time(0), tl=t0;
    struct Cand{ Set c; int k,n,parent; char let; };
    while(!pq.empty()){
      vector<int> batch; while(!pq.empty() && batch.size()<(size_t)(nth*128)){ batch.push_back(pq.top().second); pq.pop(); }
      vector<vector<Cand>> out(nth); vector<vector<int>> fails(nth); atomic<size_t> nx{0};
      vector<thread> th; for(int t=0;t<nth;t++) th.emplace_back([&,t]{
        Set o; size_t j; while((j=nx++)<batch.size()){ int i=batch[j]; const St s=S[i]; const int*I=pool.data()+s.off;
          step(s.Q,I,s.len,0,o,sc[t]); if(!o.Q){ int nodes=s.n+1; if(!(nodes<=27 || s.k==3)) fails[t].push_back(i); }
          for(int l:letters){ step(s.Q,I,s.len,l,o,sc[t]);
            int k=kstep(s.k,l), n=min(28,(int)s.n+WT[l]); if(!covered(o,k,n,sc[t])){ Cand c; c.c=o; sort(c.c.I.begin(),c.c.I.end()); c.k=k; c.n=n; c.parent=i; c.let=LET[l]; out[t].push_back(move(c)); } } } });
      for(auto&x:th) x.join();
      for(int t=0;t<nth;t++) for(int i:fails[t]){ refused++; string w=wordof(i)+"e"; shortest=min(shortest,(long)S[i].n+1); if(bad++<5) printf("REFUSED %s (%d nodes, kind %d)\n",w.c_str(),S[i].n+1,S[i].k); static FILE*rf=fopen(getenv("REFUSED"),"w"); fprintf(rf,"%s\n",w.c_str()); fflush(rf); }
      expanded+=batch.size();
      size_t first=S.size();
      for(auto&v:out) for(auto&c:v){ if(covered(c.c,c.k,c.n,sm)) continue;
        { Set o; step(c.c.Q,c.c.I.data(),c.c.I.size(),0,o,sm); if(!o.Q && !(c.n+1<=27 || c.k==3)){ static FILE*rf=fopen(getenv("REFUSED"),"a"); string w=wordof(c.parent)+c.let+"e"; fprintf(rf,"%s\n",w.c_str()); fflush(rf); refused++; continue; } }
        int id=add(c.c,c.k,c.n,c.parent,c.let); pq.push({size(id),id}); }
      static long cap=getenv("CAP")?atol(getenv("CAP")):100000; if(refused>=cap) break;
      if(time(0)-tl>=60){ tl=time(0); fprintf(stderr,"%lds expanded %ld stored %zu queue %zu pool %zu\n",(long)(tl-t0),expanded,S.size(),pq.size(),pool.size()); }
    }
    printf("letters %s: states followed %ld, stored %zu, refused non-parity words of 28 or more nodes: %ld, queue left %zu, %ld s\n",argv[3],expanded,S.size(),refused,pq.size(),(long)(time(0)-t0));
    return refused!=0;
  }
  // words: every word v e with at most MAXNODES nodes; write the refused ones
  int maxn=atoi(argv[3]); FILE*f=fopen(argv[4],"w");
  atomic<long> total{0}, ref{0}; mutex mu;
  vector<string> pref; // all prefixes of length 3, shorter ones done separately
  function<void(const Set&,int,string&,Scratch&,vector<Set>&,int)> dfs=[&](const Set&s,int W,string&w,Scratch&sc,vector<Set>&stk,int stop){
    Set o; step(s.Q,s.I.data(),s.I.size(),0,o,sc); total++; if(!o.Q){ ref++; lock_guard<mutex> g(mu); fprintf(f,"%se %d\n",w.c_str(),W+2); }
    for(int l=0;l<15;l++){ if(W+WT[l]+2>maxn) continue; if(l) step(s.Q,s.I.data(),s.I.size(),l,o,sc); Set nxt=o; w+=LET[l];
      if((int)w.size()==stop) pref.push_back(w); else dfs(nxt,W+WT[l],w,sc,stk,stop);
      w.pop_back(); } };
  { Scratch sc; sc.init(); vector<Set> st; string w; dfs(init,0,w,sc,st,3); }
  atomic<size_t> nx{0}; vector<thread> th;
  for(int t=0;t<nth;t++) th.emplace_back([&]{ Scratch sc; sc.init(); vector<Set> st; size_t j;
    while((j=nx++)<pref.size()){ string w; Set s=init, o; int W=0; for(char c:pref[j]){ int l=lid(c); step(s.Q,s.I.data(),s.I.size(),l,o,sc); s=o; W+=WT[l]; w+=c; } dfs(s,W,w,sc,st,-1); } });
  for(auto&x:th) x.join(); fclose(f);
  printf("words with at most %d nodes: %ld, refused %ld\n",maxn,total.load(),ref.load());
}
