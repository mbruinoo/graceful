// gtest.cpp: over ALL graceful lines of all trees on m dots: for every dot v, the least number of defects
// (missing lengths) over all inserts of one new leaf on v (any gap). Also the least band width W among one-defect
// results (missing - doubled), and the same for inserts landing graceful (L moves).
// usage: ./gtest MMAX
#include <bits/stdc++.h>
using namespace std; typedef unsigned long long u64;
static inline int fnd(int*p,int x){while(p[x]!=x)x=p[x];return x;}
void enumr(int m,int d,int*p,int*L,vector<u64>&out){ if(d==0){u64 k=0;for(int i=1;i<m;i++)k|=(u64)L[i]<<(4*(i-1));out.push_back(k);return;}
  for(int a=0;a+d<m;a++){int q[17];memcpy(q,p,sizeof(int)*m);int x=fnd(q,a),y=fnd(q,a+d);if(x==y)continue;q[x]=y;L[d]=a;enumr(m,d-1,q,L,out);} }
int main(int argc,char**argv){ int MM=atoi(argv[1]);
  for(int m=2;m<=MM;m++){ vector<u64> ks; int p[17],L[17]; for(int i=0;i<m;i++)p[i]=i; enumr(m,m-1,p,L,ks);
    map<int,long> hmin, hW; long pairs=0, gcount=0; string ex;
    for(u64 k:ks){ for(int i=1;i<m;i++)L[i]=(k>>(4*(i-1)))&15;
      for(int v=0;v<m;v++){ int best=99, bw=99; bool g=false;
        for(int gp=0;gp<=m;gp++){ int cnt[20]={0}; for(int d=1;d<m;d++){int a=L[d],b=a+d; a+=(a>=gp); b+=(b>=gp); cnt[b-a]++;}
          int vv=v+(v>=gp); cnt[abs(vv-gp)]++; int miss=0,mv=0,dv=0; for(int l=1;l<=m;l++){ if(!cnt[l]){miss++;mv=l;} if(cnt[l]>1) dv=l; }
          if(miss<best) best=miss; if(miss==0) g=true; if(miss==1) bw=min(bw,mv-dv); }
        pairs++; hmin[best]++; if(best==1) hW[bw]++; gcount+=g;
        if(best>1 && ex.empty()){ ex="line"; for(int d=1;d<m;d++) ex+=" "+to_string(L[d]); ex+=" dot slot "+to_string(v);} }
    }
    printf("m=%d lines=%zu (line,dot) pairs=%ld | with an L insert on the dot: %ld | least defects:",m,ks.size(),pairs,gcount);
    for(auto&h:hmin) printf(" %d:%ld",h.first,h.second); printf(" | width of best one-defect:"); for(auto&h:hW) printf(" %d:%ld",h.first,h.second);
    if(!ex.empty()) printf(" | first with 2+: %s",ex.c_str()); printf("\n"); fflush(stdout); }
}
