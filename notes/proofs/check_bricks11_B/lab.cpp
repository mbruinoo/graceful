// Piece labeller of reader B (bricks11). It only PROPOSES labellings; every whole tree is tested in Python.
// stdin lines: "word p q"  (p = place of first spine node, q = place of last spine node, bottom counted)
// stdout: "OK pl0 pl1 ..." (places of all nodes in canonical order) or "FAIL".
// Method: min-conflicts on short words; long words by the Cut and Block tools.
#include <bits/stdc++.h>
using namespace std;

struct Letter { int n; int par[7]; };            // parent inside the letter; node 0 is the spine node
static Letter L(char c){
  switch(c){
    case '0': return {1,{-1}};
    case '1': return {2,{-1,0}};
    case '2': return {3,{-1,0,1}};
    case '3': return {4,{-1,0,1,1}};
    case 'd': return {4,{-1,0,1,2}};
    case 'g': return {5,{-1,0,1,1,3}};
    case 'i': return {6,{-1,0,1,2,1,4}};
    case 'j': return {7,{-1,0,1,2,1,4,4}};
  }
  fprintf(stderr,"bad letter %c\n",c); exit(2);
}
static int dep(const Letter&l,int k){int d=0; while(k>0){k=l.par[k];d++;} return d;}
// own = nodes of the spine node's colour, oth = the other colour
static void ownoth(char c,int&own,int&oth){ Letter l=L(c); own=oth=0; for(int k=0;k<l.n;k++) (dep(l,k)&1?oth:own)++; }

struct Graph { int n=0; vector<int> col; vector<pair<int,int>> ed; vector<int> spine; };
static void addWord(Graph&G,const string&w,int startCol){
  int prev=-1;
  for(size_t s=0;s<w.size();s++){
    Letter l=L(w[s]); int base=G.n; int sc=(startCol+s)&1;
    for(int k=0;k<l.n;k++){ G.col.push_back((sc+dep(l,k))&1); if(k) G.ed.push_back({base+l.par[k],base+k}); }
    if(prev>=0) G.ed.push_back({prev,base});
    prev=base; G.spine.push_back(base); G.n+=l.n;
  }
}
static mt19937 rng(12345);

// places per colour bijective, edge sums = {0..E-1}; fixed: node->place
static bool minconf(const Graph&G,const vector<pair<int,int>>&fix,vector<int>&pl,int restarts,int iters){
  int n=G.n,E=G.ed.size(); vector<int> side[2]; for(int v=0;v<n;v++) side[G.col[v]].push_back(v);
  vector<int> isfix(n,0); pl.assign(n,-1);
  vector<char> used[2]; used[0].assign(side[0].size(),0); used[1].assign(side[1].size(),0);
  for(auto&f:fix){ int c=G.col[f.first]; if(f.second<0||f.second>=(int)side[c].size()) return false;
    if(isfix[f.first]) { if(pl[f.first]!=f.second) return false; continue;}
    if(used[c][f.second]) return false; used[c][f.second]=1; isfix[f.first]=1; pl[f.first]=f.second; }
  vector<vector<int>> inc(n); for(int e=0;e<E;e++){inc[G.ed[e].first].push_back(e);inc[G.ed[e].second].push_back(e);}
  vector<int> freev[2], freep[2];
  for(int c=0;c<2;c++){ for(int v:side[c]) if(!isfix[v]) freev[c].push_back(v); for(int i=0;i<(int)used[c].size();i++) if(!used[c][i]) freep[c].push_back(i); }
  int S=side[0].size()+side[1].size()+2;
  vector<int> cnt(S), w(S);
  for(int r=0;r<restarts;r++){
    for(int c=0;c<2;c++){ shuffle(freep[c].begin(),freep[c].end(),rng); for(size_t i=0;i<freev[c].size();i++) pl[freev[c][i]]=freep[c][i]; }
    fill(cnt.begin(),cnt.end(),0); for(auto&e:G.ed) cnt[pl[e.first]+pl[e.second]]++;
    fill(w.begin(),w.end(),1);
    auto cost=[&](){ long t=0; for(int s=0;s<S;s++){ if(s<E){ if(cnt[s]==0) t+=1; } } return t; };
    long cur=cost();
    vector<long> tabu(n,0);
    for(int it=0;it<iters;it++){
      if(cur==0) return true;
      // weighted: cost = sum over missing sums s<E of w[s]
      long best=LONG_MAX; int bu=-1,bv=-1,nb=0;
      // pick a missing sum's neighbourhood by sampling swaps
      auto delta=[&](int u,int v)->long{
        static vector<pair<int,int>> ch; ch.clear();
        auto add=[&](int s,int d){ for(auto&x:ch) if(x.first==s){x.second+=d;return;} ch.push_back({s,d}); };
        int pu=pl[u],pv=pl[v];
        for(int e:inc[u]){ auto[a,b]=G.ed[e]; int o=a==u?b:a; int po=pl[o]; int np= o==v?pu:po; add(pu+po,-1); add(pv+np,+1); }
        for(int e:inc[v]){ auto[a,b]=G.ed[e]; int o=a==v?b:a; if(o==u) continue; int po=pl[o]; add(pv+po,-1); add(pu+po,+1); }
        long d=0; for(auto&x:ch){ int s=x.first; if(s>=E||!x.second) continue; bool was=cnt[s]==0, now=cnt[s]+x.second==0; d+=(long)w[s]*((int)now-(int)was); } return d; };
      auto consider=[&](int u,int v){ long d=delta(u,v); if((tabu[u]>it||tabu[v]>it)) d+=1000000; if(d<best){best=d;bu=u;bv=v;nb=1;} else if(d==best && (rng()%(++nb))==0){bu=u;bv=v;} };
      for(int c=0;c<2;c++){ auto&F=freev[c]; int m=F.size(); for(int i=0;i<m;i++) for(int j=i+1;j<m;j++) consider(F[i],F[j]); }
      if(bu<0) break;
      long d=best>=500000?best-1000000:best;
      {
        auto chg=[&](int sgn){ for(int e:inc[bu]) cnt[pl[G.ed[e].first]+pl[G.ed[e].second]]+=sgn; for(int e:inc[bv]){ auto[a,b]=G.ed[e]; if(a==bu||b==bu) continue; cnt[pl[a]+pl[b]]+=sgn; } };
        chg(-1); swap(pl[bu],pl[bv]); chg(+1);
      }
      tabu[bu]=it+2+rng()%5; tabu[bv]=it+2+rng()%5;
      cur=cost();
      if(d>=0) for(int s=0;s<E;s++) if(cnt[s]==0) w[s]++;
    }
    if(cur==0) return true;
  }
  return false;
}

static int nodesOf(const string&w){int n=0; for(char c:w) n+=L(c).n; return n;}
static void sides(const string&w,int&s0,int&s1){ s0=s1=0; for(size_t i=0;i<w.size();i++){int a,b; ownoth(w[i],a,b); if(i&1){s1+=a;s0+=b;} else {s0+=a;s1+=b;}} }

static unordered_map<string,pair<bool,vector<int>>> memo;
static bool direct(const string&w,int p,int q,vector<int>&out,int rs,int its){
  string key=w+" "+to_string(p)+" "+to_string(q);
  auto f=memo.find(key); if(f!=memo.end()){ out=f->second.second; return f->second.first; }
  Graph G; addWord(G,w,0);
  vector<pair<int,int>> fix={{G.spine.front(),p},{G.spine.back(),q}};
  bool ok=minconf(G,fix,out,rs,its);
  if(w.size()<=6) memo[key]={ok,out};
  return ok;
}
// ---- the whole word and prefix sums by absolute parity
static string W; static vector<int> npos; static vector<long> PO[2],PT[2]; static vector<long> OUT;
struct Seg{ int lo,len; bool rev; int at(int i)const{ return rev?lo+len-1-i:lo+i; } char c(int i)const{return W[at(i)];}
  Seg sub(int a,int n)const{ return rev? Seg{lo+len-a-n,n,true} : Seg{lo+a,n,false}; } };
static void setWord(const string&w){ W=w; int m=w.size(); npos.assign(m+1,0); for(int c=0;c<2;c++){PO[c].assign(m+1,0);PT[c].assign(m+1,0);}
  for(int i=0;i<m;i++){ int a,b; ownoth(w[i],a,b); npos[i+1]=npos[i]+L(w[i]).n; for(int c=0;c<2;c++){PO[c][i+1]=PO[c][i]+((i&1)==c?a:0); PT[c][i+1]=PT[c][i]+((i&1)==c?b:0);} }
  OUT.assign(npos[m],0); }
static void ssides(const Seg&s,int&s0,int&s1){ int e=s.at(0)&1; int o=e^1; int l=s.lo,h=s.lo+s.len;
  s0=(PO[e][h]-PO[e][l])+(PT[o][h]-PT[o][l]); s1=(PO[o][h]-PO[o][l])+(PT[e][h]-PT[e][l]); }
static int snodes(const Seg&s){ return npos[s.lo+s.len]-npos[s.lo]; }
static string str(const Seg&s){ string t; for(int i=0;i<s.len;i++) t+=s.c(i); return t; }
static bool dpair(const Seg&w,int p,int q){
  int s0,s1; ssides(w,s0,s1); int sf=s0, sl=(w.len&1)?s0:s1; int same=(w.len&1);
  if(p<0||q<0||p>=sf||q>=sl) return false;
  if(same&&p==q) return false;
  int mn=min(p,q), mx=max(p,q); if(mn>4) return false; if(mn==0&&mx<5) return false; return true;
}
// global place = A[c] + sg*local, c = local colour
struct Tr{ long A[2]; int sg; };
static void emit(const Seg&s,const vector<int>&pl,const Tr&T){
  int v=0; for(int i=0;i<s.len;i++){ Letter l=L(s.c(i)); int sc=i&1; for(int k=0;k<l.n;k++){ int c=(sc+dep(l,k))&1; OUT[npos[s.at(i)]+k]=T.A[c]+T.sg*pl[v++]; } } }
static long budget;
static unordered_map<string,pair<int,vector<vector<int>>>> bm;
static bool solve(const Seg&w,int p,int q,const Tr&T);
// sub-word starting at relative position a of w, whose local places are raised by (r0,r1) in w's colours
static Tr subTr(const Tr&T,int a,long r0,long r1){ long r[2]={r0,r1}; Tr U; U.sg=T.sg; for(int c=0;c<2;c++){ int cw=(c+a)&1; U.A[c]=T.A[cw]+T.sg*r[cw]; } return U; }
static bool minconfWord(const Seg&w,int p,int q,vector<int>&o){ Graph G; addWord(G,str(w),0); return minconf(G,{{G.spine.front(),p},{G.spine.back(),q}},o,60,20000); }
static bool solveNorm(const Seg&w,int p,int q,const Tr&T){
  int n=snodes(w); int m=w.len;
  if(n<=34){ vector<int> o; if(!direct(str(w),p,q,o,40,4000)) return false; emit(w,o,T); return true; }
  if(q>=10){
    // Cut tool. long words: split near the middle, so that depth stays small
    vector<pair<int,int>> opt;
    if(m>40 && q>=45){ int l0=min<long>(m/2, max<long>(4,(long)q/5)); for(int t=0;t<6;t++) for(int d=0;d<=4;d++) opt.push_back({max<int>(1,l0-t),d}); }
    else { for(int l=1;l<=8&&l<m;l++) for(int d=0;d<=4;d++) opt.push_back({l,d}); shuffle(opt.begin(),opt.end(),rng); }
    int tries=0;
    for(auto[l,d]:opt){
      if(--budget<0) return false;
      Seg x=w.sub(0,l), y=w.sub(l,m-l); if(snodes(y)<22) continue;
      int x0,x1; ssides(x,x0,x1);
      int z=((l-1)&1)?x1:x0; int g=((m-1)&1)?x1:x0; int q2=q-g;
      if(!dpair(y,d,q2)) continue;
      if(z-1-d<0) continue;
      if(snodes(x)<=34){ vector<int> ox; if(!direct(str(x),p,z-1-d,ox,4,1500)) continue; emit(x,ox,subTr(T,0,0,0)); }
      else { if(!dpair(x,p,z-1-d)) continue; if(!solve(x,p,z-1-d,subTr(T,0,0,0))) continue; }
      if(!solve(y,d,q2,subTr(T,l,x0,x1))) { if(m>40 && ++tries>6) return false; continue; }
      return true;
    }
    if(q>=30) return false;
  }
  // Block tool
  for(int attempt=0;attempt<120;attempt++){
    if(--budget<0) return false;
    int l = attempt<6 ? 1+attempt%3 : 1+rng()%6;
    if(2*l>=m) continue;
    Seg x=w.sub(0,l), y=w.sub(m-l,l), M=w.sub(l,m-2*l); if(snodes(M)<22) continue;
    if(snodes(x)+snodes(y)>48) continue;
    Graph G; addWord(G,str(x),0); int nx=G.n; Graph Y; addWord(Y,str(y),(m-l)&1);
    for(int c:Y.col) G.col.push_back(c); for(auto[a,b]:Y.ed) G.ed.push_back({a+nx,b+nx}); for(int s:Y.spine) G.spine.push_back(s+nx); G.n+=Y.n;
    int cnt[2]={0,0}; for(int c:G.col) cnt[c]++;
    int first=0,lastx=G.spine[l-1],firsty=G.spine[l],last=G.spine.back();
    if(p>=cnt[0]||q>=cnt[(m-1)&1]) continue;
    // the small two-block searches repeat very often: keep up to three solutions of each
    string key=str(x)+"|"+str(y)+" "+to_string((m-l)&1)+" "+to_string(p)+" "+to_string(q);
    auto&kept=bm[key];
    if(kept.first<3){ vector<int> v; kept.first++; if(minconf(G,{{first,p},{last,q}},v,3,1500)) kept.second.push_back(v); }
    if(kept.second.empty()) continue;
    const vector<int>pl=kept.second[rng()%kept.second.size()];
    int a=cnt[G.col[lastx]]-1-pl[lastx], b=cnt[G.col[firsty]]-1-pl[firsty];
    pair<int,int> req[2]={{a-1,b},{a,b-1}}; int o=rng()%2;
    for(int t=0;t<2;t++){
      auto [P,Q]=req[(o+t)&1];
      if(!dpair(M,P,Q)) continue;
      if(!solve(M,P,Q,subTr(T,l,cnt[0],cnt[1]))) continue;
      vector<int> px(pl.begin(),pl.begin()+nx), py(pl.begin()+nx,pl.end());
      emit(x,px,T);
      // y was built with start colour (m-l)&1; its local colours are shifted by that parity
      { int v=0; for(int i=0;i<y.len;i++){ Letter le=L(y.c(i)); int sc=(m-l+i)&1; for(int k=0;k<le.n;k++){ int c=(sc+dep(le,k))&1; OUT[npos[y.at(i)]+k]=T.A[c]+T.sg*py[v++]; } } }
      return true;
    }
  }
  return false;
}
static bool solve(const Seg&w,int p,int q,const Tr&T){
  int sz[2]; ssides(w,sz[0],sz[1]); int cl=(w.len-1)&1; int m=w.len;
  if(snodes(w)<=34){ vector<int> o; if(!direct(str(w),p,q,o,40,4000)) return false; emit(w,o,T); return true; }
  for(int form=0;form<4;form++){
    bool flip=form&2, rv=form&1;
    int P=flip?sz[0]-1-p:p, Q=flip?sz[cl]-1-q:q;
    Seg s=w; Tr U=T;
    if(flip){ for(int c=0;c<2;c++) U.A[c]=T.A[c]+T.sg*(sz[c]-1); U.sg=-T.sg; }
    if(rv){ s.rev=!w.rev; swap(P,Q); Tr V=U; for(int c=0;c<2;c++) V.A[c]=U.A[(c+m-1)&1]; U=V; }
    if(P>4) continue;
    if(!dpair(s,P,Q)) continue;
    if(solveNorm(s,P,Q,U)) return true;
    if(budget<0) return false;
  }
  // short words that the two tools may not reach: search them directly (a quick search, then a long one)
  if(snodes(w)<=64){ vector<int> o; if(direct(str(w),p,q,o,12,6000)){ emit(w,o,T); return true; } }
  else return false;
  { vector<int> o; if(minconfWord(w,p,q,o)){ emit(w,o,T); return true; } }
  return false;
}
static void run(){
  string w; int p,q;
  while(cin>>w>>p>>q){
    bool ok=false; setWord(w);
    for(int tryn=0;tryn<4&&!ok;tryn++){ budget=200000+20L*w.size(); ok=solve(Seg{0,(int)w.size(),false},p,q,Tr{{0,0},1}); if(!ok){ memo.clear(); bm.clear(); } }
    if(ok){ string s="OK"; for(long x:OUT){ s+=' '; s+=to_string(x);} puts(s.c_str()); } else puts("FAIL");
    fflush(stdout);
  }
}
static void* th(void*){ run(); return 0; }
int main(){
  pthread_attr_t a; pthread_attr_init(&a); pthread_attr_setstacksize(&a,1ull<<30); pthread_t t; pthread_create(&t,&a,th,0); pthread_join(t,0);
}
