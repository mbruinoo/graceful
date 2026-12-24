// stdin: "word step kind": lists its usable cuts and the pieces of <= 30 nodes in them, with BAD if listed
#include "cut.h"
int main(int c,char**a){set<pair<string,int>> bad;ifstream f(a[1]);string t,s;int n,v;while(f>>t>>n>>s>>v)bad.insert({s,v});set<pair<string,int>> need;
 auto isbad=[&](Word w,int st,bool lf){WV q{w,st,lf};if(rev(w).b<w.b)q=mir(q);int id=q.st;if(lf)id=q.w.L+__builtin_popcountll(q.w.b&((1ull<<q.st)-1));pair<string,int> k{str(q.w),id};bool b=nodes(w)<18||bad.count(k);if(b)need.insert(k);return b;};
 int st,k;while(cin>>s>>st>>k){Word w=parse(s);printf("%s n=%d step %d kind %d:",s.c_str(),nodes(w),st,k);for(int m=0;m<2;m++){WV q{w,st-1,k==2};if(m)q=mir(q);Pref P;pref(q.w,P);for(int e=1;e<w.L;e++)if(usable(q,e,P)){Word x=sub(q.w,0,e),y=sub(q.w,e,w.L-e);int nx=nodes(x),ny=nodes(y);printf(" [%s%d|%d%s%s]",m?"mirror ":"",nx,ny,nx<=30&&isbad(x,e-1,false)?" x bad":"",ny<=30&&isbad(y,q.st-e,q.lf)?" y bad":"");}}puts("");}
 for(auto&p:need)printf("NEED %s %d\n",p.first.c_str(),p.second);}
