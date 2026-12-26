// Rows "17 to N nodes" of section 6: EVERY word is written out, no merging. enum N1 N2 N3 FLAT [save]
#include "tab.h"
#include <chrono>
#include <atomic>
static double now(){ return std::chrono::duration<double>(std::chrono::steady_clock::now().time_since_epoch()).count(); }
int main(int c,char**v){ int N1=atoi(v[1]),N2=atoi(v[2]),N3=atoi(v[3]),FLAT=atoi(v[4]); const char*we=getenv("WIDE"); int WD=we?atoi(we):7; Tab T(N1,N2,WD); int LO[200]; for(int m=0;m<200;m++) LO[m]=m<=FLAT?4:mu(m);
  if(getenv("THR")){ string s=getenv("THR"); size_t i=0; while(i<s.size()){ int a,b; sscanf(s.c_str()+i,"%d:%d",&a,&b); LO[a]=b; i=s.find(',',i); if(i==string::npos) break; i++; } } /* smaller first place at single sizes */
  double t0=now(); FILE*lf= c>6?fopen(v[6],"w"):0; FILE*in=c>5?fopen(v[5],"rb"):0; int have=0; // v[5]: file with the tables to N1 (read if it is there, else written)
  if(in){ for(int n=1;n<=N1;n++){ T.alloc(n); if(fread(T.F[n].data(),4,T.F[n].size(),in)!=T.F[n].size()) return 1; } fclose(in); have=N1; }
  for(int n=have+1;n<=N3;n++){ bool store=n<=N2, small=n<=N1; if(store) T.alloc(n); std::atomic<long> W{0},al{0},se{0},open{0},ex{0},bad{0},full{0},fullopen{0};
    every(T,n,[&](Word&w){ W++; string s; int L=w.L,G=w.G(),A=w.A(); u64 got[24]={0}; 
      if(n<=12){ s=w.str(); for(int p=0;p<A;p++) for(int q=0;q<G;q++){ Search S; S.full=true; if(L==1? p==q : (((L&1)&&p==q)?false:S.find(s,p,q,1,0))) got[p]|=1ull<<q; } }
      else if(small){ joins(T,w,A,got,0); { Word r; r.start(&T); for(int k=L-1;k>=0;k--) r.push(w.b[k]); u64 g2[24]; joins(T,r,G,g2,0); for(int q=0;q<G;q++) for(int p=0;p<A;p++) if(g2[q]>>p&1) got[p]|=1ull<<q; } s=w.str(); Search S; S.rng+=w.ip[L]*7919+n; for(int p=0;p<A;p++) for(int q=0;q<G;q++) if(!(got[p]>>q&1)&&allowed(s,p,q)){ full++; if(S.find(s,p,q,n<17?60:6,200)){ got[p]|=1ull<<q; } else if(p<2&&q>=4&&n>=17&&S.find(s,p,q,4000,1000)) got[p]|=1ull<<q; else fullopen++; } }
      else { int lo=LO[n]; u64 nd=((1ull<<G)-1)&~((1ull<<lo)-1),need[24]={nd,nd}; int p1= store?WD:2; joins(T,w,p1,got,store?0:need);
        if((need[0]&~got[0])||(need[1]&~got[1])||n<=34){ s=w.str(); Search S; S.rng+=w.ip[L]*7919+n; for(int p=0;p<2;p++) for(int q=lo;q<G;q++) if(!(got[p]>>q&1)&&allowed(s,p,q)){ se++; if(lf){
             #pragma omp critical
             fprintf(lf,"%s %d %d\n",s.c_str(),p,q); } if(S.find(s,p,q,400,300)) got[p]|=1ull<<q; else { open++; printf("OPEN %d %s %d %d\n",n,s.c_str(),p,q);} } } }
      // count what the statement asks, and look that nothing excluded was ever found
      if(n>=17&&(n<=42)){ if(s.empty()) s=w.str(); int lo=LO[n]; for(int p=0;p<2;p++) for(int q=0;q<G;q++){ bool a=allowed(s,p,q),g=got[p]>>q&1; if(!a&&g){ bad++; printf("EXCLUDED BUT FOUND %s %d %d\n",s.c_str(),p,q);} if(q>=lo){ if(a){ al++; if(!g&&small){ if(p<2){ open++; printf("OPEN %d %s %d %d\n",n,s.c_str(),p,q);} } } else ex++; } } }
      if(store){ u32*f=T.at(n,w.ip[L]); for(int p=0;p<std::min(T.st[n],A);p++) f[p]=got[p]; } });
    printf("%2d nodes: %ld words, allowed %ld, excluded %ld, searched %ld, OPEN %ld, excluded-but-found %ld | tables: searched %ld, not found %ld | %.0f s\n",n,(long)W,(long)al,(long)ex,(long)se,(long)open,(long)bad,(long)full,(long)fullopen,now()-t0); fflush(stdout);
    if(n==N1&&!have&&c>5){ FILE*f=fopen(v[5],"wb"); for(int k=1;k<=N1;k++) fwrite(T.F[k].data(),4,T.F[k].size(),f); fclose(f); } } }
