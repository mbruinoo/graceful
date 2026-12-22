// zero n mindeg maxdeg [noleaf] : statement 1.  Every rooted tree on n nodes with mindeg <= deg v <= maxdeg: find a graceful labelling with v on 0; each one re-checked by check.cpp.
// noleaf: only trees without a leaf on v (the rest follow from n-1 nodes: put the leaf on slot N).  Work in blocks of 2^20 consecutive trees of the full list; finished blocks are appended to out/zNAME.ck, so a stopped run resumes.
#include "solve.h"
#include <omp.h>
bool chkLine(const signed char*,const int*,int,int);bool chkCanon(const signed char*,int);bool chkLess(const signed char*,const signed char*,int);
int main(int c,char**v){int n=atoi(v[1]),d0=atoi(v[2]),d1=atoi(v[3]);bool nl=c>4;const int B=20;
 std::string f="out/z"+std::to_string(n)+"_"+v[2]+"_"+v[3]+(nl?"_nl":"");std::set<long>done;long tot=0,seen=0,hard=0,rest=0;double eff=0;
 {std::ifstream i(f+".ck");std::string s;while(std::getline(i,s)){std::istringstream q(s);long b,a,t,h,r;double e;std::string end;if(q>>b>>a>>t>>h>>r>>e>>end&&end=="ok"&&done.insert(b).second){seen+=a;tot+=t;hard+=h;rest+=r;eff+=e;}}}
 FILE*ck=fopen((f+".ck").c_str(),"a"),*op=fopen((f+".open").c_str(),"a"),*hd=fopen((f+".hard").c_str(),"a");double t0=omp_get_wtime();
 #pragma omp parallel
 {Gen g(n);Solver s;long idx=0;long blk=0;int T=omp_get_num_threads(),me=omp_get_thread_num();bool more=true;static std::atomic<long>nextb{0};long mine;signed char pr[34];
  #pragma omp barrier
  mine=nextb++;
  while(more){while(done.count(mine))mine=nextb++;
   while(more&&(idx>>B)<mine){more=g.next();idx++;}
   if(!more)break;
   long a=0,t=0,h=0,r=0;double e=0;std::string os,hs;bool first=true;
   for(;more&&(idx>>B)==mine;more=g.next(),idx++){a++;
    if(!chkCanon(g.L,n)||(!first&&!chkLess(g.L,pr,n))){fprintf(stderr,"LIST WRONG at %ld\n",idx);exit(3);}first=false;memcpy(pr,g.L,34);
    int d=deg0(g.L,n);if(d<d0||d>d1)continue;if(nl&&g.L[n-1]==2)continue;t++;
    s.load(g.L,n,-1);long used;int q=s.solve(idx,e,used);bool ok=q==1;
    if(used>3000*n){h++;hs+=name(g.L,n)+" "+std::to_string(used)+(ok?" ok\n":" open\n");}
    if(!ok){r++;os+=name(g.L,n)+(q?" OPEN\n":" NONE\n");}else if(!chkLine(g.L,s.lab,n,-1)){fprintf(stderr,"LINE WRONG %s\n",name(g.L,n).c_str());exit(4);}
   }
   #pragma omp critical
   {fputs(os.c_str(),op);fputs(hs.c_str(),hd);fflush(op);fflush(hd);fprintf(ck,"%ld %ld %ld %ld %ld %.0f ok\n",mine,a,t,h,r,e);fflush(ck);seen+=a;tot+=t;hard+=h;rest+=r;eff+=e;}
   mine=nextb++;}
 }
 printf("n %d deg %d..%d%s listed %ld searched %ld hard %ld no-line %ld steps/tree %.1f wall %.1f\n",n,d0,d1,nl?" noleaf":"",seen,tot,hard,rest,eff/std::max(1L,tot),omp_get_wtime()-t0);}
