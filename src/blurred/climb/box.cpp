// The finite box of section 4 of CLIMB.md: every mix of the eight branch types with slack sum below 679/156.
// For each mix, the nesting numbering (small branches first) has size H; print those with 13H < 10(W+1)+1.
// g++ -O3 -pthread -o box box.cpp && ./box > box.out
#include <bits/stdc++.h>
using namespace std;
const int Wt[8]={3,3,4,4,4,7,8,8}, Bt[8]={1,2,1,2,3,4,4,5}, Lt[8]={1,1,1,1,1,2,2,2}, SL[8]={4,4,27,27,27,18,54,54};
const int LIMIT=679;
static int value(const int*m,int&W){
  static thread_local int S[2000],B[2000];
  int K=0,a=0,L=0; for(int t=0;t<8;t++) for(int i=0;i<m[t];i++){a+=Wt[t];S[K]=a;B[K]=Bt[t];K++;L+=Lt[t];}
  W=a; int C=0,h=0,j=0;
  for(int i=0;i<K;i++){ while(j<K-1&&S[j]<C)j++; if(j<K-1&&S[j]<C+B[i])h++; C+=B[i]; }
  return W-L+h;
}
struct R{long long n=0; vector<array<int,11>> bad; double margin=1e9;};
void rec(int t,int*m,int used,R&r){
  if(t==8){ int W; int H=value(m,W); r.n++;
    if(13*H<10*(W+1)+1){array<int,11>e; for(int i=0;i<8;i++)e[i]=m[i]; e[8]=W; e[9]=H; e[10]=0; r.bad.push_back(e);} return; }
  for(int c=0;used+c*SL[t]<LIMIT;c++){m[t]=c; rec(t+1,m,used+c*SL[t],r);} m[t]=0;
}
int main(){
  R res[4]; vector<thread>th;
  for(int k=0;k<4;k++) th.emplace_back([&,k]{ int m[8]={0};
     for(int c=k;c*SL[0]<LIMIT;c+=4){m[0]=c; rec(1,m,c*SL[0],res[k]);} });
  for(auto&x:th)x.join();
  long long n=0; vector<array<int,11>>bad; for(auto&r:res){n+=r.n; bad.insert(bad.end(),r.bad.begin(),r.bad.end());}
  sort(bad.begin(),bad.end());
  fprintf(stderr,"mixes %lld, short %zu\n",n,bad.size());
  for(auto&e:bad){for(int i=0;i<10;i++)printf("%d ",e[i]); printf("\n");}
}
