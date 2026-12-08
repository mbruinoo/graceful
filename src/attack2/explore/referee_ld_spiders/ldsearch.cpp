// Independent referee search for LD-buildability (L = one-leaf gap move, D = two-leaf gap move).
// Usage: ldsearch build|count [timecap_seconds] [order]   ; reads lines "tag u v u v ..." from stdin.
// build: DFS from every seed edge/orientation until a full placement is reached (prints move sequence).
// count: exhaustive; counts distinct full placements (vertex->label maps) reachable from all seeds.
// States are stored with EXACT keys (6 bits per vertex), so no hash-collision risk.
#include <bits/stdc++.h>
using namespace std;
typedef unsigned long long u64;
const int MAXV = 60, KW = 6;
struct Key { u64 w[KW]; };
static inline bool keq(const Key&a,const Key&b){for(int i=0;i<KW;i++)if(a.w[i]!=b.w[i])return false;return true;}
static inline u64 mix(u64 x){x+=0x9e3779b97f4a7c15ULL;x=(x^(x>>30))*0xbf58476d1ce4e5b9ULL;x=(x^(x>>27))*0x94d049bb133111ebULL;return x^(x>>31);}
struct HT{
  vector<Key> t; size_t mask=0, cnt=0;
  void init(size_t cap){t.assign(cap,Key{});mask=cap-1;cnt=0;}
  static u64 h(const Key&k){u64 x=0;for(int i=0;i<KW;i++)x=mix(x^k.w[i]);return x;}
  static bool empty(const Key&k){for(int i=0;i<KW;i++)if(k.w[i])return false;return true;}
  bool insert(const Key&k){ // true if new
    if(2*(cnt+1)>t.size()) grow();
    size_t i=h(k)&mask; while(!empty(t[i])){ if(keq(t[i],k)) return false; i=(i+1)&mask;}
    t[i]=k;cnt++;return true;}
  void grow(){vector<Key> o; o.swap(t); init(o.size()*2); for(auto&k:o) if(!empty(k)){size_t i=h(k)&mask; while(!empty(t[i])) i=(i+1)&mask; t[i]=k;cnt++;}}
};
int N; vector<int> adj[MAXV]; vector<pair<int,int>> E;
int lab[MAXV], inv_[MAXV], K; // K = number placed
HT vis; long long fullCount=0; bool buildMode; double cap; chrono::steady_clock::time_point T0; bool timedOut=false; long long nodes=0;
int order_=0;
struct Move{int g1,g2,w1,x1,w2,x2;}; // L: w2=-1
vector<Move> path;
Key key(){Key k{}; for(int v=0;v<N;v++){u64 x=lab[v]+1; k.w[v/10]|=x<<(6*(v%10));} return k;}
bool dfs(){
  if(++nodes%4096==0){ if(chrono::duration<double>(chrono::steady_clock::now()-T0).count()>cap){timedOut=true;} }
  if(timedOut) return false;
  if(K==N){fullCount++; return buildMode;}
  int m=K-1;
  for(int l=0;l<K;l++)inv_[l]=-1; for(int v=0;v<N;v++) if(lab[v]>=0) inv_[lab[v]]=v;
  vector<int> ch[MAXV]; // frontier children of placed vertices
  for(int w=0;w<N;w++) if(lab[w]<0) for(int p:adj[w]) if(lab[p]>=0) ch[p].push_back(w);
  vector<int> los, his, ds; vector<int> byLo[MAXV], byHi[MAXV];
  for(auto&e:E) if(lab[e.first]>=0&&lab[e.second]>=0){int a=lab[e.first],b=lab[e.second]; int lo=min(a,b),hi=max(a,b); int id=los.size(); los.push_back(lo);his.push_back(hi);ds.push_back(hi-lo); byLo[lo].push_back(id); byHi[hi].push_back(id);}
  int ne=los.size(); // == m
  vector<Move> mv;
  int cnt[MAXV+4]; int dup; long long sum, sq;
  auto add=[&](int d){ if(cnt[d]==1)dup++; cnt[d]++; sum+=d; sq+=(long long)d*d; };
  auto rem=[&](int d){ cnt[d]--; if(cnt[d]==1)dup--; sum-=d; sq-=(long long)d*d; };
  vector<int> len(ne);

  if(getenv("BRUTE")){ // naive generator straight from the definitions, for cross-checking
    vector<int> fr; vector<int> par(N,-1); for(int w=0;w<N;w++) if(lab[w]<0) for(int p:adj[w]) if(lab[p]>=0){fr.push_back(w);par[w]=p;}
    auto ok=[&](int g1,int g2,int w1,int x1,int w2,int x2){ int nl[MAXV]; for(int v=0;v<N;v++) nl[v]=lab[v]<0?-1:lab[v]+(lab[v]>=g1)+(lab[v]>=g2);
      nl[w1]=x1; if(w2>=0) nl[w2]=x2; int M=m+1+(w2>=0); vector<int> seenL(M+1,0), seenD(M+1,0);
      for(int v=0;v<N;v++) if(nl[v]>=0){ if(nl[v]>M||seenL[nl[v]]) return false; seenL[nl[v]]=1; }
      for(auto&e:E) if(nl[e.first]>=0&&nl[e.second]>=0){int d=abs(nl[e.first]-nl[e.second]); if(d<1||d>M||seenD[d]) return false; seenD[d]=1;}
      return true; };
    for(int g=0;g<=m+1;g++) for(int w:fr) if(ok(g,1000,w,g,-1,-1)) mv.push_back({g,1000,w,g,-1,-1});
    for(int g1=0;g1<=m+1;g1++) for(int g2=g1;g2<=m+1;g2++) for(int w1:fr) for(int w2:fr) if(w1!=w2&&ok(g1,g2,w1,g1,w2,g2+1)) mv.push_back({g1,g2,w1,g1,w2,g2+1});
  } else {
  // ---- L moves ----
  { int M=m+1; for(int i=0;i<=M+2;i++)cnt[i]=0; dup=0;sum=0;sq=0;
    for(int i=0;i<ne;i++){len[i]=ds[i];add(len[i]);}
    for(int g=0;g<=m+1;g++){
      if(g>0){ for(int id:byLo[g-1]){rem(len[id]);len[id]++;add(len[id]);} for(int id:byHi[g-1]){rem(len[id]);len[id]--;add(len[id]);} }
      if(dup) continue;
      int a=M*(M+1)/2-sum;
      for(int s=-1;s<=1;s+=2){ int y=g+s*a; if(y<0||y>M) continue; int z=y-(y>g); int p=inv_[z]; for(int c:ch[p]) mv.push_back({g,1000,c,g,-1,-1}); }
    }
  }
  // ---- D moves ----
  { int M=m+2; long long TS=(long long)M*(M+1)/2, TQ=(long long)M*(M+1)*(2*M+1)/6;
    for(int g1=0;g1<=m+1;g1++){
      for(int i=0;i<=M+2;i++)cnt[i]=0; dup=0;sum=0;sq=0;
      for(int i=0;i<ne;i++){len[i]=ds[i]+2*((los[i]<g1&&g1<=his[i])?1:0);add(len[i]);}
      for(int g2=g1;g2<=m+1;g2++){
        if(g2>g1){ for(int id:byLo[g2-1]){rem(len[id]);len[id]++;add(len[id]);} for(int id:byHi[g2-1]){rem(len[id]);len[id]--;add(len[id]);} }
        if(dup) continue;
        long long S=TS-sum, Q=TQ-sq; long long D2=2*Q-S*S; long long r=llround(sqrt((double)D2)); while(r*r>D2)r--; while((r+1)*(r+1)<=D2)r++;
        if(r*r!=D2||((S+r)&1)) {fprintf(stderr,"internal error\n");exit(1);}
        int a=(S+r)/2,b=(S-r)/2; int x1=g1,x2=g2+1;
        auto oldv=[&](int y)->int{ if(y<0||y>M||y==x1||y==x2) return -1; int z=y-(y>x1)-(y>x2); return inv_[z]; };
        for(int sw=0;sw<2;sw++){ int A=sw?b:a, B=sw?a:b;
          for(int s1=-1;s1<=1;s1+=2) for(int s2=-1;s2<=1;s2+=2){
            int p1=oldv(x1+s1*A), p2=oldv(x2+s2*B); if(p1<0||p2<0) continue;
            for(int c1:ch[p1]) for(int c2:ch[p2]) if(c1!=c2) mv.push_back({g1,g2,c1,x1,c2,x2});
          }
        }
      }
    }
  }
  }
  if(order_==1) reverse(mv.begin(),mv.end());
  int save[MAXV]; memcpy(save,lab,sizeof(int)*N); int Ks=K;
  for(auto&mo:mv){
    for(int v=0;v<N;v++) if(save[v]>=0){int z=save[v]; lab[v]=z+(z>=mo.g1)+(z>=mo.g2);} else lab[v]=-1;
    lab[mo.w1]=mo.x1; K=Ks+1; if(mo.w2>=0){lab[mo.w2]=mo.x2;K=Ks+2;}
    if(vis.insert(key())){ path.push_back(mo); if(dfs()) return true; path.pop_back(); }
    if(timedOut) break;
  }
  memcpy(lab,save,sizeof(int)*N); K=Ks;
  return false;
}
int main(int argc,char**argv){
  buildMode=string(argv[1])=="build"; cap=argc>2?atof(argv[2]):1500; order_=argc>3?atoi(argv[3]):0;
  string line;
  while(getline(cin,line)){
    if(line.empty())continue; istringstream is(line); string tag; is>>tag; vector<int> xs; int x; while(is>>x)xs.push_back(x);
    N=xs.size()/2+1; if(N>MAXV){fprintf(stderr,"too big\n");return 1;}
    for(int i=0;i<N;i++)adj[i].clear(); E.clear();
    for(size_t i=0;i+1<xs.size();i+=2){adj[xs[i]].push_back(xs[i+1]);adj[xs[i+1]].push_back(xs[i]);E.push_back({xs[i],xs[i+1]});}
    vis.init(1<<16); fullCount=0; nodes=0; timedOut=false; T0=chrono::steady_clock::now(); bool found=false; int su=-1,sv=-1;
    for(auto&e:E){ for(int o=0;o<2&&!found&&!timedOut;o++){
      for(int v=0;v<N;v++)lab[v]=-1; int u=o?e.second:e.first, v=o?e.first:e.second; lab[u]=0;lab[v]=1;K=2;
      if(!vis.insert(key())) continue; path.clear();
      if(dfs()){found=true;su=u;sv=v;}
    } if(found||timedOut)break; }
    double t=chrono::duration<double>(chrono::steady_clock::now()-T0).count();
    if(buildMode){
      printf("%s n=%d result=%s states=%zu nodes=%lld time=%.1fs\n",tag.c_str(),N,found?"BUILDABLE":(timedOut?"UNDECIDED(timeout)":"NOT_BUILDABLE(exhaustive)"),vis.cnt,nodes,t);
      if(found){ string fn=tag+".moves"; FILE*f=fopen(fn.c_str(),"w"); fprintf(f,"TREE %s\nSEED %d %d\n",line.substr(tag.size()).c_str(),su,sv);
        for(auto&mo:path){ if(mo.w2<0) fprintf(f,"L %d %d\n",mo.g1,mo.w1); else fprintf(f,"D %d %d %d %d\n",mo.g1,mo.g2,mo.w1,mo.w2);} fclose(f);}
    } else printf("%s finals=%lld states=%zu time=%.2fs%s\n",tag.c_str(),fullCount,vis.cnt,t,timedOut?" TIMEOUT":"");
    fflush(stdout);
  }
}
