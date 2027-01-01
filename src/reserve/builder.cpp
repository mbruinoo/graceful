// Rule-based builder: number everything but a reserve, then finish by swapping numbers inside the reserve only.
// No solver, no search of the core. See REPORT.md.
//   builder KIND n k trees [cores=40] [seed=1] [mode=auto|leaf|win|mix] [beta=0.4] [order=both|lfg|sweep|hub|hyb|uni]
// k = reserve edges (reserve pieces: leaves, bare pendant paths of 2 nodes, bare inner paths of 2 nodes).
// A fixed number of cores per tree; per core 30*(2000k+50000) swap proposals (env BM changes the 30).
// auto: cores alternate a leaf reserve and a mixed one. both: cores alternate the core rules
// lfg (longest length first) and sweep (node by node in tree order, longest free length).
//   builder file n k trees ...  : reads trees from stdin (one per line: parents of nodes 1..n-1)
#include <bits/stdc++.h>
using namespace std;
mt19937_64 rng(1);
static int rnd(int k){ return (int)(rng()%k); }
typedef vector<vector<int>> G;
static void E(G&a,int u,int v){a[u].push_back(v);a[v].push_back(u);}
G spider(const vector<int>&l){ int n=1; for(int x:l)n+=x; G a(n); int k=1; for(int x:l){int p=0; for(int i=0;i<x;i++){E(a,p,k);p=k++;}} return a; }
G make(const string&f,int n){
  G a(n);
  if(f=="random"){ vector<int>s(n-2),d(n,1); for(int&x:s){x=rnd(n);d[x]++;} priority_queue<int,vector<int>,greater<int>>q; for(int i=0;i<n;i++)if(d[i]==1)q.push(i);
    for(int x:s){int l=q.top();q.pop();E(a,l,x); if(--d[x]==1)q.push(x);} int u=q.top();q.pop();E(a,u,q.top()); return a; }
  if(f=="deg3"){ vector<int>open={0}; for(int v=1;v<n;v++){ int i=rnd(open.size()),p=open[i]; E(a,p,v); if(a[p].size()==3){open[i]=open.back();open.pop_back();} open.push_back(v);} return a; }
  if(f=="path"){ for(int i=1;i<n;i++)E(a,i-1,i); return a; }
  if(f=="spider3leg"){ int l=(n-1)/3; return spider({l,l,n-1-2*l}); }
  if(f=="legs2"||f=="legs3"||f=="sqrtlegs"){ int L=f=="legs2"?2:f=="legs3"?3:max(2,(int)lround(sqrt((double)n))); return spider(vector<int>((n-1)/L,L)); }
  if(f=="binary"){ for(int i=1;i<n;i++)E(a,(i-1)/2,i); return a; }
  if(f=="comb"){ int s=n/2; G b(2*s); for(int i=1;i<s;i++)E(b,i-1,i); for(int i=0;i<s;i++)E(b,i,s+i); return b; }
  if(f=="broom"){ int h=n/2; for(int i=1;i<h;i++)E(a,i-1,i); for(int i=h;i<n;i++)E(a,h-1,i); return a; }
  if(f=="hubs"){ for(int i=1;i<5;i++)E(a,i-1,i); for(int i=5;i<n;i++)E(a,rnd(5),i); return a; }
  fprintf(stderr,"kind?\n"); exit(1);
}
struct Piece{int type; int x,y;};                // 0 leaf x; 1 pendant path x-y (y the leaf); 2 inner path x-y
// ---------- reserve choice
bool choose(const G&a,int k,const string&mode,vector<char>&R){
  int n=a.size(); R.assign(n,0); vector<char>anchor(n,0); vector<Piece>c;
  auto d=[&](int v){return (int)a[v].size();};
  for(int v=0;v<n;v++){
    if(d(v)==1){ if(mode!="win")c.push_back({0,v,-1}); }
    if(d(v)==2) for(int w:a[v]){ if(d(w)==1){ c.push_back({1,v,w}); } else if(d(w)==2&&v<w){ c.push_back({2,v,w}); } }
  }
  shuffle(c.begin(),c.end(),rng);
  int have=0;
  // mix: pieces in random order, until k edges (never past k)
  for(auto&p:c){ if(have==k)break; if(mode=="leaf"&&p.type)continue;
    int cost=p.type+1; if(have+cost>k)continue;
    vector<int>nodes={p.x}; if(p.type)nodes.push_back(p.y);
    bool ok=1; for(int v:nodes) if(R[v]||anchor[v])ok=0; if(!ok)continue;
    vector<int>nb; for(int v:nodes)for(int w:a[v]) if(w!=p.x&&w!=p.y){ if(R[w])ok=0; nb.push_back(w);} if(!ok)continue;
    for(int v:nodes)R[v]=1; for(int w:nb)anchor[w]=1; have+=cost; }
  return have==k;
}
struct Stat{ long long cores=0,nocore=0,parity=0,stuck=0,ok=0; map<int,long long>miss; double longest=0; long long ld=0; };
// ---------- one core and one finish; returns true if graceful
bool attempt(const G&a,const vector<char>&R,double beta,const string&order,Stat&S){
  int n=a.size(),N=n-1; S.cores++;
  vector<int>f(n,-1); vector<char>used(n,0),len(n,0);
  int coreE=0,coreN=0; vector<pair<int,int>>CE,RE;
  for(int u=0;u<n;u++){ if(!R[u])coreN++; for(int v:a[u])if(u<v){ if(R[u]||R[v])RE.push_back({u,v}); else {CE.push_back({u,v});coreE++;} } }
  int k=RE.size(); // lengths left over
  auto put=[&](int v,int x){f[v]=x;used[x]=1;};
  // planned skips among lengths <= beta N
  vector<char>skip(n,0); { vector<int>c; for(int d=1;d<=max(1,(int)(beta*N));d++)c.push_back(d); shuffle(c.begin(),c.end(),rng); for(int i=0;i<k&&i<(int)c.size();i++)skip[c[i]]=1; }
  // marked numbers: a random spread set as large as the reserve, which the core avoids while it can
  vector<char>mark(n,0); if(getenv("MARK")){ int sz=0; for(int v=0;v<n;v++)sz+=R[v]; vector<int>c(n); iota(c.begin(),c.end(),0); shuffle(c.begin(),c.end(),rng); int got=0; double lo=getenv("LO")?atof(getenv("LO")):0.25; for(int x:c){ if(got==sz)break; if(x<lo*N||x>(1-lo)*N)continue; mark[x]=1; got++; } }
  int skipped=0,placed=0;
  vector<int>deg(n,0); for(auto&e:CE){deg[e.first]++;deg[e.second]++;}
  // which component of the core each node is in; a component is opened only once
  vector<int>comp(n,-1); { for(int v=0;v<n;v++)if(!R[v]&&comp[v]<0){ vector<int>st={v}; comp[v]=v; while(!st.empty()){int u=st.back();st.pop_back(); for(int w:a[u])if(!R[w]&&comp[w]<0){comp[w]=v;st.push_back(w);}} } }
  vector<char>op(n,0);
  vector<int>early(n,-1),elen; // reserve nodes given a long length while the core was being built
  if(order=="lfg"){
    // longest length first on the core; a few short lengths are left out on purpose; a long length that no core
    // edge can take goes at once to a reserve edge.
    vector<char>done(CE.size(),0),rdone(RE.size(),0);
    int root; do root=rnd(n); while(R[root]); for(int v=0;v<n;v++)if(!R[v]&&a[v].size()>4&&(a[root].size()<=4||a[v].size()>a[root].size()))root=v; // a busy node starts at an end
    put(root,rnd(2)?0:N); op[comp[root]]=1;
    double share=getenv("SHARE")?atof(getenv("SHARE")):0.6, top=getenv("TOP")?atof(getenv("TOP")):0.5; int spread=(int)(share*k);
    vector<pair<int,int>>cand;
    for(int d=N;d>=1&&placed<coreE;d--){
      if(d<=top*N&&spread>0&&rnd(d)<spread){spread--;continue;}
      cand.clear();
      for(int i=0;i<(int)CE.size();i++){ if(done[i])continue; int u=CE[i].first,v=CE[i].second; if((f[u]<0)==(f[v]<0))continue; if(f[u]<0)swap(u,v);
        if(f[u]+d<=N&&!used[f[u]+d])cand.push_back({i,f[u]+d}); if(f[u]-d>=0&&!used[f[u]-d])cand.push_back({i,f[u]-d}); }
      if(!cand.empty()){ auto c=cand[rnd(cand.size())]; int u=CE[c.first].first,v=CE[c.first].second; if(f[u]>=0)swap(u,v); put(u,c.second); done[c.first]=1; len[d]=1; placed++; continue; }
      // a component of the core not yet started
      vector<int>un; for(int i=0;i<(int)CE.size();i++) if(!done[i]&&f[CE[i].first]<0&&f[CE[i].second]<0&&!op[comp[CE[i].first]])un.push_back(i);
      if(!un.empty()){ vector<int>lo; for(int x=0;x+d<=N;x++)if(!used[x]&&!used[x+d])lo.push_back(x);
        if(!lo.empty()){ int i=un[rnd(un.size())]; int x=lo[rnd(lo.size())]; int u=CE[i].first,v=CE[i].second; if(rnd(2))swap(u,v); put(u,x);put(v,x+d); op[comp[u]]=1; done[i]=1; len[d]=1; placed++; continue; } }
      if(d>top*N){ cand.clear();
        for(int i=0;i<(int)RE.size();i++){ if(rdone[i])continue; int u=RE[i].first,v=RE[i].second; if((f[u]<0)==(f[v]<0))continue; if(f[u]<0)swap(u,v); if(!R[v])continue;
          if(f[u]+d<=N&&!used[f[u]+d])cand.push_back({i,f[u]+d}); if(f[u]-d>=0&&!used[f[u]-d])cand.push_back({i,f[u]-d}); }
        if(!cand.empty()){ auto c=cand[rnd(cand.size())]; int u=RE[c.first].first,v=RE[c.first].second; if(f[u]>=0)swap(u,v); put(u,c.second); early[u]=c.second; rdone[c.first]=1; len[d]=1; elen.push_back(d); } }
    }
    if(placed<coreE){S.nocore++;return false;}
    for(int v=0;v<n;v++)if(!R[v]&&f[v]<0){ int x=rnd(n); while(used[x])x=(x+1)%n; put(v,x); }
    for(int d:elen)len[d]=0; // the early ones belong to the reserve again: the swaps may move them
  }
  else if(order=="sweep"){
    vector<char>seen(n,0); vector<int>ord,par(n,-1);
    int s0=-1; for(int v=0;v<n;v++)if(!R[v]&&(s0<0||deg[v]>deg[s0]))s0=v;
    for(int t=0;t<n;t++){int s=(s0+t)%n; if(R[s]||seen[s])continue; size_t h=ord.size(); seen[s]=1; ord.push_back(s); for(;h<ord.size();h++)for(int w:a[ord[h]])if(!R[w]&&!seen[w]){seen[w]=1;par[w]=ord[h];ord.push_back(w);} }
    for(int v:ord){ int p=par[v]; if(p<0){ int x=0; if(used[x]){x=rnd(n); while(used[x])x=(x+1)%n;} put(v,x); continue; }
      int q=f[p],best=-1,bd=0,cnt=0;
      for(int x=0;x<n;x++){ if(used[x]||mark[x])continue; int d=abs(x-q); if(len[d]||skip[d])continue; if(d>bd){bd=d;best=x;cnt=1;} else if(d==bd&&rnd(++cnt)==0)best=x; }
      for(int pass=0;pass<2&&best<0;pass++) for(int x=0;x<n;x++)if(!used[x]&&(pass||!mark[x])&&!len[abs(x-q)]&&abs(x-q)>bd){bd=abs(x-q);best=x;}
      if(best<0){S.nocore++;return false;} put(v,best); len[bd]=1; placed++; }
  } else {
    vector<char>done(CE.size(),0);
    vector<vector<int>>inc(n); for(int i=0;i<(int)CE.size();i++){inc[CE[i].first].push_back(i);inc[CE[i].second].push_back(i);}
    for(int d=N;d>=1&&placed<coreE;d--){
      if(skip[d]){skipped++;continue;}
      // candidates: frontier edges (one end numbered)
      int bv=-1,bx=-1,bi=-1; double bs=-1;
      for(int pass=0;pass<2&&bi<0;pass++) for(int i=0;i<(int)CE.size();i++){ if(done[i])continue; int u=CE[i].first,v=CE[i].second; if((f[u]<0)==(f[v]<0))continue; if(f[u]<0)swap(u,v);
        for(int s:{-1,1}){int x=f[u]+s*d; if(x<0||x>N||used[x]||(!pass&&mark[x]))continue; double sc=(rng()>>11)*(1.0/9007199254740992.0); if(order!="uni")sc+=deg[v]; if(sc>bs){bs=sc;bv=v;bx=x;bi=i;}} }
      if(bi>=0){ put(bv,bx); done[bi]=1; len[d]=1; placed++; continue; }
      // otherwise open an untouched edge (start of the core, or of a new component)
      vector<int>un; for(int i=0;i<(int)CE.size();i++) if(!done[i]&&f[CE[i].first]<0&&f[CE[i].second]<0&&!op[comp[CE[i].first]])un.push_back(i);
      if(!un.empty()){ int i=un[rnd(un.size())]; if(order!="uni"){ for(int t=0;t<4;t++){int j=un[rnd(un.size())]; auto W=[&](int e){return max(deg[CE[e].first],deg[CE[e].second]);}; if(W(j)>W(i))i=j;} }
        int u=CE[i].first,v=CE[i].second; if(deg[v]>deg[u])swap(u,v);
        vector<int>lo; for(int pass=0;pass<2&&lo.empty();pass++) for(int x=0;x+d<=N;x++)if(!used[x]&&!used[x+d]&&(pass||(!mark[x]&&!mark[x+d])))lo.push_back(x);
        if(!lo.empty()){ int x=lo[rnd(lo.size())]; if(rnd(2)){put(u,x);put(v,x+d);} else {put(u,x+d);put(v,x);} op[comp[u]]=1; done[i]=1; len[d]=1; placed++; continue; } }
      skipped++;
      // keep the number of skips at k: cancel one planned skip further down
      for(int t=d-1;t>=1;t--)if(skip[t]){skip[t]=0;break;}
    }
    // hybrid: whatever is left of the core takes, node by node, the longest length still free
    while(order=="hyb"&&placed<coreE){
      int u=-1,v=-1; for(auto&e:CE){ if((f[e.first]<0)!=(f[e.second]<0)){u=e.first;v=e.second;if(f[u]<0)swap(u,v);break;} }
      if(u<0){ for(auto&e:CE)if(f[e.first]<0&&f[e.second]<0){u=e.first;v=e.second;break;} if(u<0)break; int x=rnd(n); while(used[x])x=(x+1)%n; put(u,x); op[comp[u]]=1; }
      int best=-1,bd=0; for(int pass=0;pass<2&&best<0;pass++) for(int x=0;x<n;x++){ if(used[x]||(!pass&&mark[x]))continue; int d=abs(x-f[u]); if(!len[d]&&d>bd){bd=d;best=x;} }
      if(best<0)break; put(v,best); len[bd]=1; placed++; }
    if(placed<coreE){S.nocore++;return false;}
    for(int v=0;v<n;v++)if(!R[v]&&f[v]<0){ int x=rnd(n); for(int z=0;z<n&&(used[x]||mark[x]);z++)x=(x+1)%n; while(used[x])x=(x+1)%n; put(v,x); }
  }
  // ---------- reserve
  vector<int>slot; for(int v=0;v<n;v++)if(R[v])slot.push_back(v);
  int m=slot.size(); for(int v:slot)if(early[v]>=0){used[early[v]]=0;f[v]=-1;}
  vector<int>free_; for(int x=0;x<n;x++)if(!used[x])free_.push_back(x);
  assert((int)free_.size()==m);
  shuffle(free_.begin(),free_.end(),rng);
  for(int i=0;i<m;i++){int e=early[slot[i]]; if(e>=0){ int j=find(free_.begin(),free_.end(),e)-free_.begin(); swap(free_[i],free_[j]); }}
  vector<char>want(n,0); int nw=0; long sw=0; for(int d=1;d<=N;d++)if(!len[d]){want[d]=1;nw++;sw+=d;} assert(nw==k);
  // parity: if every reserve node has the same degree parity the core decides it; flip one core node if wrong
  { bool allodd=1,alleven=1; for(int v:slot){ if(a[v].size()&1)alleven=0; else allodd=0; }
    auto bad=[&](){ long t=0; for(int d=1;d<=N;d++)if(want[d])t+=d; for(auto&e:RE){ for(int v:{e.first,e.second}) if(!R[v])t+=f[v]; } if(allodd)for(int x=0;x<n;x++)if(!used[x])t+=x; return (t&1)!=0; };
    if((allodd||alleven)&&bad()){
      bool fixed=0;
      for(int tr=0;tr<400&&!fixed;tr++){ int v=rnd(n); if(R[v]||(int)deg[v]>3)continue; int x=rnd(n); if(used[x])continue;
        int old=f[v]; vector<int>ol,nl; for(int w:a[v])if(!R[w]){ol.push_back(abs(old-f[w]));}
        for(int d:ol){len[d]=0;want[d]=1;}
        bool ok=1; for(int w:a[v])if(!R[w]){int d=abs(x-f[w]); if(len[d]){ok=0;break;} len[d]=1;want[d]=0;nl.push_back(d);}
        if(ok){ used[old]=0;used[x]=1;f[v]=x; if(!bad()){fixed=1; for(int&y:free_)if(y==x)y=old;} else {used[x]=0;used[old]=1;f[v]=old;ok=0;} }
        if(!fixed){ for(int d:nl){len[d]=0;want[d]=1;} for(int d:ol){len[d]=1;want[d]=0;} } }
      if(!fixed){S.parity++;return false;} } }
  // ---------- swaps inside the reserve
  vector<int>id(n,-1),holder(n,-1); for(int i=0;i<m;i++){id[slot[i]]=i; f[slot[i]]=free_[i]; holder[free_[i]]=i;}
  vector<vector<int>>se(m); for(int e=0;e<k;e++){ if(R[RE[e].first])se[id[RE[e].first]].push_back(e); if(R[RE[e].second])se[id[RE[e].second]].push_back(e); }
  vector<int>cnt(n,0),el(k); int cost=0; vector<int>wl; for(int d=1;d<=N;d++)if(want[d])wl.push_back(d);
  for(int e=0;e<k;e++){el[e]=abs(f[RE[e].first]-f[RE[e].second]); cnt[el[e]]++;}
  for(int d:wl)if(!cnt[d])cost++;
  // weighted swaps: every uncovered missing length has a weight; a swap is kept if the weighted shortfall does not
  // grow, and now and then the weights of the still uncovered lengths go up by one.
  long budget=(2000L*k+50000)*(getenv("BM")?atoi(getenv("BM")):30); vector<int>aff; vector<long>w(n,1); long wc=cost; vector<int>unc;
  for(long it=0;it<budget&&cost>0;it++){
    int s,t;
    if(it&1){ // targeted: produce one uncovered length
      int d=-1; for(int z=0;z<16&&d<0;z++){int c=wl[rnd(wl.size())]; if(!cnt[c])d=c;} if(d<0){unc.clear(); for(int c:wl)if(!cnt[c])unc.push_back(c); d=unc[rnd(unc.size())];}
      int e=rnd(k); int u=RE[e].first,v=RE[e].second; if(!R[u]||(R[v]&&rnd(2)))swap(u,v);
      int y=f[v]+(rnd(2)?d:-d); if(y<0||y>N)y=2*f[v]-y; if(y<0||y>N||holder[y]<0)continue; s=id[u]; t=holder[y];
    } else { s=rnd(m); t=rnd(m); }
    if(s!=t){
    aff=se[s]; for(int e:se[t])if(find(aff.begin(),aff.end(),e)==aff.end())aff.push_back(e);
    long before=wc;
    auto rem=[&](int d){ if(--cnt[d]==0&&want[d]){cost++;wc+=w[d];} };
    auto add=[&](int d){ if(cnt[d]++==0&&want[d]){cost--;wc-=w[d];} };
    auto sw2=[&](){ int u=slot[s],v=slot[t]; for(int e:aff)rem(el[e]); swap(f[u],f[v]); holder[f[u]]=s; holder[f[v]]=t; for(int e:aff){el[e]=abs(f[RE[e].first]-f[RE[e].second]); add(el[e]);} };
    sw2();
    if(wc>before) sw2(); }
    if(it%(4*k+40)==0) for(int d:wl)if(!cnt[d]){w[d]++;wc++;}
  }
  if(cost){ S.stuck++; S.miss[min(cost,99)]++; for(int d:wl)if(!cnt[d]){S.longest+=double(d)/N;S.ld++;} return false; }
  // verify
  vector<char>u1(n,0),l1(n,0); for(int v=0;v<n;v++){assert(f[v]>=0&&f[v]<n&&!u1[f[v]]);u1[f[v]]=1;}
  for(int u=0;u<n;u++)for(int v:a[u])if(u<v){int d=abs(f[u]-f[v]); assert(d&&!l1[d]); l1[d]=1;}
  if(getenv("DUMP")){ printf("R"); for(int v=0;v<n;v++)printf(" %d",(int)R[v]); printf("\nF"); for(int v=0;v<n;v++)printf(" %d",f[v]); printf("\nT"); for(int u=0;u<n;u++)for(int v:a[u])if(u<v)printf(" %d-%d",u,v); printf("\n"); }
  S.ok++; return true;
}
int main(int argc,char**argv){
  if(argc<5){fprintf(stderr,"usage\n");return 1;}
  string kind=argv[1]; int n=atoi(argv[2]),k=atoi(argv[3]),trees=atoi(argv[4]);
  int cores=argc>5?atoi(argv[5]):40; uint64_t seed=argc>6?atoi(argv[6]):1; string mode=argc>7?argv[7]:"auto"; double beta=argc>8?atof(argv[8]):0.4; string order=argc>9?argv[9]:"both";
  Stat S; int have=0,done=0; double sumfirst=0; int usedby[4]={0,0,0,0};
  for(int t=0;t<trees;t++){
    rng.seed(seed*1000003ULL+t);
    G a;
    if(kind=="file"){ string line; if(!getline(cin,line))break; istringstream in(line); vector<int>p; int x; while(in>>x)p.push_back(x); a.assign(p.size()+1,{}); for(int i=0;i<(int)p.size();i++)E(a,i+1,p[i]); }
    else a=make(kind,n);
    vector<char>R; bool any=0,got=0;
    for(int c=0;c<cores&&!got;c++){ bool okr=0;
      string md=mode, od=order; if(mode=="auto") md=(c&1)?"mix":"leaf"; if(order=="both") od=(c&2)?"sweep":"lfg";
      for(int z=0;z<5&&!okr;z++)okr=choose(a,k,md,R); if(!okr&&mode=="auto"){ md="mix"; for(int z=0;z<20&&!okr;z++)okr=choose(a,k,md,R); }
      if(!okr)continue; any=1; if(attempt(a,R,od=="sweep"?0.4:beta,od,S)){got=1;sumfirst+=c+1;usedby[(od=="sweep")*2+(md=="mix")]++;} }
    have+=any; done+=got; if(getenv("PROG")){printf("TREE %d %d %d\n",t,(int)any,(int)got);fflush(stdout);}
    if(kind=="file"&&any&&!got)printf("FAILTREE %d\n",t);
  }
  printf("%s n=%d k=%d mode=%s beta=%g order=%s have %d done %d cores %lld ok %lld nocore %lld parity %lld stuck %lld meanfirst %.1f",kind.c_str(),n,k,mode.c_str(),beta,order.c_str(),have,done,S.cores,S.ok,S.nocore,S.parity,S.stuck,done?sumfirst/done:0.0);
  printf(" won-lfg-leaf %d lfg-mix %d sweep-leaf %d sweep-mix %d",usedby[0],usedby[1],usedby[2],usedby[3]);
  if(S.stuck){ long m1=0,m2=0,m3=0; for(auto&p:S.miss){ if(p.first==1)m1+=p.second; else if(p.first==2)m2+=p.second; else m3+=p.second; } printf(" short1 %ld short2 %ld short3+ %ld uncovlen %.2f",m1,m2,m3,S.longest/S.ld); }
  printf("\n");
}
