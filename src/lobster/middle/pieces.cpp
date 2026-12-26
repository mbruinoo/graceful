// one labelling for every small piece asked by check_tri.py: reads "word e f", writes "word e f places..." (nodes in reading order), or "word e f NONE"
// needs tb.inc: sed "s/int main(int c,char\*\*v)/int build_main(int c,char**v)/" ../anyletters/build.cpp > tb.inc
#include "core.h"
#undef assert
namespace tb {
#include "tb.inc"
}
typedef vector<int> VI;static long LIM=getenv("LIM")?atol(getenv("LIM")):20000000;
static VI piece(const string&w,int e,int f){tb::Lob T(w);int n=T.n(),s=(w.size()-1)&1,A=T.c[0],B=T.c[s];VI r;if(w.size()==1){if(e!=f)return r;r=tb::whole(w,e,f,1000,5);if(w=="0")r={0};return r;}
 if(n<=25){for(long l=2000;l<=LIM&&r.empty();l*=10)r=tb::whole(w,e,f,l,6);return r;}
 if(tb::promised(e,f))return tb::label(w,e,f);r=tb::label(w,A-1-e,B-1-f);for(size_t z=0;z<r.size();z++)r[z]=T.c[T.col[z]]-1-r[z];return r;}
static VI turnword(const string&w,const VI&a){string rw(w.rbegin(),w.rend());tb::Lob X(rw),Y(w);VI o(a.size());int L=w.size();for(int i=0;i<L;i++)for(int z=0;z<=w[i]-'0';z++)o[Y.sp[i]+z]=a[X.sp[L-1-i]+z];return o;}
// the search is random: also ask the same piece backwards and counted from the top
static VI solve(const string&w,int e,int f){VI r;string b(w.rbegin(),w.rend());tb::Lob X(w);int A=X.c[0],B=X.c[(w.size()-1)&1];for(int k=0;k<4&&r.empty();k++){int p=k&2?A-1-e:e,q=k&2?B-1-f:f;r=k&1?piece(b,q,p):piece(w,p,q);if(r.empty())continue;if(k&1)r=turnword(w,r);if(k&2)for(size_t u=0;u<r.size();u++)r[u]=X.c[X.col[u]]-1-r[u];}return r;}
int main(int c,char**v){loadtabs(v[1]);string x;int e,f;while(cin>>x>>e>>f){VI r=solve(x,e,f);cout<<x<<" "<<e<<" "<<f;if(r.empty())cout<<" NONE";for(int y:r)cout<<" "<<y;cout<<"\n";}}
