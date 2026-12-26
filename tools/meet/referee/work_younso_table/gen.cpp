// Rebuild the row table of hexagon:2611.01156v1 from the definitions in its section 2 (the published table was not reachable).
// For every word of length 1..K over 0,L,P,C, every source a in {S,0,1,2,3}, every destination b in {F,0,1,2,3}:
// find a vector f, or show by complete search that there is none, or give up after LIM steps.
// Search: sums 0,1,2,... in turn (start rows: differences B-1,B-2,... in turn); each must be made by exactly one edge.
// Output, one per line:  word a b status f...   (a=-1 is S, b=-2 is F; status 1 found, 0 none, -1 cut short)
// a=-3: start row that is an alpha-labelling (class indices and sums as for an extension row, left cap in, value at e free).
// Order in f, as in the paper: spine, branches in spine order (head, then its children), left cap, right cap.
#include <bits/stdc++.h>
using namespace std; typedef unsigned long long u64; typedef u64 u32; // masks, up to 64 sums
struct Solver{
  int n=0; vector<vector<int>> adj; vector<pair<int,int>> ed; vector<int> col,twin; int sz[2]={0,0}; int e=0,t=0; bool start=false;
  int at[2][64], val[64]; long steps=0,lim=0; mt19937 rng{1}; bool rnd=false;
  int add(int p){int v=n++; adj.push_back({}); twin.push_back(-1); col.push_back(p<0?0:1-col[p]); if(p>=0){adj[p].push_back(v);adj[v].push_back(p);ed.push_back({p,v});} return v;}
  Solver(const string&w,bool lc,bool rc,bool st):start(st){
    int m=w.size(); for(int i=0;i<m;i++) add(i-1); t=m-1;
    for(int i=0;i<m;i++) if(w[i]!='0'){int h=add(i); if(w[i]=='P') add(h); if(w[i]=='C'){int x=add(h),y=add(h); twin[y]=x;}}
    if(lc) add(0); if(rc) add(m-1);
    for(int c:col) sz[c]++; }
  int cls(int v){return start?0:col[v];} int cap(int c){return start?n:sz[c];}
  // key of an edge with both ends placed: step number at which it is due
  int key(int u,int v){return start? n-1-abs(val[u]-val[v]) : val[u]+val[v];}
  bool place(int v,int x,u32&used){ // returns false on clash (still placed)
    val[v]=x; at[cls(v)][x]=v; for(int u:adj[v]) if(val[u]>=0){int k=key(u,v); if(k>n-2||(used>>k&1)) return false; used|=1ull<<k;} return true;}
  void un(int v){at[cls(v)][val[v]]=-1; val[v]=-1;}
  bool twinok(int v){return twin[v]<0||val[twin[v]]>=0;}
  int rec(int s,u32 used){ // 1 found, 0 none, -1 cut
    while(s<=n-2&&(used>>s&1)) s++;
    if(s>n-2) return 1;
    if(lim&&++steps>lim) return -1;
    struct O{int u,x,v,y;}; vector<O> o;
    if(!start){ for(int i=max(0,s-sz[1]+1);i<=min(s,sz[0]-1);i++){int j=s-i,u=at[0][i],v=at[1][j];
        if(u>=0&&v>=0) continue;
        if(u>=0){for(int z:adj[u]) if(val[z]<0&&twinok(z)) o.push_back({z,j,-1,0});}
        else if(v>=0){for(int z:adj[v]) if(val[z]<0&&twinok(z)) o.push_back({z,i,-1,0});}
        else for(auto&q:ed){int a=q.first,b=q.second; if(col[a]) swap(a,b); if(val[a]<0&&val[b]<0&&twinok(a)&&twinok(b)) o.push_back({a,i,b,j});}}
    } else { int d=n-1-s; for(int i=0;i+d<n;i++){int j=i+d,u=at[0][i],v=at[0][j];
        if(u>=0&&v>=0) continue;
        if(u>=0){for(int z:adj[u]) if(val[z]<0&&twinok(z)) o.push_back({z,j,-1,0});}
        else if(v>=0){for(int z:adj[v]) if(val[z]<0&&twinok(z)) o.push_back({z,i,-1,0});}
        else for(auto&q:ed){int a=q.first,b=q.second; if(val[a]<0&&val[b]<0&&twinok(a)&&twinok(b)){o.push_back({a,i,b,j});o.push_back({b,i,a,j});}}}}
    if(rnd) shuffle(o.begin(),o.end(),rng);
    for(auto&q:o){u32 us=used; bool ok=place(q.u,q.x,us); if(ok&&q.v>=0){ ok=place(q.v,q.y,us); if(ok){int r=rec(s,us); if(r) return r;} un(q.v);} else if(ok){int r=rec(s,us); if(r) return r;} un(q.u);}
    return 0;}
  int run(int a,int b,long L,bool r,int seed){ // a: value at e or -1; b: port at t or -2
    memset(at,-1,sizeof at); fill(val,val+64,-1); lim=L;steps=0;rnd=r;rng.seed(seed); u32 used=0;
    if(!start){ if(a>=sz[col[e]]) return 0; if(a>=0) place(e,a,used);
      if(b>=0){int x=sz[col[t]]-1-b; if(x<0) return 0; if(t==e&&a>=0) {if(x!=a) return 0;} else {if(at[cls(t)][x]>=0) return 0; if(!place(t,x,used)) return 0;}}
    } else if(b>=0){ if(b>=n) return 0; place(t,b,used);} // the mirror image covers n-1-b
    return rec(0,used);}
};
int main(int c,char**v){int K=atoi(v[1]); long LIM=atol(v[2]); int K0=c>3?atoi(v[3]):1; bool alpha=c>4; /* 4th argument: only alpha start rows, a=-3 */ const char*A="0LPC";
  for(int L=K0;L<=K;L++){int N=1<<(2*L); vector<string> out(N); long cnt[3]={0,0,0};
    #pragma omp parallel for schedule(dynamic)
    for(int x=0;x<N;x++){string w;for(int i=0;i<L;i++) w+=A[x>>(2*(L-1-i))&3];
      for(int a=alpha?-3:-1;a<(alpha?-2:4);a++) for(int b=-2;b<4;b++){ if(b==-1) continue; Solver s(w,a<0,b==-2,a==-1); int r=-1; long l=300; int sd=1;
        for(;l<LIM&&r<0;l*=3) for(int k=0;k<6&&r<0;k++) r=s.run(a,b,l,true,sd++);
        if(r<0) r=s.run(a,b,LIM,false,0);
        #pragma omp atomic
        cnt[r+1]++;
        out[x]+=w+" "+to_string(a)+" "+to_string(b)+" "+to_string(r); if(r==1) for(int i=0;i<s.n;i++) out[x]+=" "+to_string(s.val[i]); out[x]+="\n";}}
    for(auto&s:out) fputs(s.c_str(),stdout); fflush(stdout);
    fprintf(stderr,"length %d: rows found %ld, none exists %ld, cut short %ld\n",L,cnt[2],cnt[1],cnt[0]);}}
