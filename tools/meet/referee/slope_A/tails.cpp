// Tail Lemma at 28..35 nodes (33..35: steps 5..L-2 leafed): every word, every place t of the last step, both parities.
// From the tables; whatever they lack is searched and tested. usage: tails TABLE [M0 = 27]: sizes M0+1..M0+8
#include "ref.h"
int main(int c,char**v){ static Tab T; T.load(v[1],NT); int m0=c>2?atoi(v[2]):27; CHECK(m0+8<=NT); long all=0,allo=0,allm=0;
  for(int n=m0+1;n<=m0+8;n++){ long words=0,al=0,ex=0,open=0,dep=0,cert=0,miss=0; long K=T.cnt[n][0];
    #pragma omp parallel for schedule(dynamic,256) reduction(+:words,al,ex,open,dep,cert,miss)
    for(long k=0;k<K;k++){ W w=T.unrank(n,k); int L=w.size(); if(n>=m0+6){ bool ok=true; for(int i=4;i<L-2;i++) ok&=w[i]; if(!ok) continue; }
      words++; Sz s=sizes(w); int G=(L&1)?s.A:s.B; const u32*M=T.row(n,k); CHECK(s.A>=9);
      for(int t=0;t<G;t++) for(int pi=0;pi<2;pi++){ int a=-1; for(int d=2-pi;d<=s.A-2;d+=2){ if((L&1)&&d==t) continue; int x=allowed(w,d,t); if(a<0) a=x; else if(a!=x) dep++; }
        if(!a){ ex++; continue; } al++; bool ok=false; for(int d=2-pi;d<=6;d+=2) ok|=M[d]>>t&1; if(ok) continue; miss++;
        Lab l; for(int r=4;r<60&&!ok;r+=8) for(int d=2-pi;d<=6&&!ok;d+=2){ if((L&1)&&d==t) continue; Search S(k+7*r); ok=S.run(w,d,t,l,100,r)==1; }
        if(!ok){ open++;
          #pragma omp critical
          printf("OPEN %s t=%d parity %d\n",str(w).c_str(),t,pi); } } }
    printf("n %d words %ld allowed %ld excluded %ld not in tables %ld open %ld (parity depends on d: %ld)\n",n,words,al,ex,miss,open,dep); all+=al; allo+=open; }
  printf("total allowed %ld open %ld\n",all,allo); }
