// Finishing with a reserve, asked only modulo k (k-gracious counts).
// modk KIND FAMILY n k r RULE trials seed [steps]
//  KIND leaf (r leaves) | path2 (pendant 2-node paths) | bare3 (disjoint bare paths of 3 nodes, inner or pendant); r = reserve NODES
//  FAMILY random | comb | spidersq | spider2 | spider3
//  RULE q (value drawn with weight freeNodes*freeLengths) | b (heaviest such weight, ties at random)
// Node x has a value mod k; edge length = x(top)-x(bottom) mod k. Quotas: 0..m and 1..m mod k (m = n-1).
// Output: trials, trees holding the reserve, cores built, cores finished.
#include <bits/stdc++.h>
using namespace std;
mt19937_64 rng(1);
int rnd(int k){ return (int)(rng()%k); }
struct Tree{ int n; vector<vector<int>> a; vector<int> col; Tree(int n=0):n(n),a(n){} void e(int u,int v){a[u].push_back(v);a[v].push_back(u);} };
Tree spider(int L,int legs){ Tree t(1+L*legs); int k=1; for(int i=0;i<legs;i++){int p=0; for(int j=0;j<L;j++){t.e(p,k);p=k++;}} return t; }
Tree make(const string&f,int n){
  Tree t;
  if(f=="random"){ t=Tree(n); vector<int>s(n-2),d(n,1); for(int&x:s){x=rnd(n);d[x]++;}
    priority_queue<int,vector<int>,greater<int>>q; for(int i=0;i<n;i++)if(d[i]==1)q.push(i);
    for(int x:s){int l=q.top();q.pop(); t.e(l,x); if(--d[x]==1)q.push(x);} int u=q.top();q.pop(); t.e(u,q.top()); }
  else if(f=="comb"){ int s=n/2; t=Tree(2*s); for(int i=1;i<s;i++)t.e(i-1,i); for(int i=0;i<s;i++)t.e(i,s+i); }
  else { int L=f=="spider2"?2:f=="spider3"?3:max(2,(int)lround(sqrt((double)n))); t=spider(L,(n-1)/L); }
  t.col.assign(t.n,0); t.col[0]=1; vector<int>st={0}; while(!st.empty()){int u=st.back();st.pop_back(); for(int v:t.a[u])if(!t.col[v]){t.col[v]=-t.col[u];st.push_back(v);}}
  return t;
}
// reserve of exactly r nodes (bare3/path2: whole pieces only, so r is rounded down to a multiple)
int choose(const Tree&t,const string&kind,int r,vector<char>&in){
  int n=t.n,have=0; in.assign(n,0); vector<int>ord(n); iota(ord.begin(),ord.end(),0); shuffle(ord.begin(),ord.end(),rng);
  auto deg=[&](int v){return (int)t.a[v].size();};
  auto clear=[&](int v){ if(in[v])return false; for(int u:t.a[v])if(in[u])return false; return true; };
  if(kind=="leaf"){ for(int v:ord){ if(have==r)break; if(deg(v)==1&&!in[t.a[v][0]]){in[v]=1;have++;} } return have==r?have:-1; }
  if(kind=="path2"){ int want=r/2*2; for(int y:ord){ if(have==want)break; if(deg(y)!=1)continue; int x=t.a[y][0]; if(deg(x)!=2||!clear(x)||!clear(y))continue; in[x]=in[y]=1; have+=2; } return have==want&&want?have:-1; }
  int want=r/3*3; for(int y:ord){ if(have==want)break; if(deg(y)!=2)continue; int x=t.a[y][0],z=t.a[y][1]; if(deg(x)>2||deg(z)>2)continue; if(!clear(x)||!clear(y)||!clear(z))continue; in[x]=in[y]=in[z]=1; have+=3; }
  return have==want&&want?have:-1;
}
double now(){ return chrono::duration<double>(chrono::steady_clock::now().time_since_epoch()).count(); }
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
int main(int argc,char**argv){
  if(argc<9){fprintf(stderr,"modk KIND FAMILY n k r RULE trials seed [steps per node]\n");return 1;}
  string kind=argv[1],fam=argv[2],rule=argv[6]; int n0=atoi(argv[3]),k=atoi(argv[4]),r=atoi(argv[5]),trials=atoi(argv[7]); rng.seed(atoi(argv[8])*7919+n0*31+k*977+r);
  long SPN=argc>9?atol(argv[9]):3000;
  int held=0,built=0,solved=0,viaCover=0; long rej=0,cores=0;
  for(int T=0;T<trials;T++){
    Tree t=make(fam,n0); int n=t.n,m=n-1; vector<char>in; int got=choose(t,kind,r,in); if(got<0)continue; held++;
    int again=0;
    retry:
    vector<int>N(k,0),M(k,0); for(int i=0;i<=m;i++)N[i%k]++; for(int i=1;i<=m;i++)M[i%k]++;
    // core: grow each component in random frontier order
    vector<int>x(n,-1),par(n,-1); vector<char>seen(n,0); vector<int>s(n); iota(s.begin(),s.end(),0); shuffle(s.begin(),s.end(),rng);
    bool ok=true; vector<long long>w(k);
    for(int root:s){ if(!ok)break; if(in[root]||seen[root])continue; vector<int>fr={root}; seen[root]=1;
      while(!fr.empty()&&ok){ int i=rnd(fr.size()); int u=fr[i]; fr[i]=fr.back(); fr.pop_back(); int p=par[u];
        long long tot=0,best=0; int nb=0,pick=-1;
        for(int v=0;v<k;v++){ long long ww=N[v]; if(p>=0&&ww) ww*=M[(t.col[u]*(v-x[p])%k+k)%k]; w[v]=ww; tot+=ww; if(ww>best){best=ww;nb=0;} if(ww==best&&ww&&rnd(++nb)==0)pick=v; }
        if(!tot){ok=false;break;}
        if(rule=="q"){ long long z=rng()%tot; for(pick=0;;pick++){ if(z<w[pick])break; z-=w[pick]; } }
        // length 0 (mod k) needs two equal values, which a finish can rarely supply when k is near m: the core takes it early
        if(p>=0&&k>m/8&&M[0]&&N[x[p]]) pick=x[p];
        x[u]=pick; N[pick]--; if(p>=0)M[(t.col[u]*(pick-x[p])%k+k)%k]--;
        for(int v:t.a[u])if(!in[v]&&!seen[v]){seen[v]=1;par[v]=u;fr.push_back(v);} } }
    if(!ok){ if(++again<20)goto retry; continue; }
    // sum condition: sum of all lengths = sum of (signed degree)*value (mod k); test what the finish cannot change
    { cores++; long g=k,w0=LONG_MIN,rhs=0; for(int u=0;u<n;u++){ long w=t.col[u]*(long)t.a[u].size(); if(in[u]){ if(w0==LONG_MIN)w0=w; g=std::gcd(g,labs(w-w0)); } else rhs=(rhs+w*x[u])%k; }
      for(int v=0;v<k;v++)rhs=(rhs+w0*(long)v*N[v])%k; long S=(long)m*(m+1)/2%k;
      if(((S-rhs)%g+g)%g){ rej++; if(++again<20)goto retry; continue; } }
    built++;
    // finish: swap values among reserve nodes until the length counts are exact (min-conflicts)
    vector<int>R; for(int u=0;u<n;u++)if(in[u])R.push_back(u); int q=R.size();
    { vector<int>F; for(int v=0;v<k;v++)for(int c=0;c<N[v];c++)F.push_back(v); shuffle(F.begin(),F.end(),rng); for(int i=0;i<q;i++)x[R[i]]=F[i]; }
    // leaf reserve: exact-cover repair (as src/reserve), one column per leaf, per free number copy, per missing length copy
    if(kind=="leaf"){ vector<int>F,D; for(int v=0;v<k;v++){ for(int c=0;c<N[v];c++)F.push_back(v); for(int c=0;c<M[v];c++)D.push_back(v); }
      vector<vector<int>>at(k); for(int l=0;l<q;l++)at[D[l]].push_back(l); vector<vector<int>>rows;
      for(int i=0;i<q;i++){ int u=R[i],p=t.a[u][0]; for(int j=0;j<q;j++){ int d=(t.col[u]*(F[j]-x[p])%k+k)%k; for(int l:at[d])rows.push_back({i,q+j,2*q+l}); } if(rows.size()>1500000)break; }
      if(rows.size()<=1500000){ shuffle(rows.begin(),rows.end(),rng);
        vector<pair<int,int>>dummy; int res=repair(q,3*q,rows,80,now()+3); if(res==1){solved++;viaCover++;continue;} if(res==0)continue; } }
    vector<pair<int,int>>E; vector<vector<int>>inc(n); for(int u=0;u<n;u++)for(int v:t.a[u]) if(u<v&&(in[u]||in[v])){ inc[u].push_back(E.size()); inc[v].push_back(E.size()); E.push_back(t.col[u]==1?make_pair(u,v):make_pair(v,u)); }
    auto len=[&](int e){ int d=(x[E[e].first]-x[E[e].second])%k; return d<0?d+k:d; };
    vector<int>ex=M; for(int &v:ex)v=-v; // ex[d] = used - allowed
    vector<int>cur(E.size()); for(size_t e=0;e<E.size();e++){cur[e]=len(e); ex[cur[e]]++;}
    long cost=0; for(int d=0;d<k;d++)cost+=abs(ex[d]);
    long steps=SPN*q+20000; vector<long>tabu(n,0); vector<int>bad;
    vector<int>touched,nl;
    auto trySwap=[&](int a,int b)->long{ // cost change, state left swapped
      swap(x[a],x[b]); touched=inc[a]; for(int e:inc[b]) if(find(inc[a].begin(),inc[a].end(),e)==inc[a].end())touched.push_back(e);
      long dc=0; nl.clear(); for(int e:touched){ int o=cur[e],z=len(e); dc-=abs(ex[o]); ex[o]--; dc+=abs(ex[o]); dc-=abs(ex[z]); ex[z]++; dc+=abs(ex[z]); nl.push_back(o); cur[e]=z; } return dc; };
    auto undo=[&](int a,int b){ swap(x[a],x[b]); for(int i=(int)touched.size()-1;i>=0;i--){ int e=touched[i],o=nl[i]; ex[cur[e]]--; ex[o]++; cur[e]=o; } };
    for(long it=0;it<steps&&cost>0;it++){
      // a: a reserve node on an over-used length
      int a=-1; for(int tr=0;tr<8&&a<0;tr++){ int e=rnd(E.size()); if(ex[cur[e]]>0){ a=in[E[e].first]?E[e].first:E[e].second; if(in[E[e].first]&&in[E[e].second]&&rnd(2))a=E[e].second; } }
      if(a<0)a=R[rnd(q)];
      int bestb=-1; long bd=LONG_MAX; int tries=min(q,24);
      for(int j=0;j<tries;j++){ int b=q<=24?R[j]:R[rnd(q)]; if(b==a||x[a]==x[b]||tabu[b]>it)continue; long dc=trySwap(a,b); undo(a,b); if(dc<bd||(dc==bd&&rnd(3)==0)){bd=dc;bestb=b;} }
      if(bestb>=0&&(bd<=0||rnd(50)==0)){ cost+=trySwap(a,bestb); tabu[a]=it+rnd(4); tabu[bestb]=it+rnd(4); }
      else if(rnd(20)==0){ int b=R[rnd(q)]; if(b!=a&&x[a]!=x[b]) cost+=trySwap(a,b); }
    }
    if(cost==0){ solved++;
      vector<int>cn(k,0),cl(k,0); for(int i=0;i<=m;i++)cn[i%k]++; for(int i=1;i<=m;i++)cl[i%k]++;
      for(int u=0;u<n;u++){cn[x[u]]--; for(int v:t.a[u])if(u<v){int a=t.col[u]==1?u:v,b=a==u?v:u; cl[((x[a]-x[b])%k+k)%k]--;}}
      for(int d=0;d<k;d++) if(cn[d]||cl[d]){fprintf(stderr,"BAD labelling\n");return 2;} }
  }
  printf("%s %s %d %d %d %s trials %d held %d built %d solved %d cores %ld sumrejected %ld\n",kind.c_str(),fam.c_str(),n0,k,r,rule.c_str(),trials,held,built,solved,cores,rej);
}
