// From t to t+2 in layout I (4 known letters a side): no bound gets worse, class by class. With t = 13..62 closed one by one this gives every t >= 13. lem3_period T0 T1
#define main lem3_main
#include "lem3_A.cpp"
#undef main
int main(int ac,char**av){ int T0=atoi(av[1]),T1=atoi(av[2]); UMAX=-1; TB.build(); completeBlocks(14); Blocks B; HitMemo H; int G=4; long n=0,worse=0; vector<string> W; function<void(string&)> gen=[&](string&s){ if((int)s.size()==2*G+1){ W.push_back(s); return; } for(char c:{'0','1'}){ s.push_back(c); if(no3(s)) gen(s); s.pop_back(); } }; string s0; gen(s0);
 for(int t=T0;t<=T1;t++){ long w0=worse; for(auto&w:W) for(int lf=0;lf<=(w[G]=='1');lf++){ Tab a,b; int NC=2+2*(t+2); fill(w,lf,t,NC,B,H,a); fill(w,lf,t+2,NC+4,B,H,b); auto cmp=[&](int x,int y){ for(int r=0;r<2;r++)for(int i=0;i<2;i++)for(int p=0;p<2;p++){ n++; if(b.k[y][r][i][p]<a.k[x][r][i][p]) worse++; } }; cmp(0,0); cmp(1,1); for(int c=2;c<NC;c++) cmp(c,c+4); for(int c=2;c<6;c++) cmp(c,c); } printf("t %d->%d worse %ld\n",t,t+2,worse-w0); H.m.clear(); } printf("compared %ld, worse %ld\n",n,worse); }
