// For every tree on n<=N nodes: N(T) = graceful labellings up to Aut, signed sums S0 (sgn*sgn) and S1 (also up/down signs).
// Trees as canonical level sequences (Beyer-Hedetniemi rooted trees, kept when centroid-canonical by string).
#include <bits/stdc++.h>
using namespace std; typedef long long ll;
int n; vector<vector<int>> adj;
string enc(const vector<vector<int>>&a,int v,int p){vector<string> c;for(int w:a[v])if(w!=p)c.push_back(enc(a,w,v));sort(c.rbegin(),c.rend());string s="(";for(auto&x:c)s+=x;return s+")";}
ll autc(const vector<vector<int>>&a,int v,int p){map<string,int>m;ll r=1;for(int w:a[v])if(w!=p){r*=autc(a,w,v);r*=++m[enc(a,w,v)];}return r;}
vector<int> cent(const vector<vector<int>>&a){int n=a.size();vector<int>s(n),best;int b=1e9;function<void(int,int)>d=[&](int v,int p){s[v]=1;int mx=0;for(int w:a[v])if(w!=p){d(w,v);s[v]+=s[w];mx=max(mx,s[w]);}mx=max(mx,n-s[v]);if(mx<b){b=mx;best={v};}else if(mx==b)best.push_back(v);};d(0,-1);return best;}
string canon(const vector<vector<int>>&a){string r;for(int c:cent(a))r=max(r,enc(a,c,-1));return r;}
vector<vector<int>> dec(const string&s){vector<vector<int>>a;vector<int>st;for(char ch:s){if(ch=='('){int v=a.size();a.push_back({});if(st.size()){a[v].push_back(st.back());a[st.back()].push_back(v);}st.push_back(v);}else st.pop_back();}return a;}
int par_[32],lab[32]; ll T0,S0,S1;
int parity(vector<int>p){int s=0;for(size_t i=0;i<p.size();i++)while(p[i]!=(int)i){swap(p[i],p[p[i]]);s^=1;}return s;}
void go(int i,unsigned un,unsigned ul,int ud){ if(i==n){vector<int>a(lab,lab+n),b(n);b[0]=0;for(int v=1;v<n;v++)b[v]=abs(lab[v]-lab[par_[v]]);int s=parity(a)^parity(b);T0++;S0+=s?-1:1;S1+=(s^ud)?-1:1;return;}
 int q=lab[par_[i]];for(int x=0;x<n;x++)if(!(un>>x&1)){int d=abs(x-q);if(ul>>d&1)continue;lab[i]=x;go(i+1,un|1u<<x,ul|1u<<d,ud^(x<q));}}
int main(int c,char**v){int N=atoi(v[1]);set<string>cur={canon({{}})};map<string,ll>pr;pr["()"]=1;
 for(n=2;n<=N;n++){set<string>nx;map<string,vector<string>>sub;for(auto&s:cur){auto a=dec(s);for(int u=0;u<n-1;u++){auto b=a;b.push_back({u});b[u].push_back(n-1);string t=canon(b);nx.insert(t);sub[t].push_back(s);}}
  map<string,ll>nw;int z0=0,z1=0,bad=0,allz=0;string e0,e1,eb;ll mn=1e18;string em;
  for(auto&s:nx){auto a=dec(s);for(int i=0;i<n;i++)for(int w:a[i])if(w>i)par_[w]=i;T0=S0=S1=0;for(int x=0;x<n;x++){lab[0]=x;go(1,1u<<x,1,0);}
   ll A=0;auto ce=cent(a);A=autc(a,ce[0],-1);if(ce.size()==2&&enc(a,ce[0],ce[1])==enc(a,ce[1],ce[0])){A=autc(a,ce[0],ce[1]);A=A*A*2;}
   nw[s]=T0/A;if(T0%A)puts("ERR");if(S0==0){z0++;if(e0=="")e0=s;}if(S1==0){z1++;if(e1=="")e1=s;}
   if(!S0&&!S1)allz++;
   bool ok=false;for(auto&t:sub[s])if(nw[s]>=pr[t])ok=true;if(!ok){bad++;if(eb=="")eb=s;}
   if(nw[s]<mn&&nw[s]>2){mn=nw[s];em=s;}
   if(n<=7)printf("   %s N=%lld S0=%lld S1=%lld\n",s.c_str(),nw[s],S0/A,S1/A);}
  printf("n=%d trees=%zu  S0=0:%d S1=0:%d both:%d  countdrops:%d  ex %s | %s | drop %s  second min %lld %s\n",n,nx.size(),z0,z1,allz,bad,e0.c_str(),e1.c_str(),eb.c_str(),mn,em.c_str());fflush(stdout);
  cur=nx;pr=nw;}}
