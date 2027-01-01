// Z(T): graceful labellings with 0 on the root, every copy counted.
// stdin: "cap nodelimit tree" per line (tree = nested brackets, one pair per node; cap 0 = exact)
// stdout: "count status"  status: 0 exact, 1 reached cap (count>=cap), 2 node limit hit (count is a lower bound)
#include <bits/stdc++.h>
using namespace std;
typedef unsigned long long u;
static int n,m,par[64],lab[64],prevsib[64],openAfter[64],deepAfter[64];
static u cap,cnt,lim,vis,mult;
static bool stop;
static u allow[64]; // all labels, except in alpha mode (argument 'alpha')
static void rec(int i,u F,u D){ // F free labels, D unused lengths
  if(i==n){cnt+=mult; if(cap&&cnt>=cap)stop=1; return;}
  if(lim&&++vis>lim){stop=1;return;}
  int p=par[i],pl=lab[p];
  u c=F&((D<<pl)|0);
  u down=0; for(u t=D;t;t&=t-1){int d=__builtin_ctzll(t); if(d<=pl) down|=1ULL<<(pl-d);}
  c=(c|down)&F&allow[i];
  if(prevsib[i]>=0){int q=lab[prevsib[i]]; c&=~((2ULL<<q)-1);}
  for(;c&&!stop;c&=c-1){
    int x=__builtin_ctzll(c); lab[i]=x;
    u F2=F&~(1ULL<<x), D2=D&~(1ULL<<abs(x-pl));
    // every unused length must still be possible
    u A=0; for(int k=openAfter[i];k;k&=k-1){A|=1ULL<<lab[__builtin_ctz(k)];}
    bool ok=1;
    for(u t=D2;t;t&=t-1){int d=__builtin_ctzll(t);
      if(((A<<d)|(A>>d))&F2) continue;
      if(deepAfter[i] && (F2&(F2>>d))) continue;
      ok=0;break;}
    if(ok) rec(i+1,F2,D2);
  }
}
int main(int argc,char**argv){
  bool inner=argc>1&&string(argv[1])=="inner";
  bool alpha=argc>1&&string(argv[1])=="alpha"; // root side gets the small numbers, the other side the large ones
  u C,L; string s;
  while(cin>>C>>L>>s){
    // parse
    vector<int> P; vector<vector<int>> ch; vector<int> st;
    for(char c:s){ if(c=='('){int v=P.size(); P.push_back(st.empty()?-1:st.back()); ch.push_back({}); if(!st.empty())ch[st.back()].push_back(v); st.push_back(v);} else st.pop_back(); }
    n=P.size(); m=n-1; if(n>30){puts("0 2");continue;}
    vector<string> code(n); vector<int> sz(n,1);
    for(int v=n-1;v>=0;v--){ vector<string>k; for(int w:ch[v]){k.push_back(code[w]);sz[v]+=sz[w];} sort(k.begin(),k.end()); string r="("; for(auto&x:k)r+=x; code[v]=r+")"; }
    mult=1;
    for(int v=0;v<n;v++){ sort(ch[v].begin(),ch[v].end(),[&](int a,int b){return sz[a]!=sz[b]?sz[a]>sz[b]:code[a]<code[b];});
      int run=1; for(size_t j=1;j<ch[v].size();j++){ if(code[ch[v][j]]==code[ch[v][j-1]]){run++;mult*=run;} else run=1; } }
    // breadth-first order
    vector<int> ord={0};
    if(!inner){ for(size_t h=0;h<ord.size();h++) for(int w:ch[ord[h]]) ord.push_back(w); }
    else { // argument 'inner': second order, nodes with most children first, leaves last
      vector<int> av(ch[0].begin(),ch[0].end());
      while(!av.empty()){ size_t b=0; for(size_t j=1;j<av.size();j++){ int a=av[j],c=av[b];
            if(ch[a].size()>ch[c].size()||(ch[a].size()==ch[c].size()&&(sz[a]>sz[c]||(sz[a]==sz[c]&&a<c)))) b=j; }
        int v=av[b]; av.erase(av.begin()+b); ord.push_back(v); for(int w:ch[v])av.push_back(w); } }
    vector<int> pos(n); for(int i=0;i<n;i++)pos[ord[i]]=i;
    for(int i=0;i<n;i++){int v=ord[i]; par[i]=i?pos[P[v]]:-1; prevsib[i]=-1;
      if(i){auto&k=ch[P[v]]; for(size_t j=1;j<k.size();j++) if(k[j]==v && code[k[j-1]]==code[v]) prevsib[i]=pos[k[j-1]];}}
    for(int i=0;i<n;i++){ openAfter[i]=0; deepAfter[i]=0; for(int j=i+1;j<n;j++){ if(par[j]<=i) openAfter[i]|=1<<par[j]; else deepAfter[i]=1; } }
    cap=C; lim=L; cnt=0; vis=0; stop=0; lab[0]=0;
    u F=0,D=0; for(int x=1;x<=m;x++){F|=1ULL<<x; D|=1ULL<<x;}
    for(int i=0;i<n;i++)allow[i]=~0ULL;
    if(alpha){ vector<int> dp(n,0); int s=0; for(int i=0;i<n;i++){ if(i)dp[i]=dp[par[i]]^1; if(!dp[i])s++; }
      for(int i=0;i<n;i++) allow[i]= dp[i]? ~((1ULL<<s)-1) : (1ULL<<s)-1; }
    if(n==1){cnt=1;} else rec(1,F,D);
    int status=0; if(cap&&cnt>=cap)status=1; else if(lim&&vis>lim)status=2;
    printf("%llu %d\n",cnt,status); fflush(stdout);
  }
}
