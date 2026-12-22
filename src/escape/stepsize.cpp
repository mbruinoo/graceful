// Few-break core lines, depth t: for each size m the least J such that some line got by a leaf insert from size m-1 can be led, by steps of
// at most J brackets through lines with at most B breaks, to a line whose tip comes off alone inward again (gap > t), i.e. can be reached and left.
// usage: stepsize t B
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

int main(int c,char**v){t=atoi(v[1]);B=atoi(v[2]);int T=4*t+3;vector<vector<V>>X(T+2),Lo(T+2);
 #pragma omp parallel for schedule(dynamic,1)
 for(int m=T;m>=2*t;m--){En e;e.m=m;e.run();X[m]=e.o;for(auto&w:X[m])Lo[m].push_back(lo(w));}
 printf("t=%d B=%d  size:J ",t,B);int mx=0;for(int m=2*t+1;m<T;m++){int n=X[m].size();vector<int>src,dst;for(auto&w:X[m-1])ins(w,[&](const V&y){for(int k=0;k<n;k++)if(X[m][k]==y)src.push_back(k);});for(int k=0;k<n;k++){bool g=false;ins(X[m][k],[&](const V&){g=true;});if(g)dst.push_back(k);}
  if(src.empty()||dst.empty()){printf(" %d:%s",m,src.empty()?"no-insert":"no-exit");continue;}
  vector<int>d(n,99);vector<char>dn(n,0);for(int k:src)d[k]=0;while(1){int b=-1;for(int i=0;i<n;i++)if(!dn[i]&&(b<0||d[i]<d[b]))b=i;if(b<0)break;dn[b]=1;for(int i=0;i<n;i++)if(!dn[i]){int q=0;for(int l=1;l<m;l++)q+=Lo[m][b][l]!=Lo[m][i][l];d[i]=min(d[i],max(d[b],q));}}
  int r=99;for(int k:dst)r=min(r,d[k]);mx=max(mx,r);printf(" %d:%d",m,r);}printf("  | largest %d\n",mx);}
