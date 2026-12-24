// Truth of Candidate V' at small sizes: first step within the first C places, spine node s (not the first) on place t >= T0. A cut next to v into tables first, then search with restarts; 'open' = not found.
// inner_truth TABLES n C words T0 (TABLES from notes/proofs/check_aprime/tables.cpp). Build: g++ -O3 -march=native -std=c++17 -fopenmp -I ../../notes/proofs/check_aprime
#include "tab.h"
struct Q { W w; int S[2], L, s, t, C; long cnt, lim; u64 use[2], sm; vector<int> a; mt19937 rg{7};
 bool go(int i){ if(i==L) return true; if(++cnt>lim) return false; int sd=i&1; u64 fr=~use[sd]&((1ull<<S[sd])-1); if(i==s) fr&=1ull<<t; else if(sd==(s&1)&&i<s) fr&=~(1ull<<t); if(i==0) fr&=(1ull<<C)-1; if(i) fr&=~(sm>>a[i-1]);
  int cd[64],k=0; for(;fr;fr&=fr-1) cd[k++]=__builtin_ctzll(fr); shuffle(cd,cd+k,rg); for(int j=0;j<k;j++){int x=cd[j]; a[i]=x; use[sd]|=1ull<<x; u64 ad=i?1ull<<(x+a[i-1]):0; sm|=ad; if(!w.at(i)){ if(feas(i)&&go(i+1)) return true;} else { int o=!sd; u64 f=~use[o]&((1ull<<S[o])-1)&~(sm>>x); if(o==(s&1)&&i<s) f&=~(1ull<<t);
     for(;f;f&=f-1){int y=__builtin_ctzll(f); use[o]|=1ull<<y; sm|=1ull<<(x+y); if(feas(i)&&go(i+1)) return true; use[o]&=~(1ull<<y); sm&=~(1ull<<(x+y)); if(cnt>lim) break;}} use[sd]&=~(1ull<<x); sm&=~ad; if(cnt>lim) return false;} return false; }
 bool feas(int i){ if(i>=L-1) return true; static thread_local Srch z; z.L=L; z.S[0]=S[0]; z.S[1]=S[1]; z.use[0]=use[0]; z.use[1]=use[1]; z.sm=sm; z.full=(1ull<<(w.n()-1))-1; static thread_local vector<int> dummy; z.a.s=a; return z.feas(i);} };
int main(int c,char**v){ Tables T; if(!T.load(v[1])) return 1; v++; int n=atoi(v[1]),C=atoi(v[2]),N=atoi(v[3]), T0=atoi(v[4]); vector<W> ws; gen(n,ws); mt19937 r(5); shuffle(ws.begin(),ws.end(),r); if((int)ws.size()>N) ws.resize(N); long tot=0,none=0,open=0,hard=0; map<int,long> by; int pr=0;
#pragma omp parallel for schedule(dynamic,1) reduction(+:tot,none,open,hard)
 for(size_t i=0;i<ws.size();i++){ W w=ws[i]; Q q; q.w=w; w.sides(q.S); q.L=w.L; q.C=C; q.a.assign(w.L,0); for(int s=1;s<w.L;s++) { u64 got=0; int r=s&1;
   { W x=w.sub(0,s+1); int A[2]; x.sides(A); int P=A[r]; for(int p=0;p<C&&p<A[0];p++) for(uint32_t m=T.row(x)[p];m;m&=m-1){ int e=__builtin_ctz(m); if(s==w.L-1) got|=1ull<<e; else { W y=w.sub(s+1,w.L); int B[2]; y.sides(B); int d=P-1-e; if(d<B[0]&&T.row(y)[d]) got|=1ull<<e; } } }
   { W x=w.sub(0,s),y=w.sub(s,w.L); int A[2],B[2]; x.sides(A); y.sides(B); int P=A[!r]; for(int p=0;p<C&&p<A[0];p++) for(uint32_t m=T.row(x)[p];m;m&=m-1){ int d=P-1-__builtin_ctz(m); if(d<B[0]&&T.row(y)[d]) got|=1ull<<(A[r]+d); } }
   for(int t=T0;t<q.S[s&1];t++){ tot++; if(got>>t&1) continue; hard++; q.s=s;q.t=t; bool f=false,no=false; for(int k=0;k<60&&!f&&!no;k++){ q.cnt=0;q.lim=k<40?2000:40000; q.use[0]=q.use[1]=q.sm=0; f=q.go(0); if(!f&&q.cnt<=q.lim) no=true; } if(f) continue; if(!no) { open++; } else { none++;
#pragma omp critical
   { by[t]++; if(pr++<10) printf("  none %s step %d place %d of %d\n",w.str().c_str(),s,t,q.S[s&1]); } } } } }
 printf("n %d C %d words %zu pairs %ld not by a cut at v %ld impossible %ld open %ld; by place:",n,C,ws.size(),tot,hard,none,open); for(auto&k:by) printf(" %d:%ld",k.first,k.second); puts(""); }
