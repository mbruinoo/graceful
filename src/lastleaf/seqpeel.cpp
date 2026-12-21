// seqpeel.cpp: successive single peels over ALL graceful lines.
// C_k(T; a1..ak): T has a graceful line from which a1 peels alone (T1), then a2 from the result, ..., then ak.
// (Read forwards: a line of T - {a1..ak} that takes T2 inserts of ak, ..., a1, in that order.)
// C_1 for every (T, leaf) on M dots  <=>  every (tree, vertex) on M-1 dots has a T2 slot in some line (t2vert).
// Phase A: enumerate every graceful line on M dots (one of each mirror pair), every peel sequence of length <= K,
//          store the key of (T, a1, .., ak) up to isomorphism.
// Phase B: read every tree on M dots (stdin, ../gentrees.py M), enumerate every sequence (a1 leaf of T, a2 leaf of T-a1,..)
//          and report which keys are missing; also the "exists" forms and choice rules for k = 2.
// usage: python3 ../gentrees.py M | ./seqpeel M K [THREADS]     env VERB=1: list missing cases
#include <bits/stdc++.h>
using namespace std;
int M, K;
struct UF { vector<int> p, s; vector<pair<int,int>> hist; void init(int n){p.resize(n);s.assign(n,1);iota(p.begin(),p.end(),0);hist.clear();}
  int f(int x){ while(p[x]!=x) x=p[x]; return x; }
  bool un(int a,int b){ a=f(a); b=f(b); if(a==b) return false; if(s[a]<s[b]) swap(a,b); p[b]=a; s[a]+=s[b]; hist.push_back({a,b}); return true; }
  void undo(){ auto [a,b]=hist.back(); hist.pop_back(); p[b]=b; s[a]-=s[b]; } };
// key of a tree with an ordered list of marked vertices, rooted at the first; mark i printed as letter 'a'+i
static string encM(int r,int par,const vector<vector<int>>&A,const vector<int>&mk){ vector<string> c; for(int y:A[r]) if(y!=par) c.push_back(encM(y,r,A,mk)); sort(c.begin(),c.end()); string s="("; if(mk[r]>=0) s+=char('a'+mk[r]); for(auto&x:c) s+=x; return s+")"; }
struct Worker { UF uf; int pos[40]; vector<unordered_set<string>> keys; long lines=0;
  vector<vector<int>> A; vector<int> slot, mk; vector<char> pres; vector<int> seq;
  bool peelable(int x,int nn){ // x present leaf (in present tree); T1 on current slots, nn dots
    int px=-1, deg=0; for(int y:A[x]) if(pres[y]){deg++; px=y;} if(deg!=1) return false;
    int s=slot[x], d=abs(s-slot[px]);
    for(int u=0;u<M;u++) if(pres[u] && u!=x) for(int w:A[u]) if(u<w && pres[w] && w!=x){ int a=min(slot[u],slot[w]), b=max(slot[u],slot[w]); if((b-a>d)!=(a<s&&s<b)) return false; }
    return true; }
  void dfs(int depth,int nn){ if(depth>0){ for(int i=0;i<depth;i++) mk[seq[i]]=i; keys[depth].insert(encM(seq[0],-1,A,mk)); for(int i=0;i<depth;i++) mk[seq[i]]=-1; }
    if(depth==K || nn<=2) return;
    for(int x=0;x<M;x++) if(pres[x] && peelable(x,nn)){ int s=slot[x]; pres[x]=0; for(int u=0;u<M;u++) if(pres[u]&&slot[u]>s) slot[u]--; seq.push_back(x);
        dfs(depth+1,nn-1); seq.pop_back(); for(int u=0;u<M;u++) if(pres[u]&&slot[u]>=s) slot[u]++; pres[x]=1; slot[x]=s; } }
  void leaf(){ lines++; A.assign(M,{}); for(int d=1;d<M;d++){ A[pos[d]].push_back(pos[d]+d); A[pos[d]+d].push_back(pos[d]); }
    slot.resize(M); iota(slot.begin(),slot.end(),0); pres.assign(M,1); mk.assign(M,-1); seq.clear(); dfs(0,M); }
  void rec(int d){ if(d==0){ leaf(); return; } for(int a=0;a+d<=M-1;a++){ if(uf.un(a,a+d)){ pos[d]=a; rec(d-1); uf.undo(); } } }
};
int main(int argc,char**argv){ M=atoi(argv[1]); K=atoi(argv[2]); int TH= argc>3? atoi(argv[3]) : 4; bool verb=getenv("VERB")!=nullptr;
  vector<vector<int>> pre; int DEP=min(M-2,5);
  { UF u; u.init(M); int p[40];
    function<void(int)> go=[&](int d){ if(d==M-1-DEP || d==0){ vector<int> v; for(int e=M-1;e>d;e--) v.push_back(p[e]); pre.push_back(v); return; }
      for(int a=0;a+d<=M-1;a++){ if((d==M-1||d==M-2) && a!=0) continue; if(u.un(a,a+d)){ p[d]=a; go(d-1); u.undo(); } } };
    go(M-1); }
  atomic<size_t> nxt(0); vector<Worker> W(TH); vector<thread> T;
  for(int t=0;t<TH;t++) T.emplace_back([&,t]{ Worker&w=W[t]; w.keys.resize(K+1); while(true){ size_t i=nxt++; if(i>=pre.size()) break; w.uf.init(M);
      int d=M-1; bool ok=true; for(int a:pre[i]){ w.pos[d]=a; if(!w.uf.un(a,a+d)) ok=false; d--; } if(ok) w.rec(d); } });
  for(auto&t:T) t.join();
  vector<unordered_set<string>> keys(K+1); long lines=0; for(auto&w:W){ lines+=w.lines; for(int k=1;k<=K;k++) keys[k].insert(w.keys[k].begin(),w.keys[k].end()); }
  printf("M=%d lines (one per mirror pair) %ld\n",M,lines);
  // Phase B
  string line; vector<long> tot(K+1,0), miss(K+1,0); vector<long> treesAll(K+1,0); long trees=0;
  // exists forms: E_k(T,a1) = some sequence a1..ak present.  per k: number of (T,a1) orbits with no continuation
  vector<long> eTot(K+1,0), eMiss(K+1,0);
  // rules for k=2: for (T,x=a1): set of second leaves l (leaves of T-x) by category
  const char* RN[]={"any leaf","neighbour of degree 2 (in T-x)","end of a longest path of T-x","on a vertex of max degree of T-x","farthest from x (in T)","not a sibling of x"};
  const int NR=6; vector<long> rForall(NR,0), rExists(NR,0), rApplic(NR,0), rCases(NR,0);
  map<int,string> firstMiss, firstEMiss;
  while(getline(cin,line)){ if(line.empty()) continue; stringstream ss(line); vector<vector<int>> A(M); int a,b; while(ss>>a>>b){A[a].push_back(b);A[b].push_back(a);} trees++;
    vector<int> mk(M,-1); vector<char> pres(M,1); vector<int> seq;
    auto isLeaf=[&](int x){ int d=0; for(int y:A[x]) if(pres[y]) d++; return d==1; };
    vector<vector<set<string>>> dummy;
    // per k: set of keys of this tree, present or not
    vector<map<string,bool>> kk(K+1);
    map<int,vector<bool>> contOk; // a1 -> per k: some sequence of length k from a1 present
    function<void(int)> go=[&](int depth){ if(depth>0){ for(int i=0;i<depth;i++) mk[seq[i]]=i; string key=encM(seq[0],-1,A,mk); for(int i=0;i<depth;i++) mk[seq[i]]=-1;
        bool pr=keys[depth].count(key); kk[depth][key]=pr; auto&c=contOk[seq[0]]; if(c.empty()) c.assign(K+1,false); if(pr) c[depth]=true; }
      int nn=M-depth; if(depth==K || nn<=2) return;
      for(int x=0;x<M;x++) if(pres[x] && isLeaf(x)){ pres[x]=0; seq.push_back(x); go(depth+1); seq.pop_back(); pres[x]=1; } };
    go(0);
    for(int k=1;k<=K;k++){ for(auto&p:kk[k]){ tot[k]++; if(!p.second){ miss[k]++; if(!firstMiss.count(k)) firstMiss[k]=line+"  key "+p.first; if(verb) printf("MISS k=%d %s | %s\n",k,line.c_str(),p.first.c_str()); } } }
    // exists forms by orbit of a1
    { vector<string> orb(M); for(int v=0;v<M;v++){ vector<int> m2(M,-1); m2[v]=0; orb[v]=encM(v,-1,A,m2); }
      set<string> seen; for(auto&p:contOk){ if(seen.count(orb[p.first])) continue; seen.insert(orb[p.first]);
        for(int k=1;k<=K;k++){ if(M-k<2) continue; eTot[k]++; if(!p.second[k]){ eMiss[k]++; if(!firstEMiss.count(k)) firstEMiss[k]=line+"  a1="+to_string(p.first); if(verb) printf("EMISS k=%d %s | a1=%d\n",k,line.c_str(),p.first);} } } }
    // rules, k = 2
    if(K>=2 && M>=4){ vector<string> orb(M); for(int v=0;v<M;v++){ vector<int> m2(M,-1); m2[v]=0; orb[v]=encM(v,-1,A,m2); } set<string> seen;
      auto bfs=[&](int s,const vector<char>&pr){ vector<int> d(M,-1); d[s]=0; vector<int> q={s}; for(size_t i=0;i<q.size();i++) for(int y:A[q[i]]) if(pr[y]&&d[y]<0){d[y]=d[q[i]]+1;q.push_back(y);} return d; };
      for(int x=0;x<M;x++) if(A[x].size()==1 && !seen.count(orb[x])){ seen.insert(orb[x]);
        vector<char> pr(M,1); pr[x]=0; vector<int> degm(M,0); for(int v=0;v<M;v++) if(pr[v]) for(int y:A[v]) if(pr[y]) degm[v]++;
        int maxdeg=*max_element(degm.begin(),degm.end()); auto d0=bfs(x,vector<char>(M,1));
        // diameter of T-x
        int st=(x==0?1:0); auto e1=bfs(st,pr); int f1=max_element(e1.begin(),e1.end())-e1.begin(); auto e2=bfs(f1,pr); int diam=*max_element(e2.begin(),e2.end());
        int farL=0; for(int l=0;l<M;l++) if(l!=x && degm[l]==1) farL=max(farL,d0[l]);
        vector<bool> anyR(NR,false), allR(NR,true), appl(NR,false);
        for(int l=0;l<M;l++) if(l!=x && degm[l]==1){ int pl=-1; for(int y:A[l]) if(pr[y]) pl=y;
          auto dl=bfs(l,pr); bool endLongest = *max_element(dl.begin(),dl.end())==diam;
          bool cat[NR]={true, degm[pl]==2, endLongest, degm[pl]==maxdeg, d0[l]==farL, pl!=A[x][0]};
          vector<int> m2(M,-1); m2[x]=0; m2[l]=1; bool ok=keys[2].count(encM(x,-1,A,m2))>0;
          for(int r=0;r<NR;r++) if(cat[r]){ appl[r]=true; if(ok) anyR[r]=true; else allR[r]=false; } }
        for(int r=0;r<NR;r++){ rCases[r]++; if(appl[r]){ rApplic[r]++; if(anyR[r]) rExists[r]++; if(allR[r]) rForall[r]++; } } } }
  }
  printf("M=%d trees %ld\n",M,trees);
  for(int k=1;k<=K;k++) printf("  C_%d for every sequence: %ld of %ld (T,a1..a%d) orbits achieved, %ld missing%s%s\n",k,tot[k]-miss[k],tot[k],k,miss[k],miss[k]?"; first: ":"",miss[k]?firstMiss[k].c_str():"");
  for(int k=1;k<=K;k++) printf("  E_%d (some continuation a2..a%d after a given leaf a1): %ld of %ld (T,a1) orbits, %ld missing%s%s\n",k,k,eTot[k]-eMiss[k],eTot[k],eMiss[k],eMiss[k]?"; first: ":"",eMiss[k]?firstEMiss[k].c_str():"");
  if(K>=2) for(int r=0;r<NR;r++) printf("  k=2 rule [%s]: (T,x) cases %ld, rule applies %ld, every such second leaf works %ld, some works %ld\n",RN[r],rCases[r],rApplic[r],rForall[r],rExists[r]);
}
