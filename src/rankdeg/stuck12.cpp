// Degree-profile census for gap inserts and peels (see NOTES.md).
// Usage: ./prof N   (old lines on N dots; inserts give N+1 dots)
// Profiles = slot-degree sequences. Sets built here:
//   BV[K]  = profiles of all bracket vectors on K dots (one bracket per length 1..K-1, any start, not nec. a tree)
//   TL[K]  = profile -> set of trees (canonical id) having a graceful line with that profile
#include <bits/stdc++.h>
using namespace std;
typedef unsigned long long u64;
int K;
u64 enc(const vector<int>& d){u64 x=0;for(int v:d)x=x*16+v;return x;}
// ---------- bracket vectors
unordered_set<u64> BVset(int K){
  unordered_set<u64> S; vector<int> deg(K,0);
  function<void(int)> rec=[&](int d){
    if(d==0){S.insert(enc(deg));return;}
    for(int a=0;a+d<K;a++){deg[a]++;deg[a+d]++;rec(d-1);deg[a]--;deg[a+d]--;}
  };
  rec(K-1); return S;
}
// ---------- graceful lines
vector<vector<pair<int,int>>> lines(int K){
  vector<vector<pair<int,int>>> out; vector<int> par(K); iota(par.begin(),par.end(),0);
  vector<pair<int,int>> br(K);
  function<int(int)> find=[&](int x){while(par[x]!=x)x=par[x];return x;};
  function<void(int)> rec=[&](int d){
    if(d==0){out.push_back(vector<pair<int,int>>(br.begin()+1,br.end()));return;}
    for(int a=0;a+d<K;a++){int ra=find(a),rb=find(a+d); if(ra==rb)continue; par[ra]=rb; br[d]={a,a+d}; rec(d-1); par[ra]=ra;}
  };
  rec(K-1); return out;
}
// ---------- tree canon (AHU from centre(s))
map<string,int> canonId;
string ahu(int v,int p,const vector<vector<int>>&g){vector<string> c;for(int w:g[v])if(w!=p)c.push_back(ahu(w,v,g));sort(c.begin(),c.end());string s="(";for(auto&x:c)s+=x;return s+")";}
int canon(int n,const vector<pair<int,int>>&E){
  vector<vector<int>> g(n); for(auto[a,b]:E){g[a].push_back(b);g[b].push_back(a);}
  vector<int> dg(n); vector<int> lv; for(int i=0;i<n;i++){dg[i]=g[i].size(); if(dg[i]<=1)lv.push_back(i);}
  int rem=n; while(rem>2){vector<int> nl; for(int v:lv){rem--; for(int w:g[v]) if(--dg[w]==1) nl.push_back(w);} lv=nl;}
  string best; for(int c:lv){string s=ahu(c,-1,g); if(best.empty()||s<best)best=s;}
  if(lv.size()==2){ // edge-centred: root at the edge
    int a=lv[0],b=lv[1]; string sa=ahu(a,b,g),sb=ahu(b,a,g); best="E"+min(sa,sb)+max(sa,sb);}
  auto it=canonId.find(best); if(it!=canonId.end())return it->second; int id=canonId.size(); canonId[best]=id; return id;
}
bool EG(vector<int> b){ sort(b.rbegin(),b.rend()); long s=0; for(int x:b)s+=x; if(s%2)return false; int n=b.size();
  long L=0; for(int k=1;k<=n;k++){L+=b[k-1]; long R=(long)k*(k-1); for(int i=k;i<n;i++)R+=min(b[i],k); if(L>R)return false;} return true;}
vector<int> bvec(const vector<int>&d){int n=d.size(); vector<int> b(n-1); int s=0; for(int j=n-1;j>=1;j--){s+=d[j]-1; b[j-1]=s;} return b;}
vector<int> degs(int n,const vector<pair<int,int>>&L){vector<int> d(n,0);for(auto[a,b]:L){d[a]++;d[b]++;}return d;}
bool graceful(int n,const vector<pair<int,int>>&L){vector<char> s(n,0);for(auto[a,b]:L){int d=abs(b-a);if(d<1||d>=n||s[d])return false;s[d]=1;}return true;}

// Do the 4 trees on 12 dots with no single-peel-reducible line (row 33) fail for degree-order reasons?
// For each line of such a tree and each graceful single peel (leaf l), ask whether the peeled line's slot-degree
// profile is the profile of SOME reducible line of T-l (if not: blocked by degree order alone).
u64 key(const vector<pair<int,int>>&L){ // bracket vector code: starts by length
  int n=L.size()+1; vector<int> a(n,0); for(auto[x,y]:L)a[abs(y-x)]=min(x,y); u64 k=0; for(int d=1;d<n;d++)k=k*16+a[d]; return k;}
vector<pair<int,int>> peel(const vector<pair<int,int>>&L,int x){vector<pair<int,int>> R; for(auto[a,b]:L) if(a!=x&&b!=x) R.push_back({a<x?a:a-1,b<x?b:b-1}); return R;}
int main(int argc,char**argv){
  int K=atoi(argv[1]);
  vector<unordered_set<u64>> RED(K+1); vector<unordered_map<int,unordered_set<u64>>> REDPROF(K+1); // tree -> profiles of reducible lines
  vector<vector<vector<pair<int,int>>>> LL(K+1);
  for(int k=2;k<=K;k++){ LL[k]=lines(k);
    for(auto&L:LL[k]){ bool r=false;
      if(k==2) r=true; else { auto d=degs(k,L); for(int x=0;x<k&&!r;x++) if(d[x]==1){auto P=peel(L,x); if(graceful(k-1,P)&&RED[k-1].count(key(P))) r=true;} }
      if(r){RED[k].insert(key(L)); REDPROF[k][canon(k,L)].insert(enc(degs(k,L)));}
    }
    fprintf(stderr,"k=%d lines %zu reducible %zu\n",k,LL[k].size(),RED[k].size());
  }
  // trees of size K with no reducible line
  map<int,vector<int>> bad; for(size_t i=0;i<LL[K].size();i++){int t=canon(K,LL[K][i]); if(!REDPROF[K].count(t)) bad[t].push_back(i);}
  // Alternative "degree only" test: peeled profile vs profiles of reducible lines of ANY tree on K-1 dots
  unordered_set<u64> anyred; for(auto&[t,s]:REDPROF[K-1]) for(u64 x:s) anyred.insert(x);
  for(auto&[t,idx]:bad){ long nl=idx.size(), stuck=0, peels=0, degblock=0, degblockAny=0, linesAllDeg=0;
    for(int i:idx){ auto&L=LL[K][i]; auto d=degs(K,L); int np=0,nb=0;
      for(int x=0;x<K;x++) if(d[x]==1){auto P=peel(L,x); if(!graceful(K-1,P))continue; np++; peels++;
        int tl=canon(K-1,P); u64 pr=enc(degs(K-1,P)); bool ok=REDPROF[K-1].count(tl)&&REDPROF[K-1][tl].count(pr); if(!ok){degblock++;nb++;} if(!anyred.count(pr))degblockAny++;}
      if(np==0)stuck++; else if(nb==np) linesAllDeg++; }
    auto&L=LL[K][idx[0]]; printf("tree lines %ld: stuck %ld, peels %ld, peel lands on a profile no reducible line of T-l has: %ld (no reducible line of any tree: %ld); lines whose every peel is so blocked %ld of %ld peelable\n   e.g.",nl,stuck,peels,degblock,degblockAny,linesAllDeg,nl-stuck);
    for(auto[a,b]:L)printf(" %d-%d",a,b); printf("\n"); }
}
