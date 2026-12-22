// "two free ends": exact matrix (slot of x, depth of y) for half-combs in which EVERY F node has 1..2 leaves (F ends too), n<=N.
// Missing pairs, minus: x and y on the same slot (odd length); both outermost / both innermost on opposite sides (even length >=4: brackets n-1 / 1 would have to join them).
#include "lines.h"
int main(int c,char**v){int N=atoi(v[1]);vector<string>a;words(N,2,a);map<array<int,2>,array<long,4>>st;vector<string>out;
#pragma omp parallel for schedule(dynamic,1)
 for(size_t i=0;i<a.size();i++){auto&w=a[i];size_t f=w.find_first_not_of('0');if(f==string::npos||w.size()<4)continue;f%=2;bool ok=true;for(size_t j=f;j<w.size();j+=2)ok&=w[j]!='0';if(!ok)continue;Lines L(w);bool same=w.size()%2;int cy=same?L.o:L.c;long miss=0,corner=0,tot=0;string s;
  for(int t=0;t<L.o;t++)for(int e=0;e<cy;e++){if(same&&e==L.o-1-t)continue;tot++;if(L.T[t]>>e&1)continue;if(!same&&((t==0&&e==cy-1)||(t==L.o-1&&e==0))){corner++;continue;}miss++;s+=" ("+to_string(t)+","+to_string(e)+")";}
#pragma omp critical
  {auto&x=st[{L.n,(int)(w.size()%2)}];x[0]++;x[1]+=miss>0;x[2]+=miss;x[3]+=corner;if(miss&&L.n>=N-1)out.push_back(w+" o="+to_string(L.o)+" c="+to_string(L.c)+":"+s.substr(0,150));}}
 for(auto&x:st)printf("n=%d %s: words %ld, words with another miss %ld (pairs %ld), corner misses %ld\n",x.first[0],x.first[1]?"odd ":"even",x.second[0],x.second[1],x.second[2],x.second[3]);sort(out.begin(),out.end());for(size_t i=0;i<out.size()&&i<30;i++)puts(out[i].c_str());}
