// Every caterpillar with n nodes and at most 3 edges per node (word starts and ends with 1 or 01), in or out of class U: which (node, place) are impossible?
// usage: lead n [limit]     search from the definition; "impossible" = complete search
#include "core.h"
static int surplus(const Word&w){int best=99;for(int e=0;e<2;e++){int m=0,mx=0;for(int i=1;i+1<w.L;i++)if(!w.at(i)){m=max(0,m+((i&1)==e?-1:1));mx=max(mx,m);}best=min(best,mx);}return best;}
static int run0(const Word&w){int r=0,b=0;for(int i=1;i+1<w.L;i++){r=w.at(i)?0:r+1;b=max(b,r);}return b;}
int main(int c,char**a){int n=atoi(a[1]);long lim=c>2?atol(a[2]):2000000;vector<Word> C;function<void(Word,int)> g=[&](Word w,int l){if(!l){if(w.L<3)return;if((!w.at(0)&&!w.at(1))||(!w.at(w.L-1)&&!w.at(w.L-2)))return;if(!(rev(w).b<w.b))C.push_back(w);return;}if(l<0)return;g({w.L+1,w.b},l-1);g({w.L+1,w.b|(1ull<<w.L)},l-2);};g({0,0},n);
  long out=0,badout=0,miss=0,lims=0,badin=0;map<pair<int,int>,pair<long,long>> tab;
 #pragma omp parallel for schedule(dynamic,1) reduction(+:out,badout,miss,lims,badin)
  for(size_t i=0;i<C.size();i++){Word w=C[i];bool in=inU(w);if(!in)continue;Tree T(w);Rng r(i+1);Search S(T,r);vector<vector<char>> cov(n);for(int x=0;x<n;x++)cov[x].assign(T.sz[T.side[x]],0);auto take=[&](const int*p){if(!T.check(p))exit(1);for(int x=0;x<n;x++)cov[x][p[x]]=cov[x][T.sz[T.side[x]]-1-p[x]]=1;return true;};
    string o;int k=0;for(int x=0;x<n;x++)for(int t=0;t<(int)cov[x].size();t++)if(!cov[x][t]){if(T.two.size()==1&&T.two[0]==x&&(t&1))continue;int z=-1;for(int j=0;j<30&&z<0;j++)z=S.run({{x,t}},500<<(j/6),true,take);if(z<0)z=S.run({{x,t}},lim,false,take);if(z!=1){k++;if(z<0)lims++;if(k<=4)o+=" ("+string(x<T.L?"spine":"leaf")+" "+to_string(T.step[x]+1)+", "+to_string(t)+" of 0.."+to_string(cov[x].size()-1)+(z<0?" ?":"")+")";}}
    if(!in)out++;if(k){if(in)badin++;else badout++;miss+=k;}
    #pragma omp critical
    {auto&q=tab[{surplus(w),run0(w)}];q.first++;q.second+=k>0;if(k)printf("n=%d %s %s surplus %d longest run %d: %d missing%s\n",n,str(w).c_str(),in?"IN":"out",surplus(w),run0(w),k,o.c_str());}}
  printf("TOTAL n=%d trees %zu, outside the class %ld; trees with a missing place: in %ld, outside %ld; missing %ld, of them undecided %ld\n",n,C.size(),out,badin,badout,miss,lims);for(auto&q:tab)printf("  surplus %d run %d: %ld trees, %ld with a missing place\n",q.first.first,q.first.second,q.second.first,q.second.second);}
