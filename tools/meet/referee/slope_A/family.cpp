// Kinds C, Z, E at 27..84 nodes. All pairs of 1^a and 1^a 0 1^b by joins inside this class (cuts of such words stay in
// it), from the tables to 42 nodes. usage: family TABLE LEFT
#include "ref.h"
int main(int c,char**v){ static Tab T; T.load(v[1],NT); map<string,vector<u64>> M; FILE*o=fopen(v[2],"w"); long tot=0,left=0,exc=0;
  auto run=[&](W w){ Sz s=sizes(w); int G=(s.L&1)?s.A:s.B; CHECK(s.A<=60&&G<=60); vector<u64> R(s.A,0); if(s.n<=NT){ const u32*t=T.get(w.data(),s.L,s.n); for(int a=0;a<s.A;a++) R[a]=t[a]; }
    else { string z=str(w); int a[2]={0,0},gs=(s.L-1)&1; for(int i=1;i<s.L;i++){ a[(i-1)&1]++; a[!((i-1)&1)]+=w[i-1]; int P=a[(i-1)&1],Q=(i&1?s.B:s.A)-a[i&1]; auto&X=M.at(z.substr(0,i)); auto&Y=M.at(z.substr(i)); for(int p=0;p<a[0];p++) for(int b=0;b<P;b++) if(X[p]>>b&1){ int d=P-1-b; if(d<Q) R[p]|=Y[d]<<a[gs]; } }
      for(int p=0;p<s.A;p++) for(int q=0;q<G;q++) if(R[p]>>q&1) R[s.A-1-p]|=1ull<<(G-1-q); }
    M[str(w)]=R; if(s.n<27) return; int zeros=count(w.begin(),w.end(),0); bool C=!zeros,Z=zeros==1&&!w[0],E=zeros==1&&s.L>=2&&!w[s.L-2]&&w[s.L-1]; if(!C&&!Z&&!E) return; int m=mu(s.n);
    for(int p=0;p<3;p++) for(int q=0;q<G;q++){ bool ask=(C&&q>=m-1)||(Z&&p<2&&q>=m-1)||(E&&p==2&&q>=m); if(!ask||((s.L&1)&&p==q)) continue; if(!allowed(w,p,q)){ exc++; if(R[p]>>q&1) printf("EXCLUDED BUT MET %s %d %d\n",str(w).c_str(),p,q); continue; } tot++; if(!(R[p]>>q&1)){ left++; fprintf(o,"%s %d %d\n",str(w).c_str(),p,q); } } };
  for(int n=1;n<=84;n++) for(int z=0;z<2;z++){ if((n-z)%2) continue; int k=(n-z)/2; if(!z){ run(W(k,1)); continue; } for(int a=0;a<=k;a++){ W w(k+1,1); w[a]=0; run(w); } }
  printf("C,Z,E 27..84: allowed %ld excluded %ld not by joins %ld\n",tot,exc,left); }
