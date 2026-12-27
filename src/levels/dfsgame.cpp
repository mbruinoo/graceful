// Repair game, depth-first opponent.  The tree has a root r and the last leaf l; the opponent may only name nodes on the path r..l (so every
// rooted tree can still be produced).  We exchange the labelling for one of the same marked tree differing in k edges, then the leaf goes in.
// ./dfsgame H LV [root]   value = least k that survives until H nodes.  root = "leaf": the opponent never names r again after the first edge.
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <string>
#include <vector>
#include <map>
#include <unordered_map>
#include <algorithm>
using namespace std; typedef unsigned long long u64; typedef unsigned char B; int N,LV=3,H; bool leafroot=false;
vector<int> adj[24]; string code(int v,int p){ vector<string> c; for(int w:adj[v]) if(w!=p) c.push_back(code(w,v)); sort(c.begin(),c.end()); string s="("; for(auto&q:c) s+=q; return s+")"; }
string mcode(int v,int p,int l,int w0){ vector<string> c; for(int w:adj[v]) if(w!=p) c.push_back(mcode(w,v,l,w0)); sort(c.begin(),c.end()); string s="("; if(v==l) s+="L"; if(v==w0) s+="V"; for(auto&q:c) s+=q; return s+")"; }
void pre(int v,int p,vector<int>&o,vector<int>*A){ int me=o.size(); (void)me; o.push_back(v); vector<pair<string,int>> c; for(int w:adj[v]) if(w!=p) c.push_back({code(w,v),w}); sort(c.begin(),c.end()); for(auto&q:c) pre(q.second,v,o,A); }
struct F{ u64 k; B at[14]; B idx[14]; }; // at[s]=label of standard node s; idx = inverse
struct Tr{ string name; vector<int> par; vector<F> f; }; map<string,int> id; vector<Tr> tr; 
inline int P(u64 k,int d){ return k>>(4*(d-1))&15; } inline u64 S(int a,int d){ return (u64)a<<(4*(d-1)); } u64 mir(u64 k,int n){ u64 r=0; for(int d=1;d<n;d++) r|=S(n-1-P(k,d)-d,d); return r; }
int comp[24],h[24]; u64 cur;
void leaf(){ if(mir(cur,N)<cur) return; for(int i=0;i<N;i++) adj[i].clear(); for(int d=1;d<N;d++){ int a=P(cur,d); adj[a].push_back(a+d); adj[a+d].push_back(a);} string b; int r=0; for(int i=0;i<N;i++){ string c=code(i,-1); if(!i||c<b) b=c,r=i; } vector<int> o; pre(r,-1,o,0); F f; f.k=cur; for(int s=0;s<N;s++) f.at[s]=o[s],f.idx[o[s]]=s; auto it=id.emplace(b,(int)tr.size()); if(it.second){ vector<int> par(N,-1); for(int s=1;s<N;s++) for(int w:adj[o[s]]) if(f.idx[w]<s) par[s]=f.idx[w]; tr.push_back({b,par,{}}); } tr[it.first->second].f.push_back(f); }
void rec(int d){ if(!d){ leaf(); return; } for(int a=0;a+d<N;a++){ int b=a+d,ca=comp[a],cb=comp[b]; if(ca==cb) continue; int sh=h[a]+1-h[b],sc[24],hh[24],lo=99,hi=-99; memcpy(sc,comp,sizeof sc); memcpy(hh,h,sizeof hh); for(int i=0;i<N;i++){ if(comp[i]==cb) comp[i]=ca,h[i]+=sh; if(comp[i]==ca) lo=min(lo,h[i]),hi=max(hi,h[i]); } if(hi-lo<LV){ u64 o=cur; cur|=S(a,d); rec(d-1); cur=o; } memcpy(comp,sc,sizeof sc); memcpy(h,hh,sizeof hh); } }
struct Mat{ B v[14][14]; }; // [root label][last leaf label]
int main(int c,char**v){ H=atoi(v[1]); if(c>2) LV=atoi(v[2]); if(c>3) leafroot=true; unordered_map<u64,Mat> nxt; bool top=true;
  for(N=H-1;N>=2;N--){ id.clear(); tr.clear(); cur=0; for(int i=0;i<N;i++) comp[i]=i,h[i]=0; rec(N-1); unordered_map<u64,Mat> now; int worst=-1,far=0; string wn; 
    #pragma omp parallel for schedule(dynamic,1)
    for(size_t ti=0;ti<tr.size();ti++){ Tr&t=tr[ti]; int m=t.f.size(); static thread_local int cl[14][14][14]; memset(cl,-1,sizeof cl); int C=0; vector<array<int,3>> rep; 
      #pragma omp critical
      { for(int i=0;i<N;i++) adj[i].clear(); for(int s=1;s<N;s++) adj[s].push_back(t.par[s]),adj[t.par[s]].push_back(s); map<string,int> ids; for(int r=0;r<N;r++){ int pr[24]; vector<int> st{r}; pr[r]=-1; while(!st.empty()){ int u=st.back(); st.pop_back(); for(int w:adj[u]) if(w!=pr[u]) pr[w]=u,st.push_back(w); } if(leafroot&&N>1&&adj[r].size()>1) continue; for(int l=0;l<N;l++) if(l!=r&&adj[l].size()==1) for(int w=l;w!=-1;w=pr[w]){ if(leafroot&&w==r&&N>1) continue; string s=mcode(r,-1,l,w); auto q=ids.emplace(s,C); if(q.second) C++,rep.push_back({r,l,w}); cl[r][l][w]=q.first->second; } } }
      vector<B> W((size_t)m*C,99); 
      for(int i=0;i<m;i++){ F&f=t.f[i]; u64 k=f.k; int hh[24]; for(int q=0;q<24;q++) hh[q]=99; hh[0]=0; bool ch=true; while(ch){ ch=false; for(int d=1;d<N;d++){ int a=P(k,d),b=a+d; bool x=hh[a]<50,y=hh[b]<50; if(x&&!y) hh[b]=hh[a]+1,ch=true; if(y&&!x) hh[a]=hh[b]-1,ch=true; } } int lo=99,hi=-99; for(int q=0;q<N;q++) lo=min(lo,hh[q]),hi=max(hi,hh[q]);
        for(int g=0;g<=N;g++){ int kk=0; bool ok=true; for(int e=N-1;e;e--){ int a=P(k,e); if(a<g&&a+e>=g){ if(kk!=N-1-e){ ok=false; break; } kk++; } } if(!ok) continue; int l=N-kk; u64 nk=0; for(int e=1;e<N;e++){ int a=P(k,e),b=a+e; int na=a+(a>=g),nb=b+(b>=g); nk|=S(na,nb-na); }
          for(int s=0;s<2;s++){ int w=s?g+l-1:g-l; if(w<0||w>=N) continue; int hn=hh[w]+(s?-1:1); if(max(hi,hn)-min(lo,hn)>=LV) continue; const Mat*M=0; bool fl=false; if(!top){ u64 z=nk|S(s?g:g-l,l),mz=mir(z,N+1); fl=mz<z; auto it=nxt.find(min(z,mz)); if(it==nxt.end()){ puts("BUG"); exit(1);} M=&it->second; }
            int sw=f.idx[w]; for(int r=0;r<N;r++){ int val=0; if(M){ int rl=f.at[r]; rl+=rl>=g; int yl=g; if(fl) rl=N-rl,yl=N-yl; val=M->v[rl][yl]; } for(int q=0;q<N;q++) if(cl[r][q][sw]>=0){ B&x=W[(size_t)i*C+cl[r][q][sw]]; x=min<int>(x,val); } } } } }
      vector<u64> mk(m); for(int i=0;i<m;i++) mk[i]=mir(t.f[i].k,N); vector<Mat> res(m); vector<int> bestTop(1,99); map<pair<int,int>,int> best; int fr=0;
      for(int i=0;i<m;i++){ vector<B> U(W.begin()+(size_t)i*C,W.begin()+(size_t)(i+1)*C); for(int j=0;j<m;j++){ auto df=[&](u64 x){ x|=x>>1; x|=x>>2; return __builtin_popcountll(x&0x1111111111111111ull); }; B d=min(df(t.f[i].k^t.f[j].k),df(t.f[i].k^mk[j])); const B*w=&W[(size_t)j*C]; B*u=U.data(); for(int q=0;q<C;q++){ B z=w[q]>d?w[q]:d; u[q]=u[q]<z?u[q]:z; } }
        Mat&R=res[i]; memset(&R,0,sizeof R); for(int r=0;r<N;r++) for(int l=0;l<N;l++){ int x=-1; for(int w=0;w<N;w++) if(cl[r][l][w]>=0) x=max<int>(x,U[cl[r][l][w]]); if(x<0) continue; R.v[t.f[i].at[r]][t.f[i].at[l]]=x; fr=max(fr,x); auto q=best.emplace(make_pair(r,l),x); if(!q.second) q.first->second=min(q.first->second,x); } }
      int wb=0; for(auto&q:best) wb=max(wb,q.second);
      #pragma omp critical
      { for(int i=0;i<m;i++) now[t.f[i].k]=res[i]; if(wb>worst||(wb==worst&&t.name<wn)) worst=wb,wn=t.name; far=max(far,fr); } }
    printf("H=%d n=%2d trees %zu  best labelling, worst marked tree: %d  (%s)   worst labelling %d\n",H,N,tr.size(),worst,wn.c_str(),far); fflush(stdout); swap(nxt,now); top=false; } }
