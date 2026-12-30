// Finishing with a reserve, asked only modulo k (k-gracious counts).
// modk KIND FAMILY n k r RULE trials seed      (env TMAX = seconds allowed for the finisher, default 1)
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
int main(int argc,char**argv){
  const double TMAX=getenv("TMAX")?atof(getenv("TMAX")):1.0;
  if(argc<9){fprintf(stderr,"modk KIND FAMILY n k r RULE trials seed [steps per node]\n");return 1;}
  string kind=argv[1],fam=argv[2],rule=argv[6]; int n0=atoi(argv[3]),k=atoi(argv[4]),r=atoi(argv[5]),trials=atoi(argv[7]); rng.seed(atoi(argv[8])*7919+n0*31+k*977+r);
  int held=0,built=0,solved=0,toobig=0; long rej=0,cores=0;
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
    // finish: rows for every reserve piece
    vector<vector<int>>pieces; { vector<char>done(n,0); for(int u=0;u<n;u++)if(in[u]&&!done[u]){ vector<int>p={u}; done[u]=1; for(size_t i=0;i<p.size();i++)for(int v:t.a[p[i]])if(in[v]&&!done[v]){done[v]=1;p.push_back(v);} pieces.push_back(p); } }
    vector<vector<Row>>o(pieces.size()); vector<int>cap=N; cap.insert(cap.end(),M.begin(),M.end()); vector<int>left=cap; long total=0;
    vector<int>freeV; for(int v=0;v<k;v++)if(N[v])freeV.push_back(v);
    for(size_t s2=0;s2<pieces.size()&&total<=4000000;s2++){ auto&p=pieces[s2]; vector<pair<int,int>>pv; // value of node, filled below
      Row row; row.w=0;
      // at most about 6000 rows per piece, spread over the first node's values; other values tried from a random start
      long per=max(1L,6000L/(long)max<size_t>(1,freeV.size())),stop=0;
      function<void(int)>go=[&](int i){ if(i==(int)p.size()){ o[s2].push_back(row); total++; return; }
        int u=p[i]; int F=freeV.size(),st=p.size()>1&&i?rnd(F):0;
        for(int z=0;z<F;z++){ int v=freeV[(st+z)%F]; if(i==0)stop=o[s2].size()+per; else if(p.size()>1&&(long)o[s2].size()>=stop)return; if(!left[v])continue; left[v]--; int w0=row.w; row.c[row.w++]=v; x[u]=v; bool good=true;
          for(int y:t.a[u]){ bool known=!in[y]; for(int l=0;l<i;l++)if(p[l]==y)known=true; if(!known)continue;
            int d=((t.col[u]*(v-x[y]))%k+k)%k; if(!left[k+d]){good=false;break;} left[k+d]--; row.c[row.w++]=k+d; }
          if(good)go(i+1);
          while(row.w>w0+1){ left[row.c[--row.w]]++; } row.w=w0; left[v]++; } };
      go(0); }
    if(total>4000000){ toobig++; continue; }
    // eject() needs a full assignment to report success; then write the values back
    vector<int>chosen; int res=eject(o,cap,now()+TMAX,chosen);
    int cost=res==1?0:1;
    if(res==1) for(size_t s2=0;s2<pieces.size();s2++){ const Row&r=o[s2][chosen[s2]]; int j=0; auto&p=pieces[s2]; for(size_t i=0;i<p.size();i++){ int u=p[i]; x[u]=r.c[j++]; while(j<r.w&&r.c[j]>=k)j++; } }
    if(cost==0){ solved++;
      vector<int>cn(k,0),cl(k,0); for(int i=0;i<=m;i++)cn[i%k]++; for(int i=1;i<=m;i++)cl[i%k]++;
      for(int u=0;u<n;u++){cn[x[u]]--; for(int v:t.a[u])if(u<v){int a=t.col[u]==1?u:v,b=a==u?v:u; cl[((x[a]-x[b])%k+k)%k]--;}}
      for(int d=0;d<k;d++) if(cn[d]||cl[d]){fprintf(stderr,"BAD labelling\n");return 2;} }
  }
  printf("%s %s %d %d %d %s trials %d held %d built %d solved %d cores %ld sumrejected %ld toobig %d\n",kind.c_str(),fam.c_str(),n0,k,r,rule.c_str(),trials,held,built,solved,cores,rej,toobig);
}
