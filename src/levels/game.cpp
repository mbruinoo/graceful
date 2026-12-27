// The repair game.  A labelling with at most LV levels is held; an opponent names a node; we may first exchange the labelling for
// another one of the same tree (same LV) that differs in at most k edges (an edge = its length and position; mirror free), then the
// new leaf must go in alone at a gap.  ./game H [LV]: play until the tree has H nodes; for each k: how many trees at each size n
// still have a labelling from which we survive to H.  Exact (backward induction over all labellings).
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <string>
#include <vector>
#include <map>
#include <unordered_map>
#include <algorithm>
using namespace std; typedef unsigned long long u64; int N,LV=3,H; const int K=12;
vector<int> adj[24]; string code(int v,int p){ vector<string> c; for(int w:adj[v]) if(w!=p) c.push_back(code(w,v)); sort(c.begin(),c.end()); string s="("; for(auto&q:c) s+=q; return s+")"; }
struct F{ u64 k; signed char orb[14]; }; struct Tr{ string name; int no; unsigned lm; bool sat; vector<F> f; vector<int> al; };
inline int P(u64 k,int d){ return k>>(4*(d-1))&15; } inline u64 S(int a,int d){ return (u64)a<<(4*(d-1)); }
u64 mir(u64 k,int n){ u64 r=0; for(int d=1;d<n;d++) r|=S(n-1-P(k,d)-d,d); return r; }
map<string,int> id; vector<Tr> tr; int comp[24],h[24],dg[24],SI=99,ninn=0; u64 cur;
bool E1=false; bool odd1(u64 k,int n){ int up[24]={0},dn[24]={0}; for(int d=1;d<n;d++) up[P(k,d)]++,dn[P(k,d)+d]++; vector<int> mx; for(int i=0;i<n;i++) if(up[i]&&dn[i]) mx.push_back(i); if(mx.empty()) return true; if(mx.size()>1) return false; int q=mx[0],l=-1,c=0; bool uo=up[q]==1,dO=dn[q]==1; for(int d=1;d<n;d++){ int a=P(k,d),b=a+d; if(a==q&&uo&&up[b]+dn[b]==1) return true; if(b==q&&dO&&up[a]+dn[a]==1) return true; } (void)l;(void)c; return false; } // two levels except at most one leaf
void leaf(){ if(E1&&!odd1(cur,N)) return; u64 m=mir(cur,N); if(m<cur) return; for(int i=0;i<N;i++) adj[i].clear(); for(int d=1;d<N;d++){ int a=P(cur,d); adj[a].push_back(a+d); adj[a+d].push_back(a);} vector<string> rc(N); for(int i=0;i<N;i++) rc[i]=code(i,-1); auto s=rc; sort(s.begin(),s.end()); s.erase(unique(s.begin(),s.end()),s.end()); auto it=id.emplace(s[0],(int)tr.size()); if(it.second) { unsigned lm=0; for(int i=0;i<N;i++) if(adj[i].size()==1) lm|=1u<<(lower_bound(s.begin(),s.end(),rc[i])-s.begin()); tr.push_back({s[0],(int)s.size(),lm,ninn>=SI,{},{}}); } F f; f.k=cur; for(int i=0;i<N;i++) f.orb[i]=lower_bound(s.begin(),s.end(),rc[i])-s.begin(); tr[it.first->second].f.push_back(f); }
void rec(int d){ if(!d){ leaf(); return; } for(int a=0;a+d<N;a++){ int b=a+d,ca=comp[a],cb=comp[b]; if(ca==cb) continue; int sh=h[a]+1-h[b],sc[24],hh[24],lo=99,hi=-99; memcpy(sc,comp,sizeof sc); memcpy(hh,h,sizeof hh); for(int i=0;i<N;i++){ if(comp[i]==cb) comp[i]=ca,h[i]+=sh; if(comp[i]==ca) lo=min(lo,h[i]),hi=max(hi,h[i]); } if(hi-lo<LV){ u64 o=cur; int in=(dg[a]==1)+(dg[b]==1); if(ninn+in<=SI){ ninn+=in; dg[a]++; dg[b]++; cur|=S(a,d); rec(d-1); cur=o; dg[a]--; dg[b]--; ninn-=in; } } memcpy(comp,sc,sizeof sc); memcpy(h,hh,sizeof hh); } }
int main(int c,char**v){ E1=getenv("ODD1"); // ODD1=1: only labellings with two levels except at most one leaf
  H=atoi(v[1]); if(c>2) LV=atoi(v[2]); if(getenv("INNER")) SI=atoi(getenv("INNER")); // INNER=s: the opponent keeps the tree at <= s inner nodes
  unordered_map<u64,int> nxt; bool top=true;
  for(N=H-1;N>=2;N--){ id.clear(); tr.clear(); cur=0; for(int i=0;i<N;i++) comp[i]=i,h[i]=0; rec(N-1); unordered_map<u64,int> now; long nl=0; int dead[K+1]={0},cov=0; long live[K+1]={0}; string ex[K+1];
    
    #pragma omp parallel for schedule(dynamic,1)
    for(size_t ti=0;ti<tr.size();ti++){ Tr&t=tr[ti]; int m=t.f.size(); int rad=99,mx=0; unsigned full=(1u<<t.no)-1; if(t.sat) full&=~t.lm; vector<vector<unsigned>> M(m,vector<unsigned>(K+1,0));
      for(int i=0;i<m;i++){ u64 k=t.f[i].k; int hh[24]; memset(hh,99,sizeof hh); hh[0]=0; bool ch=true; while(ch){ ch=false; for(int d=1;d<N;d++){ int a=P(k,d),b=a+d; bool x=hh[a]<50&&hh[a]>-50,y=hh[b]<50&&hh[b]>-50; if(x&&!y) hh[b]=hh[a]+1,ch=true; if(y&&!x) hh[a]=hh[b]-1,ch=true; } } int lo=99,hi=-99; for(int q=0;q<N;q++) lo=min(lo,hh[q]),hi=max(hi,hh[q]);
        for(int g=0;g<=N;g++){ int kk=0; bool ok=true; for(int e=N-1;e;e--){ int a=P(k,e); if(a<g&&a+e>=g){ if(kk!=N-1-e){ ok=false; break; } kk++; } } if(!ok) continue; int l=N-kk; u64 nk=0; for(int e=1;e<N;e++){ int a=P(k,e),b=a+e; int na=a+(a>=g),nb=b+(b>=g); nk|=S(na,nb-na); }
          for(int s=0;s<2;s++){ int w=s?g+l-1:g-l; if(w<0||w>=N) continue; int hn=hh[w]+(s?-1:1); if(max(hi,hn)-min(lo,hn)>=LV) continue; u64 z=nk|S(s?g:g-l,l); if(E1&&!odd1(z,N+1)) continue; int al=(1<<(K+1))-1; if(!top){ auto it=nxt.find(min(z,mir(z,N+1))); if(it==nxt.end()){ if(full>>t.f[i].orb[w]&1) puts("BUG"),exit(1); continue; } al=it->second; } for(int j=0;j<=K;j++) if(al>>j&1) M[i][j]|=1u<<t.f[i].orb[w]; } } }
      vector<u64> mk(m); for(int i=0;i<m;i++) mk[i]=mir(t.f[i].k,N); vector<char> any(K+1,0); vector<int> res(m); long lv[K+1]={0};
      for(int i=0;i<m;i++){ unsigned acc[K+1]={0}; int al=0; for(int j=K;j>=0;j--){ acc[j]=M[i][j]; } bool need=false; for(int j=0;j<=K;j++) if((acc[j]&full)!=full) need=true;
        if(need) for(int q=0;q<m;q++){ auto df=[&](u64 x){ x|=x>>1; x|=x>>2; return __builtin_popcountll(x&0x1111111111111111ull); }; int d=min(df(t.f[i].k^t.f[q].k),df(t.f[i].k^mk[q])); for(int j=d;j<=K;j++) acc[j]|=M[q][j]; }
        for(int j=0;j<=K;j++) if((acc[j]&full)==full) al|=1<<j,any[j]=1,lv[j]++; for(int j=0;j<=K;j++) if(al>>j&1){ rad=min(rad,j); mx=max(mx,j); break; } if(!top||N<13||!getenv("TOPONLY")) res[i]=al; }
      #pragma omp critical
      { nl+=m; cov=max(cov,mx); if(getenv("COV")&&mx>=atoi(getenv("COV"))) printf("   some labelling needs %d: %s (%d labellings)\n",mx,t.name.c_str(),m); for(int j=0;j<=K;j++) live[j]+=lv[j]; if(!getenv("TOPONLY")) for(int i=0;i<m;i++) now[t.f[i].k]=res[i]; if(getenv("RAD")&&rad>=atoi(getenv("RAD"))) printf("   needs k=%d at n=%d: %s  (%d labellings)\n",rad,N,t.name.c_str(),m);
      for(int j=0;j<=K;j++) if(!any[j]){ dead[j]++; if(ex[j].empty()||t.name.size()<ex[j].size()) ex[j]=t.name; } } }
    printf("n=%2d trees %4zu labellings/mirror %7ld | k: lost trees (share of labellings alive)",N,tr.size(),nl); for(int j=0;j<=min(K,N-1);j++) printf("  %d:%d(%.2f)",j,dead[j],(double)live[j]/nl); printf("  farthest labelling %d\n",cov); fflush(stdout); nxt.swap(now); top=false; if(getenv("TOPONLY")) break; } }
