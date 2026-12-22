// find.cpp [joint] < CODES : T with y = [], one per line (with "joint": also a = {}).  Finds a line of T with v on 0 in which y (and a) come off alone, or proves by full search that there is
// none.  Slots of p, y, the largest hub h (and a) are guessed first; then lengths N, N-1, ... each either goes to a leaf of h or to another edge.  Every line found is re-checked from the definition.
#include <bits/stdc++.h>
#include <thread>
#include <mutex>
#include <atomic>
using namespace std; typedef unsigned long long U;
struct S{int n,N,y=-1,a=-1,p,w,k;vector<int>P;vector<vector<int>>C;vector<int>x;U used;vector<pair<int,int>>E;vector<char>done;int left;bool J,out=false;U nodes=0;vector<int>hl;
 int ys,yd,as,ad;
 bool okb(int s,int t,int l){if(s>t)swap(s,t);if(l!=yd&&((s<ys&&ys<t)!=(l>yd)))return false;if(J&&l!=ad&&((s<as&&as<t)!=(l>ad)))return false;return true;}
 bool rec(int l){if(++nodes>400000000ULL){out=true;return false;}
  while(l==yd||(J&&l==ad))l--;
  if(l<=0){for(char d:done)if(!d)return false;return left==0;}
  int h=x[w];if(left)for(int z=0;z<2;z++){int s=z?h+l:h-l;if(s<0||s>N||(used>>s&1)||!okb(h,s,l))continue;used|=1ULL<<s;left--;hl.push_back(s);if(rec(l-1))return true;hl.pop_back();left++;used&=~(1ULL<<s);}
  for(size_t e=0;e<E.size();e++)if(!done[e]){auto[u,c]=E[e];if(x[u]>=0&&x[c]>=0){if(abs(x[u]-x[c])==l&&okb(x[u],x[c],l)){done[e]=1;if(rec(l-1))return true;done[e]=0;}continue;}
   if(C[c].empty()&&e&&E[e-1].first==u&&C[E[e-1].second].empty()&&!done[e-1])continue; // twins in order
   if(x[u]>=0||x[c]>=0){int f=x[u]>=0?u:c,g=f==u?c:u;for(int z=0;z<2;z++){int s=z?x[f]+l:x[f]-l;if(s<0||s>N||(used>>s&1)||!okb(x[f],s,l))continue;x[g]=s;used|=1ULL<<s;done[e]=1;if(rec(l-1))return true;done[e]=0;used&=~(1ULL<<s);x[g]=-1;}}
   else for(int s=0;s+l<=N;s++)if(!(used>>s&1)&&!(used>>(s+l)&1)&&okb(s,s+l,l))for(int z=0;z<2;z++){x[u]=z?s:s+l;x[c]=z?s+l:s;used|=1ULL<<s|1ULL<<(s+l);done[e]=1;if(rec(l-1))return true;done[e]=0;used&=~(1ULL<<s|1ULL<<(s+l));x[u]=x[c]=-1;}}
  return false;}
 string run(const string&s,bool j){J=j;vector<int>st;for(char h:s){if(h=='('||h=='['||h=='{'){if(h=='[')y=P.size();if(h=='{')a=P.size();P.push_back(st.empty()?-1:st.back());st.push_back(P.size()-1);}else st.pop_back();}
  n=P.size();N=n-1;C.resize(n);for(int i=1;i<n;i++)C[P[i]].push_back(i);p=P[y];auto L=[&](int u){int c=0;for(int q:C[u])c+=C[q].empty()&&q!=y&&q!=a;return c;};
  if(J)w=P[a];else{w=-1;for(int i=1;i<n;i++)if(i!=p&&!C[i].empty()&&(w<0||L(i)>L(w)))w=i;}if(w<0)w=0;k=L(w);
  for(int i=1;i<n;i++){if(i==y||i==a||(P[i]==w&&C[i].empty()))continue;E.push_back({P[i],i});}
  vector<int>hs;if(!w)hs={0};else for(int i=0;i<=N/2;i++){hs.push_back(N-i);if(i&&i!=N-i)hs.push_back(i);}
  for(int h:hs)for(int ps=1;ps<=N;ps++)if(ps!=h)for(ys=1;ys<=N;ys++)if(ys!=h&&ys!=ps){yd=abs(ys-ps);for(as=J?1:0;as<=(J?N:0);as++){if(J){if(as==h||as==ps||as==ys)continue;ad=abs(as-h);if(ad==yd||(( min(h,as)<ys&&ys<max(h,as))!=(ad>yd))||((min(ps,ys)<as&&as<max(ps,ys))!=(yd>ad)))continue;}
   x.assign(n,-1);x[0]=0;x[w]=h;x[p]=ps;x[y]=ys;used=1ULL|1ULL<<h|1ULL<<ps|1ULL<<ys;if(J){x[a]=as;used|=1ULL<<as;}left=k;done.assign(E.size(),0);hl.clear();if(rec(N))goto found;if(out)return "OPEN";}}
  return "NONE";
  found:vector<pair<int,int>>B;for(auto[u,c]:E)B.push_back({x[u],x[c]});for(int q:hl)B.push_back({h_(),q});B.push_back({x[p],x[y]});if(J)B.push_back({x[w],x[a]});
  auto gr=[&](int o){vector<int>q;for(auto[u,c]:B)if(u!=o&&c!=o){int f=u-(o>=0&&u>o),g=c-(o>=0&&c>o);q.push_back(abs(f-g));}sort(q.begin(),q.end());for(size_t i=0;i<q.size();i++)if(q[i]!=(int)i+1)return false;return q.size()==size_t(o<0?N:N-1);};
  if(!gr(-1)||!gr(x[y])||(J&&!gr(x[a])))return "WRONG";
  string r="LINE";for(auto[u,c]:B)r+=" "+to_string(min(u,c))+"-"+to_string(max(u,c));return r;}
 int h_(){return x[w];}
};
int main(int c,char**v){bool J=c>1;vector<string>T;string s;while(cin>>s)T.push_back(s);atomic<size_t>j{0};mutex m;vector<thread>W;for(int t=0;t<4;t++)W.emplace_back([&]{for(size_t i;(i=j++)<T.size();){S q;string r=q.run(T[i],J);lock_guard<mutex>g(m);cout<<T[i]<<" "<<r<<endl;}});for(auto&t:W)t.join();}
