// Run 1: gap between ready lines of T' and of T'-z. usage: gap1 nmax
#include "lines.h"
int main(int c,char**v){int nmax=atoi(v[1]);Rows prev;
 for(int n=5;n<=nmax;n++){Rows R;collect(n,R);int N=n-1;vector<pair<const u64,Row>*> rows;for(auto&kv:R)rows.push_back(&kv);
  map<int,long> best,worst;size_t tot=0,mn=1e9;for(auto*r:rows){tot+=r->second.L.size();mn=min(mn,r->second.L.size());}
  vector<string> notes;long noz=0;
  #pragma omp parallel for schedule(dynamic,4)
  for(size_t i=0;i<rows.size();i++){Row&r=rows[i]->second;Tree t;unordered_map<u64,vector<Cut>> C;
    for(auto&M:r.L){build(M,N,t);unsigned m=readyMask(M.a,N);for(int p=1;p<=N;p++)if(m>>p&1){if(t.adj[p].size()<2||hsh(t,0,-1,p)!=rows[i]->first)continue;
      for(int z=1;z<=N;z++)if(t.adj[z].size()==1){int q=t.adj[z][0];if(q==0&&t.adj[0].size()<=3)continue;if(q==p&&t.adj[p].size()<=2)continue;C[hsh(t,0,-1,p,z)].push_back(lift(M,N,z));}break;}}
    int b=99,w=99;string wn,bn;
    for(auto&kv:C){auto it=prev.find(kv.first);if(it==prev.end()){
        #pragma omp critical
        notes.push_back("  MISSING smaller row for "+r.name);continue;}
      int mx=0;auto&S=it->second.L;for(auto&L:S){int d=99;for(auto&k:kv.second){d=min(d,N-1-same(k,L));if(!d)break;}b=min(b,d);mx=max(mx,d);if(mx>=w&&b==0)break;}
      if(mx<w){w=mx;wn=it->second.name;}}
    #pragma omp critical
    {if(C.empty())noz++;else{best[b]++;worst[w]++;if(b>0)notes.push_back("  best gap "+to_string(b)+"  "+r.name+"  ready lines "+to_string(r.L.size()));}}}
  printf("n=%d rows %zu ready lines %zu least %zu no legal z %ld\n best:",n,rows.size(),tot,mn,noz);for(auto&k:best)printf(" %d:%ld",k.first,k.second);printf("\n worst:");for(auto&k:worst)printf(" %d:%ld",k.first,k.second);puts("");sort(notes.begin(),notes.end());for(size_t i=0;i<notes.size()&&i<25;i++)puts(notes[i].c_str());fflush(stdout);prev.swap(R);}
}
