// Upward, all rooted trees at once: for every rooted tree keep up to W lines reached by single-leaf inserts and re-numberings of at most J brackets.
// Finds only (no NO). A tree is closed (up to W lines) after all inserts into it. usage: up nmax J W seed [C]  ; prints rooted trees not found with deg v >= 3 or v largest.
#include <bits/stdc++.h>
using namespace std; typedef unsigned char u8;
int J;size_t W;struct L{array<u8,24>i;};
string code(const vector<vector<int>>&a,int u,int par){vector<string>c;for(int w:a[u])if(w!=par)c.push_back(code(a,w,u));sort(c.begin(),c.end());string s="(";for(auto&x:c)s+=x;return s+")";}
bool canon(const L&x,int N,string&o){int n=N+1;vector<vector<int>>a(n);for(int l=1;l<=N;l++){a[x.i[l-1]].push_back(x.i[l-1]+l);a[x.i[l-1]+l].push_back(x.i[l-1]);}vector<int>st{0};vector<char>s(n);s[0]=1;int k=1;while(st.size()){int u=st.back();st.pop_back();for(int w:a[u])if(!s[w])s[w]=1,k++,st.push_back(w);}if(k<n)return false;o=code(a,0,-1);return true;}
void degs(const L&x,int N,int*d){memset(d,0,sizeof(int)*(N+1));for(int l=1;l<=N;l++)d[x.i[l-1]]++,d[x.i[l-1]+l]++;}
template<class F>void moves(const L&x,int N,const string&me,F f){int d0[25],d[25];degs(x,N,d0);int cnt0[25]={0};for(int i=1;i<=N;i++)cnt0[d0[i]]++;L y=x;int R[4];string o;memcpy(d,d0,sizeof d);
  function<bool(int,int)>place=[&](int t,int j)->bool{if(t==j){if(d[0]!=d0[0])return false;int c[25]={0};for(int i=1;i<=N;i++)c[d[i]]++;if(memcmp(c,cnt0,sizeof(int)*(N+1)))return false;if(canon(y,N,o)&&o==me)return f(y);return false;}
    int l=R[t];for(int s=0;s+l<=N;s++)if(s!=x.i[l-1]){d[s]++;d[s+l]++;y.i[l-1]=s;bool z=place(t+1,j);d[s]--;d[s+l]--;y.i[l-1]=x.i[l-1];if(z)return true;}return false;};
  function<bool(int,int,int)>pick=[&](int t,int from,int j)->bool{if(t==j)return place(0,j);for(int l=from;l<=N;l++){R[t]=l;int p=x.i[l-1];d[p]--;d[p+l]--;bool z=pick(t+1,l+1,j);d[p]++;d[p+l]++;if(z)return true;}return false;};
  for(int j=1;j<=J;j++)if(pick(0,1,j))return;}
void children(const string&s,vector<string>&o){// all trees with one more leaf
  vector<vector<int>>a;vector<int>st;for(char c:s){if(c=='('){int x=a.size();a.push_back({});if(st.size()){a[st.back()].push_back(x);a[x].push_back(st.back());}st.push_back(x);}else st.pop_back();}int n=a.size();set<string>S;for(int p=0;p<n;p++){auto b=a;b.push_back({p});b[p].push_back(n);S.insert(code(b,0,-1));}o.assign(S.begin(),S.end());}
int main(int c,char**v){int nm=atoi(v[1]);J=atoi(v[2]);W=atol(v[3]);mt19937 rg(atoi(v[4]));size_t C=c>5?atol(v[5]):4*W;L e;e.i.fill(0);unordered_map<string,vector<L>>cur;cur["(())"]={e};set<string>trees={"(())"};
 for(int n=3;n<=nm;n++){int N=n-2;vector<const string*>ks;vector<vector<L>*>vs;for(auto&k:cur){ks.push_back(&k.first);vs.push_back(&k.second);}vector<unordered_map<string,vector<L>>>sh(64);vector<mutex>mt(64);
   #pragma omp parallel for schedule(dynamic,16)
   for(size_t g=0;g<ks.size();g++)for(L&x:*vs[g])for(int s=1;s<=N+1;s++){int K=0,mn=99;for(int l=1;l<=N;l++){int i=x.i[l-1];if(i<s&&s<=i+l)K++,mn=min(mn,l);}if(K&&mn!=N-K+1)continue;int d=N+1-K;for(int q:{s-d,s+d}){if(q<0||q>N+1)continue;L y;y.i.fill(0);for(int l=1;l<=N;l++){int i=x.i[l-1],j=i+l,a=i+(i>=s),b=j+(j>=s);y.i[b-a-1]=a;}y.i[d-1]=min(s,q);string o;canon(y,N+1,o);size_t h=hash<string>()(o)&63;lock_guard<mutex>_(mt[h]);auto&A=sh[h][o];if(A.size()<C)A.push_back(y);}}
   set<string>nt;for(auto&t:trees){vector<string>o;children(t,o);nt.insert(o.begin(),o.end());}trees.swap(nt);cur.clear();for(auto&m:sh)for(auto&k:m)cur[k.first]=move(k.second);ks.clear();vs.clear();for(auto&k:cur){ks.push_back(&k.first);vs.push_back(&k.second);}N=n-1;
   #pragma omp parallel for schedule(dynamic,4)
   for(size_t g=0;g<ks.size();g++){auto&A=*vs[g];set<array<u8,24>>S;vector<L>B;for(auto&x:A)if(S.insert(x.i).second)B.push_back(x);mt19937 r(g+n);shuffle(B.begin(),B.end(),r);if(B.size()>W)B.resize(W);for(size_t i=0;i<B.size()&&B.size()<W;i++){L x=B[i];moves(x,N,*ks[g],[&](const L&y){if(S.insert(y.i).second)B.push_back(y);return B.size()>=W;});}A=B;}
   long m3=0,ml=0,a3=0;vector<string>o;for(auto&t:trees){int dv=0,mx=0,dep=0;vector<int>ch(1,0);int top=0;for(char q:t){if(q=='('){if(dep==1)dv++;dep++;}else dep--;}{vector<int>st;for(char q:t){if(q=='('){if(st.size())st.back()++;st.push_back(0);}else{int k=st.back()+(st.size()>1);mx=max(mx,k);st.pop_back();}}}if(dv>=3)a3++;if(!cur.count(t)){if(dv>=3)m3++;if(dv>=mx)ml++;if(dv>=3||dv>=mx)o.push_back(t);}}
   printf("n=%d J=%d W=%zu rooted trees %zu (deg v >= 3: %ld) found %zu; not found: deg v >= 3 %ld, v largest %ld",n,J,W,trees.size(),a3,cur.size(),m3,ml);for(size_t i=0;i<o.size()&&i<4;i++)printf(" %s",o[i].c_str());puts("");fflush(stdout);}}
