// single demands that the search by sums does not meet: first give all nodes of the side with fewer nodes their places (random order that
// respects v's place and the wishes), then fill the other side by sums. stdin as for one.cpp; usage: perm SECONDS < demands
#include "core.h"
#include <iostream>
#include <sstream>
#include <atomic>
int main(int c,char**v){ double sec=atof(v[1]); std::string ln; int open=0; while(std::getline(std::cin,ln)){ for(auto k:{"OPEN","node","place","wishes"}) { size_t q=ln.find(k); if(q!=std::string::npos) ln.erase(q,strlen(k)); } std::istringstream is(ln); std::string s; int x,t,a,b; if(!(is>>s>>x>>t>>a>>b)) continue;
  Word w(s); int sd=w.m[0]<=w.m[1]?0:1,m=w.m[sd]; std::vector<int> E; for(int q=0;q<2*w.L;q++) if(isNode(w,q)&&sideOf(q)==sd) E.push_back(q); REQ((int)E.size()==m); double t0=omp_get_wtime(); std::atomic<bool> stop{false}; std::atomic<long> n{0};
  #pragma omp parallel
  { int id=omp_get_thread_num(); std::mt19937_64 g(id*977+5); Search S(id+1); S.init(w); int last=2*(w.L-1); std::vector<int> p(m); for(int i=0;i<m;i++) p[i]=i; auto good=[&](int q,int pl){ if(q==x) return pl==t; if(q==0&&(x>>1)!=0&&!wishOK(a,pl,m)) return false; if(q==last&&(x>>1)!=w.L-1&&!wishOK(b,pl,m)) return false; return true; };
    S.can.assign(S.N,~0ull); S.can[x]&=1ull<<t; if((x>>1)!=0) S.can[0]&=wishMask(a,w.m[0]); if((x>>1)!=w.L-1) S.can[last]&=wishMask(b,w.m[(w.L-1)&1]);
    while(!stop&&omp_get_wtime()-t0<sec){ std::shuffle(p.begin(),p.end(),g); bool ok=true; for(int j=0;j<m;j++) if(!good(E[j],p[j])){ ok=false; break; } if(!ok) continue; n++; S.clear(); for(int j=0;j<m;j++) REQ(S.put(E[j],p[j])); S.budget=20000; if(S.rec([]{return true;})){
      #pragma omp critical
      if(!stop){ stop=true; REQ(checkLab(w,S.p)&&S.p[x]==t); for(int e:{0,last}) if((e>>1)!=(x>>1)) REQ(wishOK(e?b:a,S.p[e],w.m[sideOf(e)])); std::cout<<"MET "<<s<<" "<<x<<" "<<t<<" "<<a<<" "<<b<<" |"; for(int q:S.p) std::cout<<" "<<q; std::cout<<std::endl; } } } }
  if(!stop){ open++; std::cout<<"NOT MET "<<ln<<" orders "<<n<<std::endl; } } std::cout<<"still open "<<open<<std::endl; }
