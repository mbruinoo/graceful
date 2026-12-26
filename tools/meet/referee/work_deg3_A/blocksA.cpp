// complete table of blocks: for every pair of strands x, y with k <= K nodes and both choices of side, all codes (p,q,a,b), p <= 4
// out: file of records  kx ky rankx ranky sigma count codes...    code = p | q<<3 | a<<8 | b<<12  (a, b <= 15)
#include "ra.h"
int main(int c,char**v){int K=atoi(v[1]);FILE*o=fopen(v[2],"wb");mutex mu;
 for(int k=(c>3?atoi(v[3]):2);k<=K;k++){atomic<u64>lab{0},codes{0},keys{0};vector<array<int,2>>js;for(int kx=1;kx<k;kx++)js.push_back({kx,k-kx});vector<u64>off{0};for(auto&j:js)off.push_back(off.back()+RK.cnt(j[0])*RK.cnt(j[1])*2);
  par(off.back(),4,[&](int,u64 a,u64 b){for(u64 r=a;r<b;r++){int j=upper_bound(off.begin(),off.end(),r)-off.begin()-1;u64 t=r-off[j];int sg=t&1;t>>=1;u64 cy=RK.cnt(js[j][1]);u32 rx=t/cy,ry=t%cy;W x=RK.unrank(rx,js[j][0]),y=RK.unrank(ry,js[j][1]);
   G g;auto X=g.strand(x,0);int ls=sg?1:0;auto Y=g.strand(y,ls^((y.size()-1)&1));Sol s(g);s.lowv=X.first;s.lowp=4;s.sumprune=getenv("NOSP")==nullptr;static thread_local vector<u64> seen;seen.assign(1024,0);
   s.leaf=[&]{lab++;int p=s.pl[X.first];if(p>4)return false;int q=s.pl[Y.second],A=g.cnt[g.side[X.second]]-1-s.pl[X.second],B=g.cnt[g.side[Y.first]]-1-s.pl[Y.first];if(A>15||B>15||q>31)return false;u32 cd=p|q<<3|A<<8|B<<12;seen[cd>>6]|=1ull<<(cd&63);return false;};s.run();
   vector<u16>cs;for(int i=0;i<1024;i++)for(u64 z=seen[i];z;z&=z-1)cs.push_back(i*64+__builtin_ctzll(z));if(cs.empty())continue;keys++;codes+=cs.size();u32 h[6]={(u32)js[j][0],(u32)js[j][1],rx,ry,(u32)sg,(u32)cs.size()};lock_guard<mutex>l(mu);fwrite(h,4,6,o);fwrite(cs.data(),2,cs.size(),o);}},4);
  printf("k=%d keys %lu of %lu labellings %lu codes %lu\n",k,keys.load(),off.back(),lab.load(),codes.load());fflush(stdout);}
 fclose(o);}
