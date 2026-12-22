// One tree at a time: start from the star of v (v = first node = slot 0) and add the missing leaves one at a time, smallest branch first when possible: insert the leaf at a
// ready line, re-number with at most J brackets a step until W ready lines are found or C lines seen. Every line found is checked from the definition.
// usage: target J W C tries seconds < trees
#include <bits/stdc++.h>
using namespace std; typedef unsigned char u8; typedef vector<u8> Ln; // Ln[l-1] = left end of bracket l
typedef vector<vector<int>> Adj;
string code(const Adj&a,int u,int par,int mark){vector<string>c;for(int w:a[u])if(w!=par)c.push_back(code(a,w,u,mark));sort(c.begin(),c.end());string s=u==mark?"[":"(";for(auto&x:c)s+=x;return s+(u==mark?"]":")");}
bool adjL(const Ln&x,Adj&a){int n=x.size()+1;a.assign(n,{});for(int l=1;l<n;l++){a[x[l-1]].push_back(x[l-1]+l);a[x[l-1]+l].push_back(x[l-1]);}vector<int>st{0};vector<char>s(n);s[0]=1;int k=1;while(st.size()){int u=st.back();st.pop_back();for(int w:a[u])if(!s[w])s[w]=1,k++,st.push_back(w);}return k==n;}
static thread_local double T0;double now(){return chrono::duration<double>(chrono::steady_clock::now().time_since_epoch()).count();}double LIM;
template<class F>void moves(const Ln&x,int J,const string&me,F f){int N=x.size(),n=N+1;vector<int>d(n),h(n+2),h0;for(int l=1;l<=N;l++)d[x[l-1]]++,d[x[l-1]+l]++;for(int i=1;i<n;i++)h[d[i]]++;h0=h;int dv=d[0],L1=0;Ln y=x;int R[4];Adj a;
  auto ch=[&](int i,int s){if(!i){dv+=s;return;}auto b=[&](int q,int e){L1-=abs(h[q]-h0[q]);h[q]+=e;L1+=abs(h[q]-h0[q]);};b(d[i],-1);d[i]+=s;b(d[i],1);};int D0=dv;
  function<bool(int,int)>place=[&](int t,int j)->bool{if(t==j)return L1==0&&dv==D0&&adjL(y,a)&&code(a,0,-1,-1)==me&&f(y);int l=R[t];for(int s=0;s+l<=N;s++)if(s!=x[l-1]){ch(s,1);ch(s+l,1);bool z=false;if(L1<=4*(j-t-1)&&dv<=D0){y[l-1]=s;z=place(t+1,j);y[l-1]=x[l-1];}ch(s,-1);ch(s+l,-1);if(z)return true;}return false;};
  function<bool(int,int,int)>pick=[&](int t,int from,int j)->bool{if(t==j)return now()-T0>LIM||place(0,j);for(int l=from;l<=N;l++){R[t]=l;int p=x[l-1];ch(p,-1);ch(p+l,-1);bool z=pick(t+1,l+1,j);ch(p,1);ch(p+l,1);if(z)return true;}return false;};
  for(int j=1;j<=J;j++)if(pick(0,1,j))return;}
void inserts(const Ln&x,const string&want,vector<Ln>&o){ // all lines x + leaf at a node of the class 'want'
  int N=x.size();Adj a;adjL(x,a);for(int s=1;s<=N+1;s++){int K=0,mn=999;for(int l=1;l<=N;l++){int i=x[l-1];if(i<s&&s<=i+l)K++,mn=min(mn,l);}if(K&&mn!=N-K+1)continue;int d=N+1-K;for(int q:{s-d,s+d}){if(q<0||q>N+1||q==s)continue;int p=q-(q>s);if(code(a,0,-1,p)!=want)continue;Ln y(N+1);for(int l=1;l<=N;l++){int i=x[l-1],j=i+l,b=i+(i>=s),e=j+(j>=s);y[e-b-1]=b;}y[d-1]=min(s,q);o.push_back(y);}}}
int main(int c,char**v){int J=atoi(v[1]);size_t W=atol(v[2]),C=atol(v[3]);int tries=atoi(v[4]);LIM=atof(v[5]);vector<string>in;string s;while(cin>>s)if(s[0]=='(')in.push_back(s);map<int,array<int,2>>tab;double worst=0;
 #pragma omp parallel for schedule(dynamic,1)
 for(size_t q=0;q<in.size();q++){T0=now();const string&t=in[q];vector<int>par;vector<int>st;for(char ch:t){if(ch=='('){par.push_back(st.empty()?-1:st.back());st.push_back(par.size()-1);}else st.pop_back();}int n=par.size();bool ok=false;long seen=0;int far=0;Ln res;
   for(int tr=0;tr<tries&&!ok&&now()-T0<LIM;tr++){mt19937 r(tr*7919+q);vector<char>al(n,1);vector<int>k(n),sz(n);for(int i=1;i<n;i++)k[par[i]]++;vector<int>ord;auto br=[&](int x){while(par[x]>0)x=par[x];return x;};
     int D=k[0];vector<char>in2(n);in2[0]=1;for(int i=1;i<n;i++)if(par[i]==0)in2[i]=1;int cnt=D+1;vector<Ln>S{Ln(D,0)};
     while(cnt<n&&now()-T0<LIM){Adj a0(n);for(int i=1;i<n;i++)if(in2[i])a0[par[i]].push_back(i),a0[i].push_back(par[i]);string me=code(a0,0,-1,-1);
       vector<int>b(n);for(int i=1;i<n;i++)if(in2[i])b[br(i)]++;struct Q{double pr;int y;string w;vector<Ln>O;};vector<Q>c;for(int i=1;i<n;i++)if(!in2[i]&&in2[par[i]])c.push_back({b[br(i)]+(r()%1000)*.001*(1+tr),i,"",{}});sort(c.begin(),c.end(),[](const Q&p,const Q&q){return p.pr<q.pr;});for(auto&z:c)z.w=code(a0,0,-1,par[z.y]);
       set<Ln>sn(S.begin(),S.end());vector<Ln>B=S;auto put=[&](const Ln&x){for(size_t i=0;i<c.size()&&i<6;i++)inserts(x,c[i].w,c[i].O);};for(auto&x:B)put(x);size_t C1=max<size_t>(C/8,1);auto stop=[&](size_t m){if(c[0].O.size()>=W||m>=C||now()-T0>LIM)return true;if(m>=C1)for(auto&z:c)if(z.O.size()>=W)return true;return false;};
       for(size_t i=0;i<B.size()&&!stop(B.size());i++){Ln x=B[i];moves(x,J,me,[&](const Ln&z){if(sn.insert(z).second){B.push_back(z);put(z);}return stop(B.size());});}
       seen+=B.size();Q*g=0;for(auto&z:c)if(z.O.size()>=W){g=&z;break;}if(!g)for(auto&z:c)if(z.O.size()&&(!g||z.O.size()>g->O.size()))g=&z;if(!g)break;auto&O=g->O;sort(O.begin(),O.end());O.erase(unique(O.begin(),O.end()),O.end());shuffle(O.begin(),O.end(),r);if(O.size()>3*W)O.resize(3*W);S=O;in2[g->y]=1;cnt++;far=max(far,cnt);}
     if(cnt==n&&S.size()){Adj a;Adj f(n);for(int i=1;i<n;i++)f[par[i]].push_back(i),f[i].push_back(par[i]);ok=adjL(S[0],a)&&code(a,0,-1,-1)==code(f,0,-1,-1)&&(int)S[0].size()==n-1;res=S[0];}}
   #pragma omp critical
   {double e=now()-T0;tab[n][0]++;tab[n][1]+=ok;if(ok)worst=max(worst,e);if(!ok)printf("open %s n=%d got to %d in %.0f s\n",t.c_str(),n,far,e);}}
 for(auto&e:tab)printf("J=%d W=%zu: n=%d found %d of %d; slowest find %.1f s\n",J,W,e.first,e.second[1],e.second[0],worst);}
