// swap search: rooted tree (parents on stdin), root number 0, other numbers each remainder mod k twice; want edge remainders each twice
#include <bits/stdc++.h>
using namespace std;
int main(){ int k,m; mt19937 r(1); string name;
  while(cin>>k>>name){ m=2*k; vector<int>par(m+1,-1),col(m+1,0); vector<vector<int>>ch(m+1); vector<int>st{0}; int n=0;
    for(char c:name){ if(c=='('){n++;par[n]=st.back();col[n]=col[par[n]]^1;ch[par[n]].push_back(n);st.push_back(n);} else st.pop_back(); }
    bool ok=0; for(int t=0;t<200&&!ok;t++){ vector<int>x(m+1,0),e(m+1),cnt(k,0); vector<int>v; for(int i=0;i<m;i++)v.push_back(i%k); shuffle(v.begin(),v.end(),r); for(int i=1;i<=m;i++)x[i]=v[i-1];
      auto ed=[&](int i){int d=col[i]?x[i]-x[par[i]]:x[par[i]]-x[i]; return (d%k+k)%k;};
      int cost=0; for(int i=1;i<=m;i++){e[i]=ed(i);cnt[e[i]]++;} for(int c=0;c<k;c++)cost+=(cnt[c]-2)*(cnt[c]-2);
      for(int it=0;it<200000&&cost;it++){ int a=1+r()%m,b=1+r()%m; if(x[a]==x[b])continue;
        vector<int>T{a,b}; for(int c:ch[a])T.push_back(c); for(int c:ch[b])T.push_back(c); sort(T.begin(),T.end()); T.erase(unique(T.begin(),T.end()),T.end());
        int nc=cost; auto mv=[&](int c,int d){ nc+=(cnt[c]+d-2)*(cnt[c]+d-2)-(cnt[c]-2)*(cnt[c]-2); cnt[c]+=d;};
        swap(x[a],x[b]); vector<int>old; for(int i:T){old.push_back(e[i]); mv(e[i],-1); e[i]=ed(i); mv(e[i],1);}
        if(nc<=cost || r()%2000==0) cost=nc; else { swap(x[a],x[b]); for(size_t j=0;j<T.size();j++){int i=T[j]; cnt[e[i]]--; e[i]=old[j]; cnt[e[i]]++;} } }
      ok=!cost; }
    if(!ok) printf("NOTFOUND %d %s\n",k,name.c_str()); else printf("ok %d\n",k); fflush(stdout); } }
