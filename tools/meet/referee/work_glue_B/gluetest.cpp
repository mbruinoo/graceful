// gluetest TOTAL : every pair (L, H): L any graceful line with a throat, w either dot beside it, H any graceful line (slot 0 = w), a + b - 1 <= TOTAL dots after gluing, a,b >= 2.
// gluetest TOTAL SEED ROUNDS : random pairs, TOTAL dots after gluing.
// Checks on G, straight from the definition: graceful, a tree; for every set S of leaves of L not w (|S| <= 3, all sizes when few): G-S graceful iff L-S is; the same for H;
// S from both parts: G-S graceful iff both rests are; no true pair across; G has a throat iff H has one; w stays beside a throat of the L part.
#include <bits/stdc++.h>
using namespace std; typedef vector<pair<int,int>> E;typedef vector<int> V;
bool gr(const E&e,int m,const V&S){V f(m,0);for(int x:S)f[x]=1;V p(m);int k=0;for(int i=0;i<m;i++){p[i]=k;if(!f[i])k++;}vector<char>u(k+1,0);int c=0;for(auto&b:e)if(!f[b.first]&&!f[b.second]){int d=abs(p[b.first]-p[b.second]);if(d<1||d>=k||u[d])return 0;u[d]=1;c++;}return c==k-1;}
V leaves(const E&e,int m){V d(m,0),r;for(auto&b:e){d[b.first]++;d[b.second]++;}for(int i=0;i<m;i++)if(d[i]==1)r.push_back(i);return r;}
bool tree(const E&e,int m){V p(m);iota(p.begin(),p.end(),0);function<int(int)>f=[&](int x){return p[x]==x?x:p[x]=f(p[x]);};for(auto&b:e){int x=f(b.first),y=f(b.second);if(x==y)return 0;p[x]=y;}return (int)e.size()==m-1;}
bool throat(const E&e,int m){for(int g=1;g<m;g++){bool k=1;for(auto&b:e)k&=b.first<g&&g<=b.second;if(k)return 1;}return 0;}
long N=0,bad=0,sets=0,mixed=0,cross=0,trueIn=0;
void sub(const V&l,size_t mx,vector<V>&o){o={{}};for(int x:l){size_t n=o.size();for(size_t i=0;i<n;i++)if(o[i].size()<mx){V t=o[i];t.push_back(x);o.push_back(t);}}}
void test(const E&L,int a,int g,int side,const E&H,int b){int r=b-1,m=a+r,w=side?g:g-1;auto fl=[&](int s){return s<g?s:s+r;};auto fh=[&](int t){return side?g+r-t:g-1+t;};
 E G;for(auto&e:L)G.push_back({fl(e.first),fl(e.second)});for(auto&e:H){int x=fh(e.first),y=fh(e.second);G.push_back({min(x,y),max(x,y)});}
 N++;bad+=!gr(G,m,{})||!tree(G,m)||throat(G,m)!=throat(H,b);
 V lL,lH;for(int x:leaves(L,a))if(x!=w)lL.push_back(x);for(int x:leaves(H,b))if(x)lH.push_back(x);
 {V u;for(int x:lL)u.push_back(fl(x));for(int x:lH)u.push_back(fh(x));sort(u.begin(),u.end());bad+=u!=leaves(G,m);}
 size_t mx=min(lL.size(),lH.size())<=6&&max(lL.size(),lH.size())<=6?6:2;vector<V>A,B;sub(lL,mx,A);sub(lH,mx,B);if(mx==2){if(A.size()>60)A.resize(60);if(B.size()>60)B.resize(60);}
 vector<char>ga(A.size()),gb(B.size());for(size_t i=0;i<A.size();i++)ga[i]=gr(L,a,A[i]);for(size_t i=0;i<B.size();i++)gb[i]=gr(H,b,B[i]);
 for(size_t i=0;i<A.size();i++)for(size_t j=0;j<B.size();j++){if(A[i].size()&&B[j].size()&&A[i].size()+B[j].size()>3&&mx==2)continue;V S;for(int x:A[i])S.push_back(fl(x));for(int x:B[j])S.push_back(fh(x));bool q=gr(G,m,S);sets++;if(A[i].size()&&B[j].size())mixed++;if(q!=(ga[i]&&gb[j]))bad++;
  if(S.size()==2&&q&&!gr(G,m,{S[0]})&&!gr(G,m,{S[1]})){if(A[i].size()==1)cross++;else trueIn++;}}}
int main(int c,char**v){int T=atoi(v[1]);if(c<3){vector<vector<E>>all(T+1);for(int m=2;m<T;m++){E e;V p(m);function<void(int)>rec=[&](int d){if(!d){if(tree(e,m)){all[m].push_back(e);}return;}for(int i=0;i+d<m;i++){e.push_back({i,i+d});V q(m);
     // cycle check
     iota(q.begin(),q.end(),0);function<int(int)>f=[&](int x){return q[x]==x?x:q[x]=f(q[x]);};bool ok=1;for(auto&b:e){int x=f(b.first),y=f(b.second);if(x==y){ok=0;break;}q[x]=y;}
     if(ok)rec(d-1);e.pop_back();}};if(m<=T)rec(m-1);}
   for(int a=2;a<T;a++){long n0=N;for(auto&L:all[a])for(int g=1;g<a;g++){bool k=1;for(auto&b:L)k&=b.first<g&&g<=b.second;if(k)for(int s=0;s<2;s++)for(int b=2;a+b-1<=T;b++)for(auto&H:all[b])test(L,a,g,s,H,b);}fprintf(stderr,"a=%d lines %zu gluings %ld\n",a,all[a].size(),N-n0);}}
 else{mt19937 R(atoi(v[2]));int K=atoi(v[3]);auto mk=[&](int m,bool th){// random graceful line grown by random leaf inserts (any dot, any gap where the result is graceful); th: only inserts that keep some gap under every bracket
    E e={{0,1}};for(int n=2;n<m;n++){while(1){int g=R()%(n+1),x=R()%n;E f;auto s=[&](int z){return z<g?z:z+1;};for(auto&b:e)f.push_back({s(b.first),s(b.second)});f.push_back({min(g,s(x)),max(g,s(x))});if(gr(f,n+1,{})&&(!th||throat(f,n+1))){e=f;break;}}}return e;};
  for(int k=0;k<K;k++){int a=2+R()%(T-2),b=T+1-a;E L=mk(a,1);int g=0;for(int h=1;h<a;h++){bool q=1;for(auto&b:L)q&=b.first<h&&h<=b.second;if(q)g=h;}test(L,a,g,R()%2,mk(b,0),b);}}
 printf("total %d gluings %ld violations %ld sets %ld of them mixed %ld true pairs inside %ld across %ld\n",T,N,bad,sets,mixed,trueIn,cross);}
