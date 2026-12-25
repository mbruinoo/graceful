// The direct cut followed literally on adversarial families. direct FAM NLO NHI BN SECONDS [mode] [EMPTY 0/1] [seed]
// FAM 0 random; 1 poor first part, rich last part (share 1/3 to b, 2/3 after); 2 nearly all leafed (1 to 5 bare steps); 3 many side switches; 4 two to four stretches of any share, with noise; 5 mix of 1..4
// mode 0: v anywhere, t near R/2, near |X| or x_R, or random; 1: short X (|X| <= 1.1 t), t near R/2; 2: t <= 25; 3: v among the first 20 steps
#include "lay.h"
static mt19937_64 G(1);
static string seg(mt19937_64&g,string w,int n,double sh,double noise,int R){ // extend to n nodes with share sh of side R
  int m=0; for(char c:w) m+=1+(c=='1'); double acc=0; while(m<n){ int i=w.size(); bool onR=(i&1)==R; bool leaf; // rich: O leafed, R bare. poor: R leafed, O bare. half: all leafed
      double u=(g()%1000)/1000.; if(u<noise) leaf=g()%2; else { double x=sh; if(x<=.5){ double p=(x-1/3.)*6; leaf=onR?true:(acc+=p*1.0,acc>=1?(acc-=1,true):false); } else { double p=(2/3.-x)*6; leaf=onR?(acc+=p,acc>=1?(acc-=1,true):false):true; } }
      if(!leaf&&w.size()>=2&&w[w.size()-1]=='0'&&w[w.size()-2]=='0') leaf=true; w+=leaf?'1':'0'; m+=1+leaf; } return w; }
static string make(int fam,int n,mt19937_64&g,int R){ auto U=[&](){return (g()%100000)/100000.;}; if(fam==5) fam=1+g()%4; string w; if(fam==0){ int pr=1+g()%9; while((int)(w.size()+count(w.begin(),w.end(),'1'))<n){ char c=(int)(g()%10)<pr?'0':'1'; if(c=='0'&&w.size()>=2&&w[w.size()-1]=='0'&&w[w.size()-2]=='0')c='1'; w+=c; } return w; }
  if(fam==1){ double b=.5+.35*U(); double nz=g()%2?0:.03*U(); w=seg(g,w,int(b*n),1/3.,nz,R); return seg(g,w,n,2/3.,nz,R); }
  if(fam==2){ w=string(n/2,'1'); if(g()%2) w[0]='0'; if(g()%2) w[w.size()-1]='0'; int k=g()%6; int L=w.size(); int c0=g()%L; for(int i=0;i<k;i++){ int p=g()%3==0?g()%L:g()%2?min<int>(L-1,g()%25):min<int>(L-1,max<int>(0,c0-10+(int)(g()%20))); w[p]='0'; if(!no3(w)) w[p]='1'; } return w; }
  if(fam==3){ int p=4+g()%60; bool rich=g()%2; int m=0; while(m<n){ m=min(n,m+p); w=seg(g,w,m,rich?2/3.:1/3.,0,R); rich=!rich; } return w; }
  int k=2+g()%3; vector<double> b; for(int i=0;i<k-1;i++) b.push_back(U()); sort(b.begin(),b.end()); b.push_back(1); double nz=g()%2?0:.05*U(); double a[3]={1/3.,.5,2/3.}; for(double x:b) w=seg(g,w,int(x*n),g()%2?a[g()%3]:1/3.+U()/3,nz,R); return w; }
int main(int ac,char**av){ int fam=atoi(av[1]),N0=atoi(av[2]),N1=atoi(av[3]),BN=atoi(av[4]); double lim=atof(av[5]); int mode=ac>6?atoi(av[6]):0; bool em=ac>7&&atoi(av[7]); int seed=ac>8?atoi(av[8]):1; TB.build(); completeBlocks(getenv("CBN")?atoi(getenv("CBN")):14); map<string,long> hk; long tot=0,left=0,leftU=0,words=0; int shown=0; double t0=omp_get_wtime();
 #pragma omp parallel
 { mt19937_64 g(seed*1000+omp_get_thread_num()); Blocks B; while(omp_get_wtime()-t0<lim){ int n=N0+g()%(N1-N0+1); int Rp=g()%2; string w=make(fam,n,g,Rp); if(!no3(w)) continue; if(B.used>30000000){ B.mem.clear(); B.used=0; } Word W(w); int L=W.L; bool u=inU(w);
   #pragma omp atomic
   words++;
   for(int it=0;it<12;it++){ int v,lf; int R=g()%4?Rp:!Rp; int RR=W.c(0,L,R); int H=(RR-1)/2; int t=g()%2?H-g()%3:g()%(H+1); if(mode==2) t=g()%26; t=max(0,min(t,H)); 
     if(mode==3) v=g()%20; else if(mode==1||(mode==0&&g()%2)){ double x=mode==1?(g()%1100)/1000.*t:(double)t-6+g()%13; if(g()%3==0){ v=0; while(v<L-1&&W.c(0,v,R)<x)v++; } else { v=0; while(v<L-1&&W.n(0,v)<x) v++; } } else v=g()%L;
     lf=0; if(((v&1)^lf)!=R){ if(W.w[v]=='1') lf=1; else { v++; if(v>=L) continue; if(((v&1))!=R) continue; } } if(v<1&&!em) continue; if(v>=L-1&&!em) continue; if(em&&!lf&&(v==0||v==L-1)) continue; // a spine end is Statement N
     Sol s; bool ok=direct(w,v,lf,t,B,BN,s,em);
     #pragma omp critical
     { tot++; if(ok) hk[s.name]++; else { if(u) leftU++; else { left++; if(shown++<6) printf("LEFT n %d v %d lf %d t %d R %d |X| %d xR %d  %s\n",W.n(0,L),v,lf,t,RR,W.n(0,v),W.c(0,v,R),n<=400?w.c_str():(to_string(L)+" steps").c_str()); 
        if(FILE*f=fopen("/tmp/i3/left.txt","a")){ fprintf(f,"%s %d %d %d\n",w.c_str(),v,lf,t); fclose(f);} } } } } } }
 printf("fam %d n %d-%d BN %d mode %d empty %d: words %ld pairs %ld LEFT %ld (and %ld in words of Theorem U) |",fam,N0,N1,BN,mode,em,words,tot,left,leftU); for(auto&p:hk) printf(" %s:%ld",p.first.c_str(),p.second); puts(""); }
