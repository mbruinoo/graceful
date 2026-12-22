// INSERT plus one old leaf moved: for every (T',v,p,q), deg v >= 3, is there a ready line of T' from which a ready line of T'+leg of k arises
// by moving at most one old leaf (not q, not p) and keeping the order of all other old nodes?   ./move1 n k
#include <bits/stdc++.h>
#include <omp.h>
using namespace std;int n,N,K;
static unsigned ready(const int*lo,const int*hi,int M){unsigned r=0;for(int g=1;g<=M;g++){int k=0;while(k<M&&lo[M-k]<g&&hi[M-k]>=g)k++;bool s=true;for(int l=M-k-1;l>=1&&s;l--)if(lo[l]<g&&hi[l]>=g)s=false;if(!s)continue;int x=g-(M-k+1);if(x>=0)r|=1u<<x;x=g+M-k;if(x<=M)r|=1u<<x;}return r;}
int main(int c,char**v){n=atoi(v[1]);K=atoi(v[2]);N=n-1;int M=N+K;vector<vector<array<int,2>>>L;{vector<array<int,2>>e;vector<int>u(n);iota(u.begin(),u.end(),0);function<void(int,vector<int>)>r=[&](int l,vector<int>u){if(!l){int d=0;for(auto&x:e)d+=x[0]==0;if(d>=3)L.push_back(e);return;}for(int i=0;i+l<=N;i++)if(u[i]!=u[i+l]){auto w=u;int a=u[i],b=u[i+l];for(int&z:w)if(z==a)z=b;e.push_back({i,i+l});r(l-1,w);e.pop_back();}};r(N,u);}
 struct S{long lines=0,a=0,b=0;int vl=0;};map<string,S>G;
 #pragma omp parallel for schedule(dynamic,4)
 for(size_t z=0;z<L.size();z++){auto&E=L[z];vector<vector<int>>a(n);int lo[24],hi[24];for(auto&e:E){a[e[0]].push_back(e[1]);a[e[1]].push_back(e[0]);lo[e[1]-e[0]]=e[0];hi[e[1]-e[0]]=e[1];}unsigned R=ready(lo,hi,N);if(!(R&~1u))continue;
  vector<int>par(n,-1),ord{0};for(int i=0;i<(int)ord.size();i++)for(int w:a[ord[i]])if(w!=par[ord[i]])par[w]=ord[i],ord.push_back(w);int vl=0;for(int w:a[0])vl+=a[w].size()==1;
  function<string(int,int,int)>code=[&](int u,int p,int q){vector<string>s;for(int w:a[u])if(w!=par[u])s.push_back(code(w,p,q));if(u==q)s.push_back("Q");sort(s.begin(),s.end());string t=u==p?"[":"(";for(auto&x:s)t+=x;return t+(u==p?"]":")");};
  vector<unsigned>I0(n,0),I1(n,0);
  for(int y=0;y<n;y++){if(y&&a[y].size()>1)continue;int ex=y?1:0;int f=y?par[y]:-1;/*y=0: no leaf moved*/ int nw=K+ex;vector<array<int,2>>F;for(auto&e:E)if(!y||(e[0]!=y&&e[1]!=y))F.push_back(e);
   for(unsigned mk=0;mk<(1u<<(M+1));mk+=2){if(__builtin_popcount(mk)!=nw)continue;int pos[24],j=0;for(int s=0;s<n;s++){if(y&&s==y)continue;while(mk>>j&1)j++;pos[s]=j++;}unsigned us=0;bool ok=true;int l2[24],h2[24];for(auto&e:F){int x=pos[e[0]],w=pos[e[1]],l=w-x;if(us>>l&1){ok=false;break;}us|=1u<<l;l2[l]=x;h2[l]=w;}if(!ok)continue;
    int s[5],m=0;for(int i=1;i<=M;i++)if(mk>>i&1)s[m++]=i;
    do{unsigned u2=us;bool g=true;auto put=[&](int x,int w){int l=abs(x-w);if(u2>>l&1){g=false;return;}u2|=1u<<l;l2[l]=min(x,w);h2[l]=max(x,w);};if(y)put(pos[f],s[K]);for(int i=0;i+1<K&&g;i++)put(s[i],s[i+1]);if(!g)continue;int miss=1;while(u2>>miss&1)miss++;
     for(int q=0;q<n;q++){if(y&&q==y)continue;if(abs(pos[q]-s[0])!=miss)continue;l2[miss]=min(pos[q],s[0]);h2[miss]=max(pos[q],s[0]);unsigned r=ready(l2,h2,M);for(int p=1;p<n;p++)if(p!=y||!y)if((R>>p&1)&&(r>>pos[p]&1))(y?I1:I0)[q]|=1u<<p;}
    }while(next_permutation(s,s+nw));}}
  map<string,array<int,2>>loc;for(int p=1;p<n;p++)if(R>>p&1)for(int q=0;q<n;q++){auto&t=loc[code(0,p,q)];t[0]|=I0[q]>>p&1;t[1]|=(I0[q]|I1[q])>>p&1;}
  #pragma omp critical
  for(auto&t:loc){S&s=G[t.first];s.vl=vl;s.lines++;s.a+=t.second[0];s.b+=t.second[1];}}
 for(int f=0;f<2;f++){long C=0,na=0,nb=0;double sh=0;vector<pair<long,string>>ex;for(auto&e:G)if((e.second.vl>0)==f){C++;na+=!e.second.a;nb+=!e.second.b;sh+=1.*e.second.b/e.second.lines;if(!e.second.b)ex.push_back({e.second.lines,e.first});}sort(ex.rbegin(),ex.rend());if(C){printf("T' %d leg %d deg v>=3 %s: cases %ld, no line works: INSERT %ld, INSERT + one leaf moved %ld (mean share %.2f)",n,K,f?"leaf on v":"no leaf  ",C,na,nb,sh/C);for(size_t i=0;i<ex.size()&&i<4;i++)printf(" %ld %s",ex[i].first,ex[i].second.c_str());puts("");}}
}
