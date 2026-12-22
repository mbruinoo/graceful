// small N: every half-comb word on n<=N nodes, exact: slots of x that no throat line has (middle one marked m)
#include "lines.h"
int main(int c,char**v){int N=atoi(v[1]);vector<string>a;words(N,2,a);vector<string>r(a.size());map<int,array<long,3>>st;
#pragma omp parallel for schedule(dynamic,1)
 for(size_t i=0;i<a.size();i++){Lines L(a[i]);string s;for(int t=0;t<L.o;t++)if(!L.T[t])s+=" "+to_string(t)+(2*t==L.o-1?"m":"");r[i]=s;}
 for(size_t i=0;i<a.size();i++){auto&x=st[nn(a[i])];x[0]++;if(r[i].size()){bool off=false;stringstream z(r[i]);string t;while(z>>t)off|=t.back()!='m';x[off?1:2]++;if(off||nn(a[i])>=11)printf("%s n=%d :%s\n",a[i].c_str(),nn(a[i]),r[i].c_str());}}
 for(auto&x:st)printf("n=%d words %ld, a slot off the middle impossible %ld, only the middle impossible %ld\n",x.first,x.second[0],x.second[1],x.second[2]);}
