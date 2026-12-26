#include "rooms.cpp"
// adv SECONDS SEED KM THR : adversary against the library; an instance with room < THR gets a full search
int main(int ac,char**av){ D secs=atof(av[1]); int seed=atoi(av[2]),KM=atoi(av[3]); D THR=atof(av[4]); if(getenv("MU"))MU=atof(getenv("MU")); enumerate(); fprintf(stderr,"signatures %zu %zu %zu\n",all[1].size(),all[2].size(),all[3].size());
 vector<Sig> lib; map<string,long> wins; D t0=omp_get_wtime(); long full=0; vector<pair<D,string>> ends;
 #pragma omp parallel
 for(long it=omp_get_thread_num();;it+=omp_get_num_threads()){ if(omp_get_wtime()-t0>secs) break; mt19937_64 g(seed*7919ull+it); uniform_real_distribution<D> U(0,1); normal_distribution<D> N(0,1);
  int ns=2+g()%4; vector<D> b(ns-1),sl(ns); D xf,tf; Inst I; do{ for(auto&x:b)x=U(g); sort(b.begin(),b.end()); D a[3]={1/3.,.5,2/3.}; for(auto&x:sl) x=g()%3?a[g()%3]:1/3.+U(g)/3; xf=g()%3?U(g):1; tf=g()%2?1:.5+U(g)/2; }while(!build(I,b,sl,xf,tf));
  Sig bs; D bc[6];
  auto eval=[&](const Inst&J,D stop)->D{ vector<Sig> L; 
   #pragma omp critical(lib)
   L=lib; D v=-1; for(auto&s:L){ D c[6]; D r=room(s,J,c); if(r>v){v=r;bs=s;copy(c,c+6,bc);} if(v>stop) return v; }
   if(v<THR){ D w=-1; Sig ws; for(int k=1;k<=KM;k++) { for(auto&s:all[k]){ D c[6]; D r=room(s,J,c,k==3?14:40); if(r>-0.02&&r>w-0.02){ r=room(s,J,c); if(r>w){w=r;ws=s;} } } if(w>THR+0.01) break; }
     if(w>v+1e-5){ v=w; bs=ws; D c[6]; room(ws,J,bc); 
      #pragma omp critical(lib)
      { lib.push_back(ws); full++; } } }
   return v; };
  D cur=eval(I,9); for(int s=0;s<150&&omp_get_wtime()-t0<secs;s++){ auto b2=b;auto s2=sl;D x2=xf,t2=tf; D sc=.1*pow(.02,U(g)); int w=g()%4; if(w==0) b2[g()%b2.size()]+=sc*N(g); else if(w==1){D&q=s2[g()%ns];q=min(2/3.,max(1/3.,q+1.5*sc*N(g)));} else if(w==2)x2=min(1.,x2+3*sc*N(g)); else t2=min(1.,t2+sc*N(g)); Inst J; if(x2<=0||!build(J,b2,s2,x2,t2)) continue; D v=eval(J,cur+1e-9); if(v<=cur){cur=v;b=b2;sl=s2;xf=x2;tf=t2;I=J;} }
  cur=eval(I,9);
  #pragma omp critical(lib)
  { ends.push_back({cur,""}); printf("room %.4f ",cur); show(I); if(cur>-0.9){ printf(" | %s cuts",name(bs).c_str()); for(int i=0;i<=bs.l.k;i++) printf(" %.3f",bc[i]); wins[name(bs)]++; } puts(""); } }
 sort(ends.begin(),ends.end()); fprintf(stderr,"walks %zu, least room %.4f, library %zu\n",ends.size(),ends.empty()?0:ends[0].first,lib.size()); for(auto&s:lib) fprintf(stderr,"  lib %s wins %ld\n",name(s).c_str(),wins[name(s)]); }
