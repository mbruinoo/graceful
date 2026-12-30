// Finishing with a reserve: number the core loosely, then finish exactly once.
// reserve KIND FAMILY n r RULE trees cores seed [seconds]
//   KIND   leaf | path2 | pend (one bare pendant path of r nodes) | inner (one inner bare path of r nodes)
//   FAMILY random | spider3 | spider2 | spidersq | comb | dprime | tower | path
//   RULE   lf (longest edge first) | lfm (longest first, leaving some middle lengths on purpose) | lfg (lfm, and a long length the core cannot take goes to a reserve leaf at once; leaf reserve only) | uni (uniform)
// One output line: trees holding a reserve of size r, trees finished, cores tried, built, killed by parity, by transport, unfinished
#include <bits/stdc++.h>
using namespace std;
mt19937_64 rng;
int rnd(int k){ return (int)(rng()%k); }
struct Tree{ int n; vector<vector<int>> a; Tree(int n):n(n),a(n){} void e(int u,int v){a[u].push_back(v);a[v].push_back(u);} };

Tree spider(vector<int> legs){ int n=1; for(int l:legs)n+=l; Tree t(n); int k=1; for(int l:legs){int p=0; for(int i=0;i<l;i++){t.e(p,k);p=k++;}} return t; }
Tree make(const string&f,int n){
  if(f=="random"&&getenv("PLANTN")){ int s=atoi(getenv("PLANTN")); Tree b=make("path",2); unsetenv("PLANTN"); b=make("random",n-s); setenv("PLANTN",to_string(s).c_str(),1); Tree t(n); for(int u=0;u<b.n;u++)for(int v:b.a[u])if(u<v)t.e(u,v); for(int i=0;i<s;i++)t.e(0,b.n+i); return t; }
  if(f=="random"){ Tree t(n); vector<int>s(n-2),d(n,1); for(int&x:s){x=rnd(n);d[x]++;}
    priority_queue<int,vector<int>,greater<int>>q; for(int i=0;i<n;i++)if(d[i]==1)q.push(i);
    for(int x:s){int l=q.top();q.pop(); t.e(l,x); if(--d[x]==1)q.push(x);} int u=q.top();q.pop(); t.e(u,q.top()); return t; }
  if(f=="spider2"||f=="spider3"||f=="spidersq"){ int L=f=="spider2"?2:f=="spider3"?3:max(2,(int)lround(sqrt((double)n))); return spider(vector<int>((n-1)/L,L)); }
  if(f=="comb"){ int s=(n+1)/2; int N=2*s-1; Tree t(N); for(int i=1;i<s;i++){t.e(i-1,i); t.e(i,s+i-1);} return t; }
  if(f=="dprime"){ int L=n/3; int a=(n-L)/2, b=n-L-a; Tree t(n); for(int i=1;i<L;i++)t.e(i-1,i); int k=L; for(int i=0;i<a;i++)t.e(0,k++); for(int i=0;i<b;i++)t.e(L-1,k++); return t; }
  if(f=="tower") return spider({n-9,7,1});
  Tree t(n); for(int i=1;i<n;i++)t.e(i-1,i); return t;
}

// ---- reserve choice: returns false if the tree does not hold a reserve of size r
struct Res{ vector<char> in; vector<pair<int,int>> leaves; vector<array<int,3>> p2; vector<int> path; int p=-1,q=-1; int freeN=0; };
bool choose(const Tree&t,const string&kind,int r,Res&R){
  int n=t.n; R=Res(); R.in.assign(n,0); vector<int>ord(n); iota(ord.begin(),ord.end(),0); shuffle(ord.begin(),ord.end(),rng);
  auto deg=[&](int v){return (int)t.a[v].size();};
  if(kind=="leaf"){ if(getenv("PLANTN")){ int s=atoi(getenv("PLANTN")); stable_partition(ord.begin(),ord.end(),[&](int v){return v>=n-s;}); }
    for(int v:ord){ if((int)R.leaves.size()==r)break; if(deg(v)!=1)continue; int p=t.a[v][0]; if(R.in[p])continue; R.in[v]=1; R.leaves.push_back({v,p}); }
    R.freeN=r; return (int)R.leaves.size()==r && r<=n-2; }
  if(kind=="path2"){ for(int y:ord){ if((int)R.p2.size()==r)break; if(deg(y)!=1)continue; int x=t.a[y][0]; if(deg(x)!=2||R.in[x]||R.in[y])continue;
      int p=t.a[x][0]==y?t.a[x][1]:t.a[x][0]; if(R.in[p]||deg(p)==1)continue; R.in[x]=R.in[y]=1; R.p2.push_back({p,x,y}); }
    R.freeN=2*r; return (int)R.p2.size()==r && 2*r<=n-2; }
  // bare paths
  if(r>n-2) return false;
  for(int s:ord){
    if(kind=="pend"){ if(deg(s)!=1)continue; vector<int>w={s}; int prev=-1,c=s;
      while((int)w.size()<r){ int nx=-1; for(int u:t.a[c])if(u!=prev)nx=u; if(nx<0||deg(nx)!=2)break; prev=c;c=nx;w.push_back(c);}
      if((int)w.size()<r)continue; int p=-1; for(int u:t.a[c])if(u!=prev)p=u; if(p<0)continue;
      reverse(w.begin(),w.end()); R.path=w; R.p=p; }
    else { if(deg(s)!=2)continue; vector<int>w={s}; // inner: walk one way from a random degree-2 node
      int prev=t.a[s][0],c=s; while((int)w.size()<r){ int nx=t.a[c][0]==prev?t.a[c][1]:t.a[c][0]; if(deg(nx)!=2)break; prev=c;c=nx;w.push_back(c);}
      if((int)w.size()<r)continue; int q=t.a[c][0]==prev?t.a[c][1]:t.a[c][0]; if(r==1){q=t.a[s][1];} int p=t.a[s][0];
      R.path=w; R.p=p; R.q=q; }
    for(int v:R.path)R.in[v]=1; R.freeN=r; return true;
  }
  return false;
}

// ---- core numbering
struct Core{ int n; vector<int>f; vector<char>used,len; // used[x], len[d]
  vector<int>F,D; };
bool buildCore(const Tree&t,const Res&R,const string&rule,Core&C,vector<pair<int,int>>*left){
  int n=t.n; C.n=n; C.f.assign(n,-1); C.used.assign(n,0); C.len.assign(n,0);
  vector<int>ord,par(n,-1),roots; vector<char>seen(n,0); vector<int>s(n); iota(s.begin(),s.end(),0); shuffle(s.begin(),s.end(),rng);
  for(int v:s){ if(R.in[v]||seen[v])continue; // BFS-like random order over one component
    roots.push_back(v); vector<int>fr={v}; seen[v]=1;
    while(!fr.empty()){ int i=rnd(fr.size()); int u=fr[i]; fr[i]=fr.back(); fr.pop_back(); ord.push_back(u);
      for(int w:t.a[u]) if(!R.in[w]&&!seen[w]){seen[w]=1;par[w]=u;fr.push_back(w);} } }
  int core=ord.size(), edges=core-(int)roots.size();
  auto put=[&](int v,int x){ C.f[v]=x; C.used[x]=1; };
  if(getenv("SINKD")&&left&&!left->empty()&&roots.size()==1){ // designed sink: s values left unused both as numbers and as lengths
    vector<int>c(n,0); for(auto&l:*left)c[l.second]++; int v=max_element(c.begin(),c.end())-c.begin(); roots[0]=v;
    vector<int>S; for(int y=max(1,n/8);y<=n/2;y++)S.push_back(y); shuffle(S.begin(),S.end(),rng); int m=min<int>(c[v],S.size()),done=0;
    for(int i=0;i<(int)left->size()&&done<m;){ if((*left)[i].second==v){ int y=S[done++]; C.used[y]=1; C.len[y]=1; C.f[(*left)[i].first]=y; (*left)[i]=left->back(); left->pop_back(); } else i++; }
  }
  if(rule=="lf"||rule=="lfm"||rule=="lfg"){
    bool sink=(getenv("SINK")||getenv("SINKD"))&&left&&!left->empty()&&roots.size()==1;
    if(sink){ vector<int>c(n,0); for(auto&l:*left)c[l.second]++; roots[0]=max_element(c.begin(),c.end())-c.begin(); }
    for(size_t i=0;i<roots.size();i++){ int x; if(i==0) x= sink?0:rnd(2)?0:n-1; else do x=rnd(n); while(C.used[x]); put(roots[i],x); }
    vector<pair<int,int>>fr; for(int v:roots) for(int w:t.a[v]) if(!R.in[w]) fr.push_back({v,w});
    int placed=0; vector<pair<int,int>>cand;
    int budget=n-1-edges; for(int d=1;d<n;d++)budget-=C.len[d]; double share=getenv("SHARE")?atof(getenv("SHARE")):0.8; double TOP=getenv("TOP")?atof(getenv("TOP")):0.6; int spread=(int)(share*budget);
    for(int d=n-1;d>=1&&placed<edges;d--){ cand.clear(); if(C.len[d])continue; // already kept for the sink
      if(rule!="lf"&&d<=TOP*n&&spread>0&&rnd(d)<spread){spread--;budget--;continue;}
      for(int i=0;i<(int)fr.size();i++){ int x=C.f[fr[i].first]; if(x+d<n&&!C.used[x+d])cand.push_back({i,x+d}); if(x-d>=0&&!C.used[x-d])cand.push_back({i,x-d}); }
      if(cand.empty()){ // lfg: a long length the core cannot take goes to a reserve leaf now, not at the end
        if(rule=="lfg"&&left&&d>TOP*n){ vector<pair<int,int>>lc; for(int i=0;i<(int)left->size();i++){ int x=C.f[(*left)[i].second]; if(x<0)continue; if(x+d<n&&!C.used[x+d])lc.push_back({i,x+d}); if(x-d>=0&&!C.used[x-d])lc.push_back({i,x-d}); }
          if(!lc.empty()){ auto z=lc[rnd(lc.size())]; put((*left)[z.first].first,z.second); C.len[d]=1; (*left)[z.first]=left->back(); left->pop_back(); } }
        continue; }
      auto c=cand[rnd(cand.size())]; int u=fr[c.first].first,w=fr[c.first].second;
      fr[c.first]=fr.back(); fr.pop_back(); put(w,c.second); C.len[d]=1; placed++;
      for(int y:t.a[w]) if(y!=u&&!R.in[y]) fr.push_back({w,y}); }
    if(placed<edges) return false;
  } else {
    vector<int>cand;
    for(int v:ord){ cand.clear(); int p=par[v];
      for(int x=0;x<n;x++) if(!C.used[x] && (p<0 || !C.len[abs(x-C.f[p])])) cand.push_back(x);
      if(cand.empty())return false; int x=cand[rnd(cand.size())];
      put(v,x); if(p>=0)C.len[abs(x-C.f[p])]=1; }
  }
  C.F.clear(); C.D.clear(); for(int x=0;x<n;x++)if(!C.used[x])C.F.push_back(x); for(int d=1;d<n;d++)if(!C.len[d])C.D.push_back(d);
  return true;
}
// ---- the finish: the reserve's nodes get exactly the free numbers, its edges exactly the missing lengths
struct Fin{ vector<int>node; vector<pair<int,int>>edge; vector<vector<int>>inc; };
Fin finEdges(const Tree&t,const vector<char>&in){ Fin F; F.inc.resize(t.n);
  for(int u=0;u<t.n;u++){ if(in[u])F.node.push_back(u); for(int v:t.a[u]) if(u<v&&(in[u]||in[v])){ F.inc[u].push_back(F.edge.size()); F.inc[v].push_back(F.edge.size()); F.edge.push_back({u,v}); } } return F; }
double now(){ return chrono::duration<double>(chrono::steady_clock::now().time_since_epoch()).count(); }
// parity: every graceful numbering has sum of lengths = sum of degree*number (mod 2). Fixed by the core when
// every reserve node has odd degree (leaves).
bool parityBad(const Tree&t,const Fin&F,const Core&C){ long s=0; for(int d:C.D)s+=d; for(int x:C.F)s+=x;
  for(int u:F.node) if(t.a[u].size()%2==0) return false;
  for(auto&e:F.edge){ if(C.f[e.first]>=0)s+=C.f[e.first]; if(C.f[e.second]>=0)s+=C.f[e.second]; } return s&1; }
// transport: leaves only. Sum of missing lengths lies between the cheapest and dearest pairing of parents and free numbers.
bool transportBad(const Fin&F,const Core&C){ vector<int>P; for(auto&e:F.edge)P.push_back(C.f[e.first]<0?C.f[e.second]:C.f[e.first]); sort(P.begin(),P.end());
  long lo=0,hi=0,s=0; int r=P.size(); for(int i=0;i<r;i++){ lo+=abs(C.F[i]-P[i]); hi+=abs(C.F[i]-P[r-1-i]); } for(int d:C.D)s+=d; return s<lo||s>hi; }
// one bare path: depth-first threading through all the free numbers, fewest onward moves first, restarts
int thread_(const Core&C,int p,int q,int k,double deadline){
  int n=C.n; vector<char>fr(C.F.size(),1),dm(n,0),bit(n,0); for(int d:C.D)dm[d]=1; long nodes=0,cap=0;
  vector<int>order(C.F.size()); iota(order.begin(),order.end(),0);
  function<int(int,int)> go=[&](int cur,int left)->int{
    if(!left){ if(q<0)return 1; return dm[abs(cur-q)]?1:0; }
    if(++nodes>cap)return 2;
    if(C.F.size()<64||nodes%8==0){ // every missing length still needs a pair among the numbers still open
      vector<int>v={cur}; if(q>=0)v.push_back(q); for(size_t i=0;i<C.F.size();i++)if(fr[i])v.push_back(C.F[i]);
      bit.assign(n,0); for(int x:v)bit[x]=1; for(int d:C.D) if(dm[d]){ bool ok=0; for(int x:v) if(x+d<n&&bit[x+d]){ok=1;break;} if(!ok)return 0; } }
    vector<pair<int,int>>c; for(int i:order)if(fr[i]&&dm[abs(C.F[i]-cur)])c.push_back({0,i});
    for(auto&z:c){ int x=C.F[z.second],deg=0; for(size_t j=0;j<C.F.size();j++) if((int)j!=z.second&&fr[j]&&dm[abs(C.F[j]-x)]&&abs(C.F[j]-x)!=abs(x-cur))deg++; z.first=deg*4+rnd(4); }
    sort(c.begin(),c.end()); int capped=0;
    for(auto&z:c){ int i=z.second,x=C.F[i],d=abs(x-cur); fr[i]=0;dm[d]=0; int res=go(x,left-1); fr[i]=1;dm[d]=1; if(res==1)return 1; if(res==2){capped=1; if(nodes>cap)break;} }
    return capped?2:0; };
  for(int rs=0;rs<6;rs++){ shuffle(order.begin(),order.end(),rng); nodes=0; cap=rs<4?min(2000L,400000L/k+k):min(20000L,4000000L/k+k); int res=go(p,k); if(res!=2)return res; if(now()>deadline)break; }
  return 2;
}
// ---- exact cover (dancing links, smallest column first)
struct DLX{ vector<int>L,Rr,U,D,col,size,rowid,sol; long nodes=0,cap=0;
  DLX(int c){ for(int i=0;i<=c;i++){L.push_back(i-1);Rr.push_back(i+1);U.push_back(i);D.push_back(i);col.push_back(i);rowid.push_back(-1);} L[0]=c;Rr[c]=0; size.assign(c+1,0); }
  void row(int id,const vector<int>&v){ int first=U.size(),w=v.size(); for(int i=0;i<w;i++){ int c=v[i]+1,k=U.size(); col.push_back(c); rowid.push_back(id); U.push_back(U[c]); D.push_back(c); D[U[c]]=k; U[c]=k; size[c]++; L.push_back(i?k-1:first+w-1); Rr.push_back(i<w-1?k+1:first); } }
  void cover(int c){ L[Rr[c]]=L[c];Rr[L[c]]=Rr[c]; for(int i=D[c];i!=c;i=D[i])for(int j=Rr[i];j!=i;j=Rr[j]){U[D[j]]=U[j];D[U[j]]=D[j];size[col[j]]--;} }
  void uncover(int c){ for(int i=U[c];i!=c;i=U[i])for(int j=L[i];j!=i;j=L[j]){size[col[j]]++;U[D[j]]=j;D[U[j]]=j;} L[Rr[c]]=c;Rr[L[c]]=c; }
  bool go(){ if(Rr[0]==0)return true; if(++nodes>cap)return false; int c=Rr[0]; for(int j=Rr[c];j;j=Rr[j]){ if(size[j]<size[c])c=j; if(!size[c])return false; } if(!size[c])return false;
    cover(c); bool res=false; for(int i=D[c];i!=c&&!res&&nodes<=cap;i=D[i]){ for(int j=Rr[i];j!=i;j=Rr[j])cover(col[j]); res=go(); if(res)sol.push_back(rowid[i]); for(int j=L[i];j!=i;j=L[j])uncover(col[j]); } uncover(c); return res; }
};
// Leaves and pendant 2-paths. A row = one reserve piece with its free numbers and missing lengths.
// Keep a large partial packing; release the unplaced pieces plus a random block and cover that exactly (DLX).
// Returns 1 finished, 0 proved impossible (some item has no row), 2 gave up.
int repair(int slots,int cols,const vector<vector<int>>&rows,int block,double deadline){
  vector<char>has(cols,0); for(auto&r:rows)for(int c:r)has[c]=1; for(char h:has)if(!h)return 0;
  vector<vector<int>>o(slots); for(int i=0;i<(int)rows.size();i++)o[rows[i][0]].push_back(i);
  vector<int>ch(slots,-1),own(cols,-1);
  auto drop=[&](int s){ for(int c:rows[ch[s]])own[c]=-1; ch[s]=-1; };
  auto put=[&](int i){ int s=rows[i][0]; ch[s]=i; for(int c:rows[i])own[c]=s; };
  auto fits=[&](int i){ for(size_t j=1;j<rows[i].size();j++)if(own[rows[i][j]]>=0)return false; return true; };
  for(long it=0;;it++){
    vector<int>open; for(int s=0;s<slots;s++)if(ch[s]<0)open.push_back(s); shuffle(open.begin(),open.end(),rng);
    for(int s:open){ vector<int>c; for(int i:o[s])if(fits(i))c.push_back(i); if(!c.empty())put(c[rnd(c.size())]); }
    open.clear(); vector<int>shut; for(int s=0;s<slots;s++)(ch[s]<0?open:shut).push_back(s);
    if(open.empty())return 1;
    if(it%8==0&&now()>deadline)return 2;
    shuffle(shut.begin(),shut.end(),rng); vector<int>blk=open,old; int take=min<int>(shut.size(),block);
    for(int i=0;i<take;i++){ int s=shut[i]; old.push_back(ch[s]); drop(s); blk.push_back(s); }
    vector<int>cid(cols,-1); int nc=blk.size(); for(int i=0;i<(int)blk.size();i++)cid[blk[i]]=i; for(int c=slots;c<cols;c++)if(own[c]<0)cid[c]=nc++;
    vector<int>sub; for(int s:blk)for(int i:o[s]){ bool ok=1; for(size_t j=1;j<rows[i].size();j++)if(own[rows[i][j]]>=0){ok=0;break;} if(ok)sub.push_back(i); }
    shuffle(sub.begin(),sub.end(),rng);
    DLX X(nc); vector<int>v; for(int i:sub){ v.clear(); for(int c:rows[i])v.push_back(cid[c]); X.row(i,v); }
    X.cap=4*blk.size()+400; bool done=X.go();
    if(done&&X.sol.size()==blk.size()){ for(int i:X.sol)put(i); return 1; }
    for(int i:old)put(i);
    for(int t=0;t<3;t++){ vector<int>op; for(int s=0;s<slots;s++)if(ch[s]<0)op.push_back(s); if(op.empty())return 1; int s=op[rnd(op.size())]; if(o[s].empty())return 0;
      int best=1<<30; vector<int>c; for(int i:o[s]){ int a=-1,n=0; for(size_t j=1;j<rows[i].size();j++){ int w=own[rows[i][j]]; if(w>=0&&w!=a){n++;a=w;} } if(n<best){best=n;c.clear();} if(n==best)c.push_back(i); }
      int i=c[rnd(c.size())]; for(size_t j=1;j<rows[i].size();j++){ int w=own[rows[i][j]]; if(w>=0)drop(w); } put(i); }
  }
}
int finish(const Tree&t,const Fin&F,const Core&C,const string&kind,const Res&R,double deadline){
  int n=C.n; vector<int>di(n,-1); for(size_t i=0;i<C.D.size();i++)di[C.D[i]]=i; vector<vector<int>>rows;
  if(kind=="leaf"){ int r=R.leaves.size(); if(!r)return 1;
    for(int i=0;i<r;i++){ int p=C.f[R.leaves[i].second]; for(int j=0;j<r;j++){ int d=abs(C.F[j]-p); if(di[d]>=0)rows.push_back({i,r+j,2*r+di[d]}); } }
    return repair(r,3*r,rows,(int)(2.4*sqrt((double)n)),deadline); }
  if(kind=="path2"){ int k=R.p2.size(),m=2*k;
    for(int i=0;i<k;i++){ int p=C.f[R.p2[i][0]]; for(int a=0;a<m;a++){ int d1=abs(C.F[a]-p); if(di[d1]<0)continue; for(int b=0;b<m;b++){ if(a==b)continue; int d2=abs(C.F[a]-C.F[b]); if(di[d2]<0||d2==d1)continue;
          rows.push_back({i,k+a,k+b,k+m+di[d1],k+m+di[d2]}); if(rows.size()>3000000)return 2; } } }
    return repair(k,k+2*m,rows,40,deadline); }
  return thread_(C,C.f[R.p],kind=="inner"?C.f[R.q]:-1,R.path.size(),deadline);
}
int old_main(int argc,char**argv){
  if(argc<9){fprintf(stderr,"reserve KIND FAMILY n r RULE trees cores seed [seconds per cell, default 60]\n");return 1;}
  string kind=argv[1],fam=argv[2],rule=argv[5]; int n=atoi(argv[3]),r=atoi(argv[4]),trees=atoi(argv[6]),cores=atoi(argv[7]); rng.seed(atoi(argv[8])*7919+n*31+r);
  double secs=argc>9?atof(argv[9]):60, budget=secs/max(1,trees);
  const double PER=getenv("PER")?atof(getenv("PER")):1.0; int have=0,solved=0; long leftSum=0,dead=0,tried=0,built=0,par=0,tra=0,gave=0;
  for(int T=0;T<trees;T++){
    Tree t=make(fam,n); Res R; bool ok=false; for(int a=0;a<20&&!ok;a++){ if(a&&fam=="random")t=make(fam,n); ok=choose(t,kind,r,R);} if(!ok)continue; have++;
    Fin F=finEdges(t,R.in); Res R2=R; Core C; int good=0; double t0=now();
    for(long c=0;good<cores;c++){ if(now()-t0>budget)break; tried++; R2=R; if(!buildCore(t,R,rule,C,&R2.leaves))continue; leftSum+=R2.leaves.size(); R2.freeN=R2.leaves.size(); built++;
      Fin F2=F; if(rule=="lfg"&&kind=="leaf"){ vector<char>in(t.n,0); for(auto&l:R2.leaves)in[l.first]=1; F2=finEdges(t,in); }
      if(parityBad(t,F2,C)){par++;continue;}
      if(kind=="leaf"&&transportBad(F2,C)){tra++;continue;}
      good++; int res=finish(t,F2,C,kind,R2,min(t0+budget,now()+PER)); if(res==1){solved++;break;} if(res==0)dead++; else gave++; }
  }
  printf("%s %s %d %d %s have %d solved %d tried %ld built %ld parity %ld transport %ld impossible %ld unfinished %ld left %ld\n",kind.c_str(),fam.c_str(),n,r,rule.c_str(),have,solved,tried,built,par,tra,dead,gave,built?leftSum/built:0);
}
// The finisher: every reserve piece (leaf or short path) is a slot; a row is one way to number it (residues for its
// nodes and edges). Residue classes are columns with a capacity (what the core left over). Ejection chains: put an
// unplaced piece on its cheapest row and throw out what no longer fits; classes fought over gain weight.
struct Row{ int w; int c[7]; };
int eject(const vector<vector<Row>>&o,vector<int>cap,double deadline,vector<int>&ch){
  int slots=o.size(),cols=cap.size(); vector<vector<int>>own(cols); ch.assign(slots,-1); vector<int>open(slots),wt(cols,1); iota(open.begin(),open.end(),0);
  vector<vector<long>>gone(slots); for(int s=0;s<slots;s++){ if(o[s].empty())return 0; gone[s].assign(o[s].size(),0); }
  auto drop=[&](int s){ const Row&r=o[s][ch[s]]; for(int j=0;j<r.w;j++){ auto&v=own[r.c[j]]; auto p=find(v.begin(),v.end(),s); *p=v.back(); v.pop_back(); } gone[s][ch[s]]=0; ch[s]=-1; open.push_back(s); };
  for(long it=1;;it++){
    if(open.empty())return 1; if(it%512==0&&now()>deadline)return 2;
    int oi=rnd(open.size()),s=open[oi]; int R=o[s].size(); long best=LONG_MAX; int nb=0,pick=-1;
    int look=min(R,600),start=R>look?rnd(R):0;
    for(int z=0;z<look;z++){ int i=(start+z)%R; const Row&r=o[s][i]; long c=gone[s][i]>it?1000:0;
      for(int j=0;j<r.w&&c<=best;j++){ int col=r.c[j],need=1; for(int l=0;l<j;l++)if(r.c[l]==col)need++; if((int)own[col].size()+need>cap[col])c+=wt[col]; }
      if(c<best){best=c;nb=1;pick=i;} else if(c==best&&rnd(++nb)==0)pick=i; }
    if(rnd(100)==0)pick=rnd(R);
    open[oi]=open.back(); open.pop_back();
    const Row&r=o[s][pick];
    for(int j=0;j<r.w;j++){ int col=r.c[j]; while((int)own[col].size()>=cap[col]){ int w=-1,no=0; for(int u:own[col])if(u!=s&&rnd(++no)==0)w=u; int old=ch[w]; wt[col]++; drop(w); gone[w][old]=it+10+rnd(20); } own[col].push_back(s); }
    ch[s]=pick;
    if(it%(50L*slots)==0) for(int&w:wt)w=(w+1)/2;
  }
}
// Lead: the EXACT finish of src/reserve (leaf reserve, rule lfg), its finisher against the ejection finisher on the same cores.
// exact_ej n r cores seed
int main(int argc,char**argv){
  int n=atoi(argv[1]),r=atoi(argv[2]),want=atoi(argv[3]); rng.seed(atoi(argv[4])*7919+n*31+r);
  int good=0,cov=0,ejs=0;
  for(long tries=0;good<want&&tries<200*want;tries++){
    Tree t=make("random",n); Res R; if(!choose(t,"leaf",r,R))continue; Res R2=R; Core C; if(!buildCore(t,R,"lfg",C,&R2.leaves))continue;
    vector<char>in(n,0); for(auto&l:R2.leaves)in[l.first]=1; Fin F=finEdges(t,in); if(parityBad(t,F,C)||transportBad(F,C))continue; good++;
    cov+=finish(t,F,C,"leaf",R2,now()+1.0)==1;
    int q=R2.leaves.size(); if(!q){ejs++;continue;} vector<int>di(n,-1); for(size_t i=0;i<C.D.size();i++)di[C.D[i]]=i;
    vector<vector<Row>>o(q); for(int i=0;i<q;i++){ int p=C.f[R2.leaves[i].second]; for(int j=0;j<q;j++){ int d=abs(C.F[j]-p); if(di[d]>=0)o[i].push_back(Row{2,{j,q+di[d]}}); } }
    vector<int>ch; ejs+=eject(o,vector<int>(2*q,1),now()+1.0,ch)==1;
  }
  printf("n %d r %d cores %d cover %d eject %d\n",n,r,good,cov,ejs);
}
