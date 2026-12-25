// Tail Lemma (section 3): 28..32 nodes every word, 33..35 the words with steps 5..L-2 leafed. tails N1 [LO HI TAILTO]
#include "tab.h"
int main(int c,char**v){ int N1=atoi(v[1]),lo=c>2?atoi(v[2]):28,hi=c>3?atoi(v[3]):32,to=c>4?atoi(v[4]):35; Tab T(N1,hi,7); long TA=0,TS=0,TO=0;
  auto small=[&](Word&w,u64*got){ int L=w.L,A=w.A(),G=w.G(); string s=w.str(); 
    if(w.n()<=11){ for(int p=0;p<A;p++) for(int q=0;q<G;q++){ Search S; S.full=true; if(L==1? p==q : (((L&1)&&p==q)?false:S.find(s,p,q,1,0))) got[p]|=1ull<<q; } return; }
    joins(T,w,A,got,0); Word r; r.start(&T); for(int k=L-1;k>=0;k--) r.push(w.b[k]); u64 g2[24]; joins(T,r,G,g2,0); for(int q=0;q<G;q++) for(int p=0;p<A;p++) if(g2[q]>>p&1) got[p]|=1ull<<q;
    Search S; S.rng+=w.ip[L]*7919; for(int p=0;p<A;p++) for(int q=0;q<G;q++) if(!(got[p]>>q&1)&&allowed(s,p,q)&&S.find(s,p,q,4,200)) got[p]|=1ull<<q; };
  auto test=[&](Word&w,u64*got,long&al,long&ex,long&se,long&op){ string s=w.str(); int G=w.G(),A=w.A(); bool same=w.L&1; Search S; S.rng+=w.ip[w.L]*31+w.n(); 
    for(int t=0;t<G;t++) for(int par=0;par<2;par++){ bool a=false,all=true; for(int d=1;d<=6;d++) if(d%2==par&&!(same&&d==t)){ bool k=allowed(s,d,t); a|=k; all&=k; } if(a!=all){ printf("DEPENDS ON d: %s %d\n",s.c_str(),t); exit(1);} if(!a){ ex++; continue; } al++;
      bool ok=false; for(int d=1;d<=6;d++) if(d%2==par&&d<A-1) ok|=got[d]>>t&1; if(ok) continue; se++; for(int k=1;k<200&&!ok;k++) for(int d=1;d<=6&&!ok;d++) if(d%2==par&&!(same&&d==t)) ok=S.find(s,d,t,k,300); if(!ok){ op++; printf("OPEN %s t=%d parity %d\n",s.c_str(),t,par); } } };
  for(int n=1;n<=hi;n++){ T.alloc(n); long W=0,al=0,ex=0,se=0,op=0; every(T,n,[&](Word&w){ u64 got[24]={0}; long a=0,e=0,f=0,o=0; if(n<=N1) small(w,got); else { joins(T,w,7,got,0); u64 g2[24]; Word r; r.start(&T); for(int k=w.L-1;k>=0;k--) r.push(w.b[k]); joins(T,r,w.G(),g2,0); for(int q=0;q<w.G();q++) for(int p=0;p<7;p++) if(g2[q]>>p&1) got[p]|=1ull<<q; }
      if(n>=lo) test(w,got,a,e,f,o); u32*x=T.at(n,w.ip[w.L]); for(int p=0;p<std::min(T.st[n],w.A());p++) x[p]=got[p];
      #pragma omp critical
      { W++; al+=a; ex+=e; se+=f; op+=o; } }); if(n>=lo){ printf("%d nodes: %ld words, allowed %ld, excluded %ld, searched %ld, OPEN %ld\n",n,W,al,ex,se,op); fflush(stdout); TA+=al; TS+=se; TO+=op; } }
  for(int n=hi+1;n<=to;n++){ long W=0,al=0,ex=0,se=0,op=0; for(int i=0;i<16;i++) for(int j=0;j<4;j++){ string a; for(int k=0;k<4;k++) a+=(i>>k&1)?'1':'0'; string b{(j&1)?'1':'0',(j&2)?'1':'0'}; int r=n-nodes(a)-nodes(b); if(r%2) continue; string s=a+string(r/2,'1')+b; if(s.find("000")!=string::npos) continue;
      W++; Word w; w.start(&T); for(char ch:s) w.push(ch=='1'); u64 got[24]={0}; test(w,got,al,ex,se,op); } printf("%d nodes, steps 5..L-2 leafed: %ld words, allowed %ld, excluded %ld, all searched (%ld), OPEN %ld\n",n,W,al,ex,se,op); TA+=al; TS+=se; TO+=op; }
  printf("Tail Lemma: allowed %ld, searched %ld, OPEN %ld\n",TA,TS,TO); }
