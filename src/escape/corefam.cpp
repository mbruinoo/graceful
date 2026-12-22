// Core lines (m nodes on slots 0..m-1, first node on t) with at most B breaks. From the outward zigzags at m = 2t, 2t+1: which m are reached by
// leaf inserts (gap > t) and steps of at most J brackets, all lines with at most B breaks; is ring + outward zigzag reached?
// usage: corefam t B JMAX [SHOW J]
#include <bits/stdc++.h>
using namespace std;typedef vector<signed char> V;int t,B;
struct En{int m;V w;vector<char>us,ul;vector<V>o;
 bool ok(){int q=w.back(),sn=0;for(int l=m-1;l>=1&&sn<5;l--)if(!ul[l]){sn++;bool g=false;for(int s=0;s+l<m&&!g;s++)g=(!us[s]||s==q)&&(!us[s+l]||s+l==q);if(!g)return false;}return true;}
 void rec(int br){int i=w.size()-1;if(i==m-1){o.push_back(w);return;}int q=w[i],c1=-9,c2=-9;if(i>=2&&abs(w[i]-w[i-2])==1)c1=w[i-1]-(w[i]-w[i-2]);else if(i>=1)c1=w[i-1]+1,c2=w[i-1]-1;
  auto go=[&](int y,int k,bool ch){if(y<0||y>=m||us[y]||ul[abs(y-q)])return;int l=abs(y-q);us[y]=ul[l]=1;w.push_back(y);if(!ch||ok())rec(k);w.pop_back();us[y]=ul[l]=0;};
  if(i==0){for(int y=0;y<m;y++)go(y,br,true);return;}go(c1,br,false);if(c2!=-9)go(c2,br,false);if(br<B)for(int y=0;y<m;y++)if(y!=c1&&y!=c2)go(y,br+1,true);}
 void run(){w={(signed char)t};us.assign(m,0);ul.assign(m,0);us[t]=1;rec(0);}};
V zz(int m){V w{(signed char)t};int s=(m==2*t)?-1:1;for(int k=1;(int)w.size()<m;k++){w.push_back(w.back()+(k%2?s:-s)*k);}return w;}
V ring(const V&x,int ty){int m=x.size()+2*t+1+ty,M=m-1;V w;if(ty==0){for(int i=0;i<=t;i++){w.push_back(t-i);if(i<t)w.push_back(M-t+1+i);}for(int z:x)w.push_back(M-t-z);}else{for(int i=0;i<=t;i++)w.push_back(t-i),w.push_back(M-t+i);for(int z:x)w.push_back(t+1+z);}return w;}
template<class F>void ins(const V&w,F f){int m=w.size();for(int g=t+1;g<=m;g++){int k=0,mn=m;for(int i=1;i<m;i++){int a=min(w[i],w[i-1]),b=max(w[i],w[i-1]);if(a<g&&g<=b)k++,mn=min(mn,b-a);}if(k&&mn!=m-k)continue;int d=m-k,p=w[m-1];p+=p>=g;if(abs(p-g)!=d)continue;V y=w;for(auto&z:y)z+=z>=g;y.push_back(g);f(y);}}
V lo(const V&w){V l(w.size(),-1);for(size_t i=1;i<w.size();i++)l[abs(w[i]-w[i-1])]=min(w[i],w[i-1]);return l;}
int main(int c,char**v){t=atoi(v[1]);B=atoi(v[2]);int JM=atoi(v[3]),SJ=c>4?atoi(v[4]):0;int T=4*t+3;vector<vector<V>>X(T+1),Lo(T+1);
 #pragma omp parallel for schedule(dynamic,1)
 for(int m=T;m>=2*t;m--){En e;e.m=m;e.run();X[m]=e.o;for(auto&w:X[m])Lo[m].push_back(lo(w));}
 printf("t=%d B=%d lines:",t,B);for(int m=2*t;m<=T;m++)printf(" %zu",X[m].size());puts("");
 auto dist=[&](const V&a,const V&b,int cap){int d=0;for(size_t l=1;l<a.size()&&d<=cap;l++)d+=a[l]!=b[l];return d;};
 for(int J=SJ?SJ:1;J<=(SJ?SJ:JM);J++){vector<vector<array<int,3>>>P(T+1);vector<vector<int>>co(T+1);for(int m=2*t;m<=T;m++)P[m].assign(X[m].size(),{-2,0,0}),co[m].assign(X[m].size(),1e9);
  for(int m:{2*t,2*t+1}){V z=zz(m);for(size_t i=0;i<X[m].size();i++)if(X[m][i]==z)P[m][i]={-1,0,0},co[m][i]=0;}
  string miss;for(int m=2*t;m<=T;m++){int n=X[m].size();vector<char>dn(n,0);while(1){int b=-1;for(int i=0;i<n;i++)if(!dn[i]&&co[m][i]<1e9&&(b<0||co[m][i]<co[m][b]))b=i;if(b<0)break;dn[b]=1;for(int i=0;i<n;i++)if(!dn[i]&&co[m][i]>co[m][b]+1&&dist(Lo[m][b],Lo[m][i],J)<=J)co[m][i]=co[m][b]+1,P[m][i]={m,b,'j'};}
   if(!count(dn.begin(),dn.end(),1))miss+=" "+to_string(m);if(m<T)for(int i=0;i<n;i++)if(dn[i])ins(X[m][i],[&](const V&y){for(size_t k=0;k<X[m+1].size();k++)if(X[m+1][k]==y&&co[m+1][k]>co[m][i])co[m+1][k]=co[m][i],P[m+1][k]={m,i,'i'};});}
  int hit=0;string hs;for(int a:{2*t,2*t+1})for(int ty:{0,1}){V r=ring(zz(a),ty);int m=r.size();for(size_t i=0;i<X[m].size();i++)if(X[m][i]==r&&co[m][i]<1e9){hit++;hs+=" "+to_string(m)+":"+to_string(co[m][i]);if(SJ&&hit==1){vector<string>out;int mm=m,ii=i;while(mm>=0&&ii>=0){string s;for(int z:X[mm][ii])s+=" "+to_string(z);auto p=P[mm][ii];s=string(1,p[0]==-1?'s':p[2])+" "+to_string(mm)+" :"+s;out.push_back(s);if(p[0]<0)break;mm=p[0];ii=p[1];}reverse(out.begin(),out.end());for(auto&s:out)puts(s.c_str());}}}
  printf("J=%d sizes not reached:%s | rings reached %d (size:steps%s)\n",J,miss.c_str(),hit,hs.c_str());if(hit&&!SJ&&miss.empty())break;}}
