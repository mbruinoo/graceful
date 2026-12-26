// blocksA.cpp with the first end on places 5..9 (stored as 0..4) and q >= 5: own lead, the pairs with both ends away from the extremes
// usage: blocksA K OUT
#include "ra.h"
int main(int c,char**v){ int K=atoi(v[1]); Trie R; R.build(K-1); struct J{int x,y,sg;}; vector<J> js;
  for(int k=2;k<=K;k++) for(int i=1;i<k;i++) for(int x:R.by[i]) for(int y:R.by[k-i]) for(int sg=0;sg<2;sg++) js.push_back({x,y,sg});
  fprintf(stderr,"%zu jobs\n",js.size()); reverse(js.begin(),js.end()); vector<array<u8,280>> out(js.size()); atomic<long> cap{0},sols{0};
  par(js.size(),[&](size_t z,int){ auto&J=js[z]; auto&o=out[z]; o.fill(0); Tree T; auto wx=R.word(J.x),wy=R.word(J.y); T.addword(wx,0); int xl=T.spine.back(); int ns=T.spine.size(); T.addword(wy,J.sg); int A=T.spine[0],B=T.spine[ns],yl=T.spine.back(); // y is stored read from its outer end
    bool same=T.side[xl]==T.side[yl]; vector<int> iso; if(T.deg[A]==0) iso.push_back(A); if(T.deg[B]==0) iso.push_back(B);
    Search S(T); S.caps=true; S.left=200000000; S.okp=[&](int u,int x){ if(u==A&&(x<5||x>9)) return false; if(u==xl&&T.cnt[T.side[xl]]-1-x>6) return false; if(u==yl&&T.cnt[T.side[yl]]-1-x>6) return false; return true; };
    auto rec=[&]{ sols++; int p=S.f[A],q=S.f[B],a=T.cnt[T.side[xl]]-1-S.f[xl],b=T.cnt[T.side[yl]]-1-S.f[yl]; if(p<5||p>9||q<5||q>11||a>6||b>6) return; p-=5; for(int t=0;t<2;t++){ int P=t?a:a-1,Q=t?b-1:b; if(P<0||Q<0||P>5||Q>5||!inT(P,Q)||(same&&P==Q)) continue; int bit=((p*12+q)*6+P)*6+Q; o[bit>>3]|=1<<(bit&7);} };
    function<void(size_t)> fin=[&](size_t i){ if(i==iso.size()){ rec(); return; } int u=iso[i],s=T.side[u]; for(int x=0;x<T.cnt[s];x++) if(S.at[s][x]<0){ S.at[s][x]=u; S.f[u]=x; fin(i+1); S.f[u]=-1; S.at[s][x]=-1; } };
    S.hit=[&]{ fin(0); return false; }; S.dfs(0); if(S.left<0) cap++; });
  FILE*f=fopen(v[2],"wb"); long ne=0,bits=0; for(size_t z=0;z<js.size();z++){ int nb=0; for(u8 b:out[z]) nb+=__builtin_popcount(b); if(!nb) continue; ne++; bits+=nb; fwrite(&js[z],sizeof(J),1,f); fwrite(out[z].data(),280,1,f);} fclose(f);
  printf("K=%d jobs %zu nonempty %ld entries %ld labellings %ld capped %ld\n",K,js.size(),ne,bits,(long)sols,(long)cap); }
