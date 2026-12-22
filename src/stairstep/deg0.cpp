// deg0.cpp n [show]: whole lines on slots 0..n-1. Least number of jumps until slot 0 has more brackets than at the start; (a) free, (b) with every line on the way having at least deg-1 at slot 0, (c) at least deg.
#include <bits/stdc++.h>
using namespace std; typedef unsigned long long u64; typedef vector<signed char> P;
int n; vector<P> all; unordered_map<u64,int> id; u64 key(const P&a){u64 h=0;for(int d=1;d<n;d++)h=h*(n-d)+a[d];return h;} P cur;
void rec(int d,const array<signed char,16>&cm){if(!d){id[key(cur)]=all.size();all.push_back(cur);return;}for(int x=0;x+d<n;x++){int a=cm[x],b=cm[x+d];if(a==b)continue;auto c=cm;for(auto&v:c)if(v==b)v=a;cur[d]=x;rec(d-1,c);}}
int main(int c,char**v){n=atoi(v[1]);int show=c>2?atoi(v[2]):99,cnt=0;cur.assign(n,0);array<signed char,16>cm;for(int i=0;i<16;i++)cm[i]=i;rec(n-1,cm);int T=all.size();vector<int> dg(T);for(int i=0;i<T;i++)for(int d=1;d<n;d++)dg[i]+=all[i][d]==0;
 vector<vector<int>> nb(T);for(int i=0;i<T;i++){P a=all[i];for(int d=1;d<n;d++){int o=a[d];for(int x=0;x+d<n;x++)if(x!=o){a[d]=x;auto it=id.find(key(a));if(it!=id.end())nb[i].push_back(it->second);}a[d]=o;}}
 for(int slack:{99,1,0}){map<int,long>H;for(int g=1;g<n-1;g++){ // lines with degree g: multi-source from degree > g, through lines of degree >= g-slack
   vector<int> D(T,-1),nx(T,-1),q;for(int i=0;i<T;i++)if(dg[i]>g)D[i]=0,q.push_back(i);for(size_t h=0;h<q.size();h++)for(int j:nb[q[h]])if(D[j]<0&&dg[j]>=g-slack)D[j]=D[q[h]]+1,nx[j]=q[h],q.push_back(j);
   for(int i=0;i<T;i++)if(dg[i]==g){H[D[i]]++;if(slack==99&&(D[i]>=show)&&cnt++<10){printf("  %d:",D[i]);for(int d=n-1;d;d--)printf(" %d-%d",all[i][d],all[i][d]+d);for(int k=i;nx[k]>=0;k=nx[k])for(int d=1;d<n;d++)if(all[k][d]!=all[nx[k]][d])printf(" | %d to %d-%d",d,all[nx[k]][d],all[nx[k]][d]+d);puts("");}
     if(D[i]<0&&cnt++<10){printf("  slack %d FAIL:",slack);for(int d=n-1;d;d--)printf(" %d-%d",all[i][d],all[i][d]+d);puts("");}}}
  printf("n %d lines %d slack %d:",n,T,slack);for(auto&x:H)printf(" %d:%ld",x.first,x.second);puts("");}}
