// slide_e.cpp lam L R e [show]: every inner tree with lam at e~e+lam (O). Least number of jumps of brackets < lam until B (block of lam) holds a slot below e.
#include <bits/stdc++.h>
using namespace std; typedef unsigned long long u64; typedef vector<signed char> P;
int l,L,R,E; vector<P> all; unordered_map<u64,int> id;
u64 key(const P&a){u64 h=0;for(int d=1;d<l;d++)h=h*(l+L+R)+a[d]+L;return h;}
int sl(int x){return x<0||x>=l?l:x;} P cur; vector<char> ok;
void rec(int d,const vector<int>&cm){if(!d){id[key(cur)]=all.size();all.push_back(cur);
   vector<int>p(l+1);iota(p.begin(),p.end(),0);auto f=[&](int x){while(p[x]!=x)x=p[x];return x;};for(int k=1;k<l;k++)p[f(sl(cur[k]))]=f(sl(cur[k]+k));bool g=0;for(int i=0;i<E;i++)g|=f(i)==f(E);ok.push_back(g);return;}
  for(int x=-L;x+d<=l-1+R;x++){int a=cm[sl(x)],b=cm[sl(x+d)];if(a==b)continue;vector<int>c=cm;for(int&v:c)if(v==b)v=a;cur[d]=x;rec(d-1,c);}}
int main(int c,char**v){l=atoi(v[1]);L=atoi(v[2]);R=atoi(v[3]);E=atoi(v[4]);int show=c>5?atoi(v[5]):99,cnt=0;cur.assign(l+1,0);cur[l]=E;vector<int>cm(l+1);iota(cm.begin(),cm.end(),0);cm[E]=l;rec(l-1,cm);int N=all.size();
  vector<vector<int>> nb(N);for(int i=0;i<N;i++){P a=all[i];for(int d=1;d<l;d++){int o=a[d];for(int x=-L;x+d<=l-1+R;x++)if(x!=o){a[d]=x;auto it=id.find(key(a));if(it!=id.end())nb[i].push_back(it->second);}a[d]=o;}}
  // multi-source BFS back from ok (the jump graph is undirected)
  vector<int> D(N,-1),nx(N,-1),q;for(int i=0;i<N;i++)if(ok[i])D[i]=0,q.push_back(i);for(size_t h=0;h<q.size();h++)for(int j:nb[q[h]])if(D[j]<0)D[j]=D[q[h]]+1,nx[j]=q[h],q.push_back(j);
  map<int,long>H;for(int i=0;i<N;i++){H[D[i]]++;if((D[i]>=show||D[i]<0)&&cnt++<8){printf("  %d:",D[i]);for(int d=l;d;d--)printf(" %d:%d~%d",d,all[i][d],all[i][d]+d);for(int k=i;nx[k]>=0;k=nx[k])for(int d=1;d<l;d++)if(all[k][d]!=all[nx[k]][d])printf(" | %d to %d~%d",d,all[nx[k]][d],all[nx[k]][d]+d);puts("");}}
  printf("lam %d L %d R %d e %d states %d:",l,L,R,E,N);for(auto&x:H)printf(" %d:%ld",x.first,x.second);puts("");}
