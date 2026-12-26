// Search every demand of a list (word p q); each labelling is tested from the definition. usage: settle LIST [threads]
#include "ref.h"
int main(int c,char**v){ ifstream f(v[1]); vector<tuple<string,int,int>> D; string s; int p,q; while(f>>s>>p>>q) D.push_back({s,p,q}); long ok=0,no=0,un=0; map<int,array<long,2>> by; double t0=omp_get_wtime();
  #pragma omp parallel for schedule(dynamic,16) reduction(+:ok,no,un)
  for(size_t i=0;i<D.size();i++){ auto&[s,p,q]=D[i]; W w=word(s); CHECK(allowed(w,p,q)); Search S(i+1); Lab l; int r=S.run(w,p,q,l,100,60); if(r==1&&verify(w,l,p,q)) ok++; else { (r==0?no:un)++;
      #pragma omp critical
      printf("OPEN %s %d %d %s\n",s.c_str(),p,q,r?"unknown":"impossible"); } 
    #pragma omp critical
    { auto&b=by[sizes(w).n]; b[0]++; b[1]+=(r==1); } }
  for(auto&[n,b]:by) printf("n %d demands %ld labelled %ld\n",n,b[0],b[1]); printf("total %zu labelled %ld impossible %ld unknown %ld %.0fs\n",D.size(),ok,no,un,omp_get_wtime()-t0); }
