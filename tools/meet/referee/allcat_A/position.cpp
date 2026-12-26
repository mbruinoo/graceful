// Second method for the small sizes: list ALL α-labellings by walking along the spine (place the next node, then its
// leaf), no choice of sums. Prints the (node, place) pairs no labelling has. position N
#include <bits/stdc++.h>
using namespace std; string w; int L,sz[2],pl[2][40]; vector<vector<char>> cov; long cnt;
void rec(int i,unsigned long S,unsigned long U0,unsigned long U1){ // i = next spine index 0..L-1
 if(i==L){cnt++;for(int j=0;j<L;j++){cov[j][pl[0][j]]=1; if(pl[1][j]>=0)cov[L+j][pl[1][j]]=1;}return;}
 int s=i&1; unsigned long U=s?U1:U0;
 for(int p=0;p<sz[s];p++)if(!(U>>p&1)){int e=i?p+pl[0][i-1]:-1; if(i&&(S>>e&1))continue; auto S2=i?S|1ul<<e:S; pl[0][i]=p; pl[1][i]=-1;
  auto V0=U0,V1=U1; (s?V1:V0)|=1ul<<p; if(i>0&&i<L-1&&w[i-1]=='1'){auto X=s?V0:V1; for(int q=0;q<sz[1-s];q++)if(!(X>>q&1)&&!(S2>>(p+q)&1)){pl[1][i]=q; rec(i+1,S2|1ul<<(p+q),s?V0|1ul<<q:V0,s?V1:V1|1ul<<q);}}
  else rec(i+1,S2,V0,V1);}}
int main(int c,char**v){int N=atoi(v[1]); vector<string> W; function<void(string,int)> f=[&](string s,int m){if(!m){if(s<=string(s.rbegin(),s.rend()))W.push_back(s);return;} f(s+'0',m-1); if(m>1)f(s+'1',m-2);}; f("",N-2); long miss=0,all=0;
 for(auto&x:W){w=x;L=w.size()+2;sz[0]=sz[1]=0;for(int i=0;i<L;i++){sz[i&1]++; if(i&&i<L-1&&w[i-1]=='1')sz[1-(i&1)]++;} cov.assign(2*L,{}); for(int i=0;i<L;i++){cov[i].assign(sz[i&1],0); if(i&&i<L-1&&w[i-1]=='1')cov[L+i].assign(sz[1-(i&1)],0);}
  cnt=0;rec(0,0,0,0);all+=cnt;for(int j=0;j<2*L;j++)for(int p=0;p<(int)cov[j].size();p++)if(!cov[j][p]){miss++;if(N>14)printf("%s %s %d place %d of %zu\n",w.c_str(),j<L?"spine":"leaf at",j%L,p,cov[j].size());}}
 printf("n %d trees %zu labellings %ld missed pairs %ld\n",N,W.size(),all,miss);}
