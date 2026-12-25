// All words to NMAX nodes: which (first place, last place) are possible. Complete search to NB nodes, then the joining
// rule over every cut, then a search for each allowed demand p<=1 (q>=4, and q>=0 to QALL nodes) that no cut gives.
// To QA nodes every allowed pair (any p, q) is searched, to enrich the tables. Above FLAT=38 nodes only q>=mu(n) is searched.
// usage: tables NMAX NB OUT QA
#include "ref.h"
static void enumerate(const W&w,u32*M,Sz s){ // every labelling
  int L=s.L; vector<char> u0(s.A,0),u1(s.B,0),sm(s.n,0); vector<char>*U[2]={&u0,&u1}; int S[2]={s.A,s.B}; int p0=0;
  function<void(int,int)> step=[&](int i,int prev){ if(i==L){ M[p0]|=1u<<prev; return; } int k=i&1;
    for(int x=0;x<S[k];x++) if(!(*U[k])[x]){ if(i&&sm[x+prev]) continue; if(!i) p0=x; (*U[k])[x]=1; if(i) sm[x+prev]=1;
      if(w[i]){ for(int y=0;y<S[!k];y++) if(!(*U[!k])[y]&&!sm[x+y]){ (*U[!k])[y]=1; sm[x+y]=1; step(i+1,x); (*U[!k])[y]=0; sm[x+y]=0; } } else step(i+1,x);
      (*U[k])[x]=0; if(i) sm[x+prev]=0; } };
  step(0,0); }
int main(int c,char**v){ int NM=atoi(v[1]),NB=atoi(v[2]),QA=c>4?atoi(v[4]):0; static Tab T;
  for(int n=1;n<=NM;n++){ T.alloc(n); long K=T.cnt[n][0]; double t0=omp_get_wtime();
    long excl_met=0,alw=0,open=0,found=0,imposs=0,giveup=0,jointall=0,exall=0,joinwrong=0,exmiss=0; vector<tuple<long,int,int>> todo; long rich=0,richf=0;
    #pragma omp parallel for schedule(dynamic,64) reduction(+:excl_met,alw,open,jointall,exall,joinwrong,exmiss)
    for(long k=0;k<K;k++){ W w=T.unrank(n,k); Sz s=sizes(w); u32*M=T.row(n,k); int G=(s.L&1)?s.A:s.B;
      if(n<=NB){ vector<u32> J(s.A,0); if(n>1) T.join(w,s,J.data()); enumerate(w,M,s); for(int p=0;p<s.A;p++){ exall+=__builtin_popcount(M[p]); joinwrong+=__builtin_popcount(J[p]&~M[p]); exmiss+=__builtin_popcount(M[p]&~J[p]); } }
      else T.join(w,s,M);
      for(int p=0;p<s.A;p++) for(int q=0;q<G;q++){ if(s.L==1&&p!=q) continue; if((s.L&1)&&p==q&&s.L>1) continue; bool al=allowed(w,p,q), m=M[p]>>q&1; if(!al&&m) excl_met++; if(p<=1&&q>=thr(n)&&al){ alw++; if(!m){ open++; if(n>NB){
        #pragma omp critical
        todo.push_back({k,p,q}); } } } else if(al&&!m&&n>NB&&n<=QA&&2*p<=s.A-1){
        #pragma omp critical
        todo.push_back({k,p,q}); } } }
    vector<int> res(todo.size()); 
    #pragma omp parallel for schedule(dynamic,1)
    for(size_t i=0;i<todo.size();i++){ auto [k,p,q]=todo[i]; W w=T.unrank(n,k); bool need=p<=1&&q>=thr(n); if(!need&&(T.row(n,k)[p]>>q&1)){ res[i]=1; continue; } Search S(i+1); Lab l; int r=S.run(w,p,q,l,need?100:150,need?56:12); if(r==1) CHECK(verify(w,l,p,q)); res[i]=r; }
    for(size_t i=0;i<todo.size();i++){ auto [k,p,q]=todo[i]; if(!(p<=1&&q>=thr(n))){ rich++; if(res[i]==1){ richf++; T.set(T.unrank(n,k),p,q); } continue; } if(res[i]==1){ T.set(T.unrank(n,k),p,q); found++; } else { if(res[i]==0) imposs++; else giveup++; if(n>=17) printf("OPEN %d %s %d %d %s\n",n,str(T.unrank(n,k)).c_str(),p,q,res[i]?"unknown":"impossible"); } }
    printf("n %d words %ld excluded-but-met %ld | p<=1,q>=thr allowed %ld not by a cut %ld found %ld impossible %ld unknown %ld | exact %ld joins wrong %ld joins miss %ld | other pairs %ld got %ld | %.1fs\n",n,K,excl_met,alw,open,found,imposs,giveup,exall,joinwrong,exmiss,rich,richf,omp_get_wtime()-t0); fflush(stdout); if(n>=30) T.save((string(v[3])+".part").c_str(),n); }
  T.save(v[3],NM);
  }
