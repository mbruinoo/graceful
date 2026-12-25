// long search for single demands. stdin: lines "OPEN word node N place t wishes k1 k2" (as dir prints) or "word node place k1 k2". usage: one SECONDS < demands
// every seed uses its own restart length (1e3 to 1e6 steps). A labelling is printed node by node and tested from the definition.
#include "core.h"
#include <iostream>
#include <sstream>
#include <atomic>
int main(int c,char**v){ double sec=atof(v[1]); std::string ln; while(std::getline(std::cin,ln)){ for(auto k:{"OPEN","node","place","wishes"}) { size_t q=ln.find(k); if(q!=std::string::npos) ln.erase(q,strlen(k)); } std::istringstream is(ln); std::string s; int x,t,a,b; if(!(is>>s>>x>>t>>a>>b)) continue; Word w(s); std::atomic<bool> stop{false}; double t0=omp_get_wtime();
  std::atomic<long> tried{0};
  #pragma omp parallel
  { int id=omp_get_thread_num(); Search S(id*7919+std::hash<std::string>()(ln)); S.init(w); static const long B[4]={1000,10000,100000,1000000}; u64 m1=wishMask(a,w.m[0]),m2=wishMask(b,w.m[(w.L-1)&1]);
    while(!stop&&omp_get_wtime()-t0<sec){ tried+=B[id%4]; if(S.find(x,t,m1,m2,1,B[id%4])){
      #pragma omp critical
      if(!stop){ stop=true; REQ(checkLab(w,S.p)&&S.p[x]==t); std::cout<<"MET "<<ln<<" |"; for(int q:S.p) std::cout<<" "<<q; std::cout<<std::endl; } } } }
  if(!stop) std::cout<<"NOT MET "<<ln<<" allowed "<<allowedD(w,x,t,(x>>1)?a:4,(x>>1)==w.L-1?4:b)<<" steps at most "<<tried<<std::endl; } }
