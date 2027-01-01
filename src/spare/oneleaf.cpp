// "One leaf is enough": for every rooted tree (T, v), is T, or T with one new leaf at v, graceful with v on 0?
// A leaf at v with number b is an edge of length b, so this asks for a labelling of T leaving number b and length b
// free, for some b in 1..N (b = N means no leaf). Uses the two searches of spare.cpp, included unchanged.
// oneleaf n part parts   : all rooted trees on n nodes, every parts-th one
// oneleaf fam            : (T, v) of Van Bussel's class D' with the leaf: T + leaf must be graceful with v on 0
#define main spare_main
#include "spare.cpp"
#undef main
static void setup(){                                   // kids and equal siblings, from par[1..m]
  N=m+1; memset(kids,0,sizeof kids); for(int i=1;i<=m;i++) kids[par[i]]++;
  std::vector<std::string> code(m+1);
  for(int i=m;i>=0;i--){ std::vector<std::string> c; for(int k=i+1;k<=m;k++) if(par[k]==i) c.push_back(code[k]);
    std::sort(c.begin(),c.end()); code[i]="("; for(auto&x:c) code[i]+=x; code[i]+=")"; }
  for(int i=1;i<=m;i++){ twin[i]=0; for(int j=i-1;j>0;j--) if(par[j]==par[i]&&code[j]==code[i]){twin[i]=j;break;} }
}
// is (T, v) in D'? (shape and the divisor rule of kill.py)
static bool dclass(){
  std::vector<std::vector<int> > ch(m+1); for(int i=1;i<=m;i++) ch[par[i]].push_back(i);
  int w=0;
  if(ch[0].size()==1){ w=ch[0][0]; while(ch[w].size()==1) w=ch[w][0]; }   // down the bare path
  if(ch[w].size()!=2) return false;
  int s[2]; for(int j=0;j<2;j++){ int c=ch[w][j]; s[j]=ch[c].size(); if(!s[j]) return false; for(int l:ch[c]) if(!ch[l].empty()) return false; }
  int a=s[0],b=s[1],e=a+b+2;
  for(int d=1;d<=e/2;d++){ if(e%d) continue; for(int j=0;j<d;j++){ if(d%2&&j%2) continue; if(a==e/d-2+j||b==e/d-2+j) return false; } }
  return true;
}
// number b and length b both left out (spare.cpp leaves the number free, so its searches are restarted with fre[b]=0)
static int both(int b,int tries){
  for(int t=0;t<tries;t++){
    for(int how=0;how<2;how++){
      reset(b); fre[b]=0; mode=t%4; frontier.clear(); for(int k=1;k<=m;k++) if(par[k]==0) frontier.push_back(k);
      lim= how==0? (2000LL<<std::min(t/8,8)) : t%4==3? (2000LL<<std::min(t/4,14)) : 2000;
      int r= how==0? grow(0):node(1);
      if(r==1){ bool ok=check(b); for(int i=1;i<=m;i++) ok=ok&&f[i]!=b; if(!ok){puts("BAD CHECK");exit(1);} return 1; }
      if(how==1&&r==0) return 0; } }
  return -1;
}
static std::string show(){ std::string s; for(int i=1;i<=m;i++) s+=" "+std::to_string(par[i]); return s; }
int main(int argc,char**argv){
  long long trees=0,need=0,need_d=0,d_seen=0,fail=0,open_=0;
  if(std::string(argv[1])=="fam"){                     // w=0, star centres, leaves, path, then the new leaf at v
    for(int S=2;S<=atoi(argv[2]);S++) for(int a=1;a<=S/2;a++) for(int L=0;L<=12;L++){ int b=S-a;
      if(S>20 && !(L<=3 && (a<=3||a>=S/2-1||S%10==0))) continue;
      m=0; auto add=[&](int p){ par[++m]=p; return m; };
      int c1=add(0); for(int i=0;i<a;i++) add(c1); int c2=add(0); for(int i=0;i<b;i++) add(c2);
      int x=0; std::vector<int> path{0}; for(int i=0;i<L;i++){ x=add(x); path.push_back(x); }
      // re-root at v = x: reverse the path
      std::vector<std::vector<int> > adj(m+1); for(int i=1;i<=m;i++){ adj[i].push_back(par[i]); adj[par[i]].push_back(i); }
      std::vector<int> idx(m+1,-1),np(1,0); std::vector<std::pair<int,int> > st{{x,-1}}; int k=0;
      while(!st.empty()){ auto cur=st.back(); st.pop_back(); idx[cur.first]=k++; if(cur.second>=0) np.push_back(idx[cur.second]);
        for(int y:adj[cur.first]) if(idx[y]<0) st.push_back({y,cur.first}); }
      for(int i=1;i<k;i++) par[i]=np[i];
      setup(); if(!dclass()) continue;
      add(0); setup(); trees++;                          // T + leaf at v, no number or length spare
      bool ok=both(N,400)==1;
      if(!ok){ open_++; printf("OPEN a=%d b=%d L=%d\n",a,b,L); } if(trees%100==0) fprintf(stderr,"%lld S=%d\n",trees,S); fflush(stdout); }
    printf("D' plus the leaf: %lld trees, not found %lld\n",trees,open_); return 0; }
  int n=atoi(argv[1]); long long part=atoll(argv[2]),parts=atoll(argv[3]),k=0;
  std::vector<int> L(n); for(int i=0;i<n;i++) L[i]=i+1;   // level sequences (Beyer and Hedetniemi)
  while(true){
    if(k++%parts==part){
      m=n-1; std::vector<int> last(n+1,0); for(int i=0;i<n;i++){ if(i) par[i]=last[L[i]-1]; last[L[i]]=i; }
      setup(); trees++; bool d=dclass(); d_seen+=d;
      int r=both(N,80);                                  // no leaf
      if(r!=1){ need++; need_d+=d;
        if(!d) printf("%s OUTSIDE D' n=%d :%s\n",r?"GAVE-UP":"NEEDS",n,show().c_str());
        int found=0; for(int b=m;b>=1&&found!=1;b--){ int q=both(b,80); if(q==1) found=1; else if(q<0) found=-1; }
        if(found==0){ fail++; printf("FAIL n=%d :%s\n",n,show().c_str()); }
        if(found<0){ open_++; printf("OPEN n=%d :%s\n",n,show().c_str()); } }
    }
    int p=n-1; while(p>=0&&L[p]<=2) p--; if(p<0) break;
    int q=p-1; while(L[q]!=L[p]-1) q--; for(int i=p;i<n;i++) L[i]=L[i-(p-q)];
  }
  printf("n=%d part %lld/%lld: trees %lld, in D' %lld, no labelling without the leaf found for %lld (in D' %lld), fail %lld, open %lld\n",
    n,part,parts,trees,d_seen,need,need_d,fail,open_);
}
