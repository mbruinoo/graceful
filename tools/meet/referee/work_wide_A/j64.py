# makes core64.h and jn64.cpp (64-bit masks, needed from 48 nodes on, and joins over pieces above KEEP built on demand) from core.h and jn.cpp
import re
s=open('core.h').read()
s=s.replace("typedef uint32_t u32; typedef uint64_t u64;","typedef uint64_t u64; typedef uint64_t u32; typedef uint32_t w32; // here u32 is 64 bits wide on purpose")
a=s.index("inline u32 wishmask"); b=s.index("\n",a)
s=s[:a]+"inline u32 wishmask(int size,int k){u64 all=(1ull<<size)-1;if(k<0)return all;u64 par=(k&1)?0xaaaaaaaaaaaaaaaaull:0x5555555555555555ull;u64 h=(k&2)?(size>5?((1ull<<(size-5))-1):0):(all&~31ull);return all&par&h;}"+s[b:]
assert not re.search(r"1u<<|~0u\b(?!ll)",s.replace("~0ull",""))
open('core64.h','w').write(s)
t=open('jn.cpp').read()
t=t.replace('#include "core.h"','#include "core64.h"').replace("vector<int> off;vector<u32> d;}; // d[off","vector<int> off;vector<w32> d;}; // d[off")
t=t.replace("1u<<","1ull<<").replace("__builtin_ctz(","__builtin_ctzll(").replace("{V.d=T.d;return true;}","{V.d.assign(T.d.begin(),T.d.end());return true;}").replace("const u32*src=&T.d","const w32*src=&T.d")
# deep joins
t=t.replace("static void joinAll(View&V,const Word&w){ int L=w.L;static thread_local View X,Y;",
"""static int KEEPN,DMAX=0; template<int LV> static void joinT(View&V,const Word&w); static void insideOut(View&V);
template<int LV> static bool gv(View&V,const Word&w){ int n=nodes(w); if(n<=KEEPN)return getView(V,w); if(LV==0||n>DMAX)return false;
  static thread_local unordered_map<u64,View> cache; u64 k=key(w); auto it=cache.find(k); if(it==cache.end()){ if(cache.size()>1500)cache.clear(); View Z; initView(Z,w); joinT<0>(Z,w); insideOut(Z); it=cache.emplace(k,move(Z)).first; } V=it->second; return true; }
template<int LV> static void joinT(View&V,const Word&w){ int L=w.L;static thread_local View X,Y;""")
t=t.replace("if(!getView(X,xw)||!getView(Y,yw))continue;","if(LV==1&&nodes(xw)<=KEEPN&&nodes(yw)<=KEEPN)continue; if(nodes(xw)<LOW||nodes(yw)<LOW)continue; if(!gv<LV>(X,xw)||!gv<LV>(Y,yw))continue;").replace("template<int LV> static void joinT(View&V,const Word&w);","static int LOW=0; template<int LV> static void joinT(View&V,const Word&w);",1)
t=t.replace("joinAll(V,C[i]);insideOut(V);","joinT<0>(V,C[i]);insideOut(V);")
t=t.replace("KEEP=atoi(a[2])","KEEP=KEEPN=atoi(a[2])").replace("for(int v=0;v<n;v++){if(!VM.empty()","""if(n>KEEPN&&!VM.empty()){ bool need=false; for(int v=0;v<n&&!need;v++)if(VM[i]>>v&1){bool f0=T.step[v]==0,fl=T.step[v]==L-1;for(int t=0;t<V.R[v]&&!need;t++)for(int k1=f0?4:0;k1<(f0?5:4)&&!need;k1++)for(int k2=fl?4:0;k2<(fl?5:4)&&!need;k2++){if(R.excluded(v,t,f0?-1:k1,fl?-1:k2))continue;bool g=false;u32*r=V.row(v,t);for(int b=0;b<V.S0;b++)if((m1[k1]>>b&1)&&(r[b]&m2[k2]))g=true;if(!g)need=true;}}
          if(need){deep++;joinT<1>(V,C[i]);insideOut(V);} }
        for(int v=0;v<n;v++){if(!VM.empty()""",1)
t=t.replace("long dem=0,left=0","long deep=0,dem=0,left=0").replace("reduction(+:dem,left","reduction(+:deep,dem,left").replace('searches %ld | %.1fs','searches %ld deep words %ld | %.1fs').replace("exmet,srch,chrono","exmet,srch,deep,chrono")
t=t.replace("CW.resize(NM+1);","DMAX=getenv(\"DMAX\")?atoi(getenv(\"DMAX\")):46;CW.resize(NM+1);",1).replace("[300]","[330]")
t=t.replace('Q.d=V.d;','Q.d.assign(V.d.begin(),V.d.end());')
open('jn64.cpp','w').write(t)
