// Part 2 of CLIMB.md. Outer part of a nesting: any numbering of T and a threshold; only the different lengths of the
// edges crossing the threshold are sure to stay apart from a large inner part. Compare the most such lengths with the
// most lengths of a one-colour-low numbering. All numberings, all trees up to n=10.  stdin: "n p1 .. p_{n-1}" per tree.
#include <bits/stdc++.h>
using namespace std;
int main(){
  int n; map<int,array<long,4>>sum;
  while(cin>>n){ vector<int>p(n,0),col(n,0); for(int i=1;i<n;i++){cin>>p[i];col[i]=col[p[i]]^1;}
    vector<int>lab(n); iota(lab.begin(),lab.end(),0); int bip=0,cross=0,all=0;
    do{ unsigned m=0; for(int i=1;i<n;i++)m|=1u<<abs(lab[i]-lab[p[i]]);
      all=max(all,__builtin_popcount(m));
      for(int c=0;c<n-1;c++){ unsigned q=0; bool sep=true;
        for(int i=1;i<n;i++){ int a=lab[i],b=lab[p[i]]; if((a<=c)!=(b<=c)) q|=1u<<abs(a-b); }
        cross=max(cross,__builtin_popcount(q)); }
      int lo=col[min_element(lab.begin(),lab.end())-lab.begin()], k=0; for(int i=0;i<n;i++)k+=col[i]==lo;
      bool ok=true; for(int i=0;i<n;i++) if((lab[i]<k)!=(col[i]==lo)){ok=false;break;}
      if(ok)bip=max(bip,__builtin_popcount(m));
    }while(next_permutation(lab.begin(),lab.end()));
    auto&s=sum[n]; s[0]++; s[1]+=cross>bip; s[2]+=cross<bip; s[3]+=all>bip;
  }
  for(auto&[n,s]:sum) printf("n=%d trees %ld: crossing beats one-colour-low on %ld, falls short on %ld; any numbering beats it on %ld\n",n,s[0],s[1],s[2],s[3]);
}
