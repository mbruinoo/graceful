// Words from stdin.  mode whole: is there an alpha-labelling of the whole tree of the word?  mode rows: all rows with ports 0..Q-1, alpha starts.
// ./genlist whole LIM   |   ./genlist rows LIM Q
#define main old_main
#include "gen.cpp"
#undef main
int go(Solver&s,int a,int b,long LIM){int r=-1,sd=1; for(long l=300;l<LIM&&r<0;l*=3) for(int k=0;k<6&&r<0;k++) r=s.run(a,b,l,true,sd++); if(r<0) r=s.run(a,b,LIM,false,0); return r;}
int main(int c,char**v){string m=v[1]; long LIM=atol(v[2]); int Q=c>3?atoi(v[3]):4; vector<string> W; string x; while(cin>>x) W.push_back(x);
  #pragma omp parallel for schedule(dynamic)
  for(int i=0;i<(int)W.size();i++){string o; auto put=[&](int a,int b,int r,Solver&s){o+=W[i]+" "+to_string(a)+" "+to_string(b)+" "+to_string(r); if(r==1) for(int j=0;j<s.n;j++) o+=" "+to_string(s.val[j]); o+="\n";};
    if(m=="whole"){Solver s(W[i],1,1,false); int r=go(s,-3,-2,LIM); put(-3,-2,r,s);}
    else for(int a=-3;a<Q;a++) for(int b=-2;b<Q;b++){ if(b==-1||a==-2||a==-1) continue; Solver s(W[i],a<0,b==-2,false); int r=go(s,a,b,LIM); put(a,b,r,s);}
    #pragma omp critical
    fputs(o.c_str(),stdout);}}
