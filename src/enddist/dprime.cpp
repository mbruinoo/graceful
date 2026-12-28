// end(T,v) for Van Bussel's D': centres of two stars (a, b leaves) on w, a path of L edges at w, v any node of the path
// (v_j = j steps from the free end).  Complete search.  ./dprime NMAX
#define main near_main
#include "near_end.cpp"
#undef main
int main(int argc,char**argv){int N=atoi(argv[1]);
 for(int n=6;n<=N;n++){int worst=0;string wit;long cnt=0,pos=0;
  for(int L=1;L<=n-5;L++)for(int b=1;;b++){int a=n-3-L-b;if(a<b)break;for(int j=0;j<=L;j++){
    vector<vector<int>>g(n);int id=0;auto add=[&](int p){int c=id++;if(p>=0){g[p].push_back(c);g[c].push_back(p);}return c;};
    vector<int>path{add(-1)};for(int i=1;i<=L;i++)path.push_back(add(path.back()));int w=path[L];for(int s:{a,b}){int c=add(w);for(int i=0;i<s;i++)add(c);}
    vector<signed char>lv;function<void(int,int,int)>dfs=[&](int u,int p,int d){lv.push_back(d);for(int c:g[u])if(c!=p)dfs(c,u,d+1);};dfs(path[j],-1,1);
    Tree T=mk(lv.data(),n);int e=0;while(e<n&&!takes(T,0,e))e++;cnt++;if(e>0)pos++;if(e>worst){worst=e;wit="D'("+to_string(a)+","+to_string(b)+",L="+to_string(L)+") v at "+to_string(j);}}}
  printf("n=%d pairs=%ld end>0: %ld worst end=%d %s\n",n,cnt,pos,worst,wit.c_str());fflush(stdout);}}
