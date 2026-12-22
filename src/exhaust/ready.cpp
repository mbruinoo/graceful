// ready R n  : statement 2.  T on n nodes (T' = T - y on n-1), deg v >= 3; every kind of leaf y whose parent p is not v is one row.  Finds a line with v on 0 in which y comes off alone.
//              Rows are split: A = p not a leaf of T' ; B = p a leaf of T', no node but v has two leaves in T' ; X = the exception of R*.
// ready W n  : statement 3.  T on n nodes, deg v >= 3, not a star at v: some leaf y not on v comes off alone.
// Every line is re-checked by check.cpp.  Blocks, checkpoints and the list check as in zero.cpp.
#include "solve.h"
#include <omp.h>
bool chkLine(const signed char*,const int*,int,int);bool chkCanon(const signed char*,int);bool chkLess(const signed char*,const signed char*,int);
static int find(Solver&s,const signed char*L,int n,int y,U seed,double&e,long&used){s.load(L,n,y);return s.solve(seed,e,used);}
int main(int c,char**v){bool W=v[1][0]=='W';int n=atoi(v[2]);const int B=16;
 std::string f=std::string("out/")+(W?"w":"r")+std::to_string(n);std::set<long>done;long S[8]={0};double eff=0;
 {std::ifstream i(f+".ck");std::string s;while(std::getline(i,s)){std::istringstream q(s);long b,a[7];double e;std::string end;q>>b;for(long&x:a)q>>x;if(q>>e>>end&&end=="ok"&&done.insert(b).second){for(int j=0;j<7;j++)S[j]+=a[j];eff+=e;}}}
 FILE*ck=fopen((f+".ck").c_str(),"a"),*op=fopen((f+".open").c_str(),"a"),*hd=fopen((f+".hard").c_str(),"a");double t0=omp_get_wtime();static std::atomic<long>nextb{0};
 #pragma omp parallel
 {Gen g(n);Solver s,o;long idx=0;bool more=true;signed char pr[34];long mine=nextb++;
  while(more){while(done.count(mine))mine=nextb++;
   while(more&&(idx>>B)<mine){more=g.next();idx++;}
   if(!more)break;
   long a[7]={0};/* listed, trees, rows A, B, X, hard, zero or open */double e=0;std::string os,hs;bool first=true;
   for(;more&&(idx>>B)==mine;more=g.next(),idx++){a[0]++;
    if(!chkCanon(g.L,n)||(!first&&!chkLess(g.L,pr,n))){fprintf(stderr,"LIST WRONG at %ld\n",idx);exit(3);}first=false;memcpy(pr,g.L,34);
    int d=deg0(g.L,n);if(d<3||d==n-1)continue;a[1]++;
    o.load(g.L,n,-1);int lv[34]={0};for(int i=1;i<n;i++)if(!o.kids[i])lv[o.par[i]]++;
    std::vector<int>ys;for(int y=1;y<n;y++){if(o.kids[y]||o.par[y]==0)continue;bool sk=false;for(int q=y;q>0;q=o.par[q])sk|=o.eq[q];if(!sk)ys.push_back(y);}
    if(W){std::stable_sort(ys.begin(),ys.end(),[&](int x,int y){return lv[o.par[x]]>lv[o.par[y]];});bool ok=false;long us=0;int yy=-1;
     int un=0;for(int y:ys){long u;int q=find(s,g.L,n,y,idx*64+y,e,u);ok=q==1;un|=q<0;us+=u;if(ok){yy=y;break;}}
     if(us>3000*n){a[5]++;hs+=name(g.L,n)+" "+std::to_string(us)+"\n";}
     if(!ok){a[6]++;os+=name(g.L,n)+(un?" OPEN\n":" NONE\n");}else if(!chkLine(g.L,s.lab,n,yy)){fprintf(stderr,"LINE WRONG\n");exit(4);}continue;}
    for(int y:ys){int p=o.par[y],kind;if(o.kids[p]&(o.kids[p]-1))kind=0;else{ // p is a leaf of T'
      int q=o.par[p];bool two=false;for(int i=1;i<n;i++){int l=lv[i]-(i==p)+(i==q);two|=l>=2;}kind=two?2:1;}
     a[2+kind]++;long u;int q=find(s,g.L,n,y,idx*64+y,e,u);bool ok=q==1;
     if(u>3000*n){a[5]++;hs+=name(g.L,n,y)+" "+"ABX"[kind]+" "+std::to_string(u)+"\n";}
     if(!ok){a[6]++;os+=name(g.L,n,y)+" "+"ABX"[kind]+(q?" OPEN\n":" NONE\n");}else if(!chkLine(g.L,s.lab,n,y)){fprintf(stderr,"LINE WRONG\n");exit(4);}}
   }
   #pragma omp critical
   {fputs(os.c_str(),op);fputs(hs.c_str(),hd);fflush(op);fflush(hd);fprintf(ck,"%ld",mine);for(int j=0;j<7;j++)fprintf(ck," %ld",a[j]),S[j]+=a[j];fprintf(ck," %.0f ok\n",e);fflush(ck);eff+=e;}
   mine=nextb++;}
 }
 printf("%s n %d listed %ld trees %ld rows A %ld B %ld X %ld hard %ld no-line %ld steps/case %.1f wall %.1f\n",v[1],n,S[0],S[1],S[2],S[3],S[4],S[5],S[6],eff/std::max(1L,W?S[1]:S[2]+S[3]+S[4]),omp_get_wtime()-t0);}
