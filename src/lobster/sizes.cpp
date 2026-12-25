// sizes.cpp: how far do exact tables to M nodes carry, if long words are known only by the sizes of their two sides?
// Guaranteed set R(class)[p] = the places q of the last step met by EVERY word of the class (class: is the first step on the side of the last one,
// G = size of the side of the last step, H = other side), demands excluded by parity or balance counted as met.
// The show line gives, per G, the last q from the top at which some p <= K fails. n <= M: from the exact tables. n > M: q is guaranteed for p if no word (a path of size counts, no 000) avoids all good cuts;
// a cut is good if two neighbouring values d, d+1 are guaranteed on both sides (joining rule), so that both parities are served.
// usage: sizes TABLEPREFIX M NMAX K     (all p; K is the largest p shown)
#include <bits/stdc++.h>
#include <thread>
#include <atomic>
using namespace std; typedef unsigned long long U; typedef unsigned u32;
#include "solve.h"
static string str(U c){string s;while(c>1){s+=char('0'+(c&3));c>>=2;}reverse(s.begin(),s.end());return s;}
static int K;typedef array<U,56> Row;static Row R[2][80][80];static bool ex[2][80][80];
int main(int c,char**v){int M=atoi(v[2]),NM=atoi(v[3]);K=atoi(v[4]);for(auto&a:R)for(auto&b:a)for(auto&r:b)r.fill(~0ull);
 long tdem=0;for(int n=1;n<=M;n++){FILE*f=fopen((string(v[1])+to_string(n)).c_str(),"rb");U w;int A;while(fread(&w,8,1,f)==1){if(fread(&A,4,1,f)!=1)abort();vector<u32> r(A);if((int)fread(r.data(),4,A,f)!=A)abort();string s=str(w);Tree g(s);int L=s.size();bool same=L&1;int G=g.sz[(L-1)&1],H=n-G;Row&t=R[same][G][H];ex[same][G][H]=1;
    for(int p=0;p<A;p++){U m=r[p];if(L==1){t[p]&=m;continue;}U miss=~m&((1ull<<G)-1)&t[p];for(;miss;miss&=miss-1){int q=__builtin_ctzll(miss);if(same&&p==q&&L>1)continue;Demand d;d.add(g.sp[0],p);d.add(g.sp[L-1],q);tdem++;if(g.allowed(d))t[p]&=~(1ull<<q);}t[p]&=(1ull<<G)-1;}}fclose(f);}
 // p == q on the same side is no demand; treat it as not available for joins
 for(int G=1;G<80;G++)for(int H=0;H<80;H++)if(G+H<=M&&G+H>1&&ex[1][G][H])for(int p=0;p<G;p++)if(G+H>3)R[1][G][H][p]&=~(1ull<<p);
 auto show=[&](int n){// smallest q0 with everything from q0 to G-1 guaranteed, worst p; per G
   printf("n=%d:",n);for(int sm=0;sm<2;sm++){printf(sm?" | same":" opp");for(int G=1;G<n;G++){int H=n-G;if(!ex[sm][G][H])continue;int w=0,A0=sm?G:H;for(int p=0;p<=min(K,A0-1);p++){U m=R[sm][G][H][p];if(sm)m|=1ull<<p;int q=G;while(q>0&&(m>>(q-1)&1))q--;w=max(w,q);}printf(" %d:%d",G,w);}}puts("");fflush(stdout);};
 for(int n=15;n<=M;n++)show(n);
 for(int n=M+1;n<=NM;n++){vector<array<int,2>> jobs;for(int sm=0;sm<2;sm++)for(int G=(n-1)/3;G<=(2*n+1)/3+1&&G<n;G++)jobs.push_back({sm,G});atomic<int> nx(0);
  auto work=[&]{for(;;){int id=nx++;if(id>=(int)jobs.size())return;int sm=jobs[id][0],G=jobs[id][1],H=n-G;Row out;out.fill(0);bool any=false;
    // reach without blocking first: does the class exist
    int A=sm?G:H;for(int p=-1;p<=(A-1)/2;p++){for(int q=(p<0?-1:0);q<(p<0?0:G);q++){
      // states [g][h][side of last step: 0 = G, 1 = H][zeros]
      static thread_local char rc[82][82][2][3];for(int a=0;a<=G;a++)for(int b=0;b<=H;b++)memset(rc[a][b],0,6);bool win=true;
      auto step=[&](int g,int h,int s,int z){for(int l=0;l<3;l++){int nz=l?0:z+1;if(nz>2)continue;int g2=g+(s==0?1+(l==2):l>=1),h2=h+(s==1?1+(l==2):l>=1);if(g2>G||h2>H)continue;rc[g2][h2][s][nz]=1;}};
      step(0,0,sm?0:1,0);
      for(int t=1;t<n;t++)for(int g=max(0,t-H);g<=min(t,G);g++){int h=t-g;for(int s=0;s<2;s++){char*z=rc[g][h][s];if(!(z[0]|z[1]|z[2]))continue;bool good=false;
          if(p>=0&&q>=g){int P=s?h:g,Po=s?g:h;bool xs=(s==(sm?0:1));int us=1-s;int YU=us?H-h:G-g,YO=us?G-g:H-h;bool ys=(us==0);if(YU>0){U rx=R[xs][P][Po][p],ry=R[ys][YU][YO][q-g];
              U dx=0;for(int d=0;d<P;d++)if(rx>>(P-1-d)&1)dx|=1ull<<d;if(YU+YO==1){if(ry&1&&dx&1)good=true;}U b=dx&ry;if(b&(b>>1))good=true;}}
          if(good)continue;for(int k=0;k<3;k++)if(z[k])step(g,h,1-s,k);}}
      char*z=rc[G][H][0];if(z[0]|z[1]|z[2])win=false;if(p<0){any=!win;if(!any)break;}else if(win&&!(sm&&p==q))out[p]|=1ull<<q;}if(p<0&&!any)break;}
    for(int p=0;p<=(A-1)/2;p++)for(int q=0;q<G;q++)if(out[p]>>q&1)out[A-1-p]|=1ull<<(G-1-q);if(A&1){int p=A/2;for(int q=0;q<G;q++)if(out[p]>>q&1)out[p]|=1ull<<(G-1-q);}ex[sm][G][H]=any;R[sm][G][H]=out;}};
  vector<thread> h;for(int k=0;k<4;k++)h.emplace_back(work);for(auto&x:h)x.join();show(n);}
}
