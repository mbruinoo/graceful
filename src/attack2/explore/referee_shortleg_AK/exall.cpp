// independent exhaustive search: top block, offset m, legs given. lengths processed descending.
#include <bits/stdc++.h>
using namespace std;
int m,N,K; vector<int> typ; // distinct leg lengths
vector<int> cnt; // unstarted count per type
int lo,hi; vector<char> used; long long nodes, limit_nodes=0; bool aborted=false;
struct Leg{int end,rem;vector<int> seq;}; vector<Leg> legs; int nstarted=0; int unst;
vector<array<int,2>> sol;
bool dfs(int L){
  if(++nodes>limit_nodes && limit_nodes){aborted=true;return false;}
  if(L<m+1){ // verify
    set<int> lab,len; for(auto&g:legs){int p=0,pl=1e9;for(int x:g.seq){lab.insert(x);int d=abs(x-p);len.insert(d);if(d>=pl){fprintf(stderr,"BAD dec\n");exit(2);}pl=d;p=x;}}
    if((int)lab.size()!=N||(int)len.size()!=N||*lab.begin()!=m+1||*lab.rbegin()!=m+N||*len.begin()!=m+1||*len.rbegin()!=m+N){fprintf(stderr,"BAD verify\n");exit(2);}
    if(getenv("SHOW")){for(auto&g:legs){for(int x:g.seq)printf("%d ",x);printf("| ");}puts("");}
    return getenv("ALL")?false:true; }
  // prune: unstarted legs need distinct unused labels <= L
  if(unst>0){int c=0;for(int v=m+1;v<=L;v++) if(!used[v]) c++; if(c<unst) return false;}
  // start
  if(unst>0 && !used[L]){
    for(size_t t=0;t<typ.size();t++) if(cnt[t]>0){
      cnt[t]--;unst--;used[L]=1;legs.push_back({L,typ[t]-1,{L}});
      bool r=dfs(L-1); if(r) return true;
      legs.pop_back();used[L]=0;unst++;cnt[t]++; if(aborted) return false;
    }
  }
  for(size_t i=0;i<legs.size();i++) if(legs[i].rem>0){
    int e=legs[i].end;
    for(int s=-1;s<=1;s+=2){int v=e+s*L; if(v<lo||v>hi||used[v])continue;
      used[v]=1;legs[i].end=v;legs[i].rem--;legs[i].seq.push_back(v);
      bool r=dfs(L-1); if(r) return true;
      used[v]=0;legs[i].end=e;legs[i].rem++;legs[i].seq.pop_back(); if(aborted) return false;}
  }
  return false;
}
int main(int argc,char**argv){
  m=atoi(argv[1]); long long lim=atoll(argv[2]); map<int,int> c;
  for(int i=3;i<argc;i++) c[atoi(argv[i])]++;
  N=0;K=0; for(auto&p:c){typ.push_back(p.first);cnt.push_back(p.second);N+=p.first*p.second;K+=p.second;}
  lo=m+1;hi=m+N;used.assign(hi+2,0);unst=K;limit_nodes=lim;
  // must be sum-valid: total edges N = lengths count
  bool r=dfs(hi);
  if(aborted) puts("TIMEOUT"); else puts(r?"BLOCK":"NONE");
  fprintf(stderr,"nodes %lld\n",nodes);
}
