// extreme.cpp lam L R [show]: box (lam;L,R). Least number of jumps to a tree with an extreme outer slot unused. Both ends if L>=1 and R>=1, else the one that exists.
#include <bits/stdc++.h>
using namespace std; typedef unsigned long long u64; typedef vector<signed char> P; int l,L,R; vector<P> all; unordered_map<u64,int> id;
u64 key(const P&a){u64 h=0;for(int d=1;d<=l;d++)h=h*(l+L+R)+a[d]+L;return h;} int sl(int x){return x<0||x>=l?l:x;} P cur;
void rec(int d,const array<signed char,16>&cm){if(!d){id[key(cur)]=all.size();all.push_back(cur);return;}for(int x=-L;x+d<=l-1+R;x++){int a=cm[sl(x)],b=cm[sl(x+d)];if(a==b)continue;auto c=cm;for(auto&v:c)if(v==b)v=a;cur[d]=x;rec(d-1,c);}}
int main(int c,char**v){l=atoi(v[1]);L=atoi(v[2]);R=atoi(v[3]);int show=c>4?atoi(v[4]):99,cnt=0;cur.assign(l+1,0);array<signed char,16>cm;for(int i=0;i<16;i++)cm[i]=i;rec(l,cm);int N=all.size();
 vector<int> D(N,-1),nx(N,-1),q;for(int i=0;i<N;i++){bool a=0,b=0;for(int d=1;d<=l;d++)a|=all[i][d]==-L,b|=all[i][d]+d==l-1+R;if((L&&!a)||(R&&!b))D[i]=0,q.push_back(i);}
 for(size_t h=0;h<q.size();h++){P a=all[q[h]];for(int d=1;d<=l;d++){int o=a[d];for(int x=-L;x+d<=l-1+R;x++)if(x!=o){a[d]=x;auto it=id.find(key(a));if(it!=id.end()&&D[it->second]<0)D[it->second]=D[q[h]]+1,nx[it->second]=q[h],q.push_back(it->second);}a[d]=o;}}
 map<int,long>H;for(int i=0;i<N;i++){H[D[i]]++;if((D[i]<0||D[i]>=show)&&cnt++<8){printf("  %d:",D[i]);for(int d=l;d;d--)printf(" %d:%d~%d",d,all[i][d],all[i][d]+d);for(int k=i;nx[k]>=0;k=nx[k])for(int d=1;d<=l;d++)if(all[k][d]!=all[nx[k]][d])printf(" | %d to %d~%d",d,all[nx[k]][d],all[nx[k]][d]+d);puts("");}}
 printf("box %d;%d,%d trees %d:",l,L,R,N);for(auto&x:H)printf(" %d:%ld",x.first,x.second);puts("");}
