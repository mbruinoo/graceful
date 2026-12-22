// Every line of the path with v (slot 0) having legs a and b (exact): graph with at most j brackets a step; neighbours, components, steps to a tip-ready line.
// usage: pathcc a b [c...]  (also spiders)
#include <bits/stdc++.h>
#include <immintrin.h>
using namespace std; typedef unsigned char u8; struct alignas(32) L{u8 i[32];};
int N,D;vector<int>lg;vector<L>A;int adj_[40][8],dg[40],par_[40];int fnd(int x){while(par_[x]!=x)x=par_[x];return x;}L cur;
bool legs(const L&x,int N,vector<int>&o,vector<int>*tip=0){static thread_local int a[40][2],d[40];memset(d,0,sizeof d);vector<int>ch;for(int l=1;l<=N;l++){int p=x.i[l-1],q=p+l;if(!p)ch.push_back(q);else{if(d[p]==2)return 0;a[p][d[p]++]=q;}if(d[q]==2)return 0;a[q][d[q]++]=p;}o.clear();if(tip)tip->clear();vector<pair<int,int>>r;for(int c:ch){int pr=0,u=c,k=1;while(d[u]==2){int w=a[u][0]==pr?a[u][1]:a[u][0];pr=u;u=w;k++;}r.push_back({k,u});}sort(r.rbegin(),r.rend());for(auto&z:r){o.push_back(z.first);if(tip)tip->push_back(z.second);}return 1;}
void rec(int l){if(!l){vector<int>o;if(legs(cur,N,o)&&o==lg)A.push_back(cur);return;}for(int i=0;i+l<=N;i++){int j=i+l;if(dg[j]>=2||dg[i]>=(i?2:D))continue;int x=fnd(i),y=fnd(j);if(x==y)continue;par_[x]=y;dg[i]++;dg[j]++;cur.i[l-1]=i;rec(l-1);par_[x]=x;dg[i]--;dg[j]--;}}
inline int diff(const L&a,const L&b){return N-__builtin_popcount(_mm256_movemask_epi8(_mm256_cmpeq_epi8(_mm256_load_si256((const __m256i*)&a),_mm256_load_si256((const __m256i*)&b)))&((1u<<N)-1));}
int main(int c,char**v){for(int i=1;i<c;i++)lg.push_back(atoi(v[i]));sort(lg.rbegin(),lg.rend());D=lg.size();N=accumulate(lg.begin(),lg.end(),0);memset(&cur,255,sizeof cur);for(int i=0;i<=N;i++)par_[i]=i;rec(N);int m=A.size();printf("legs");for(int g:lg)printf(" %d",g);printf(" n=%d lines %d\n",N+1,m);if(!m)return 0;
 vector<vector<char>>rd(D,vector<char>(m));for(int t=0;t<m;t++){vector<int>o,tp;legs(A[t],N,o,&tp);for(int s=1;s<=N+1;s++){int K=0,mn=99;for(int l=1;l<=N;l++){int i=A[t].i[l-1];if(i<s&&s<=i+l)K++,mn=min(mn,l);}if(K&&mn!=N-K+1)continue;int d=N+1-K;for(int k=0;k<D;k++)if(tp[k]==s-d||tp[k]==s+d-1)for(int k2=0;k2<D;k2++)if(lg[k2]==lg[k])rd[k2][t]=1;}}
 vector<vector<pair<int,u8>>>nb(m);
 #pragma omp parallel for schedule(dynamic,64)
 for(int x=0;x<m;x++)for(int y=0;y<m;y++)if(x!=y){int d=diff(A[x],A[y]);if(d<=3)nb[x].push_back({y,(u8)d});}
 for(int j=1;j<=3;j++){double e=0,sq=0;long z=0;for(auto&w:nb){int k=0;for(auto&q:w)k+=q.second<=j;e+=k;sq+=(double)k*(k-1);z+=!k;}vector<int>id(m,-1);int C=0,big=0;for(int x=0;x<m;x++)if(id[x]<0){vector<int>q{x};id[x]=C;for(size_t i=0;i<q.size();i++)for(auto&w:nb[q[i]])if(w.second<=j&&id[w.first]<0)id[w.first]=C,q.push_back(w.first);big=max(big,(int)q.size());C++;}
  printf(" j=%d: neighbours mean %.2f excess %.2f none %.3f; components %d, largest %.3f;",j,e/m,e?sq/e:0,(double)z/m,C,(double)big/m);
  for(int k=0;k<D;k++){if(k&&lg[k]==lg[k-1])continue;vector<int>ds(m,-1),q;for(int x=0;x<m;x++)if(rd[k][x])ds[x]=0,q.push_back(x);int r=q.size();for(size_t i=0;i<q.size();i++)for(auto&w:nb[q[i]])if(w.second<=j&&ds[w.first]<0)ds[w.first]=ds[q[i]]+1,q.push_back(w.first);double sm=0;for(int x:q)sm+=ds[x];printf(" leg %d: ready %.3f, reach it %.4f, steps mean %.2f most %d;",lg[k],(double)r/m,(double)q.size()/m,q.size()?sm/q.size():0,q.size()?ds[q.back()]:-1);}puts("");}}
