// Fewest J-steps in one turn: over all cores X of depth t on m nodes, from X to X with one ring round it (form 1: 2t+1 leaves, form 2: 2t+2).  usage: short t m J
#define main main_ac
#include "all_cores.cpp"
#undef main
int main(int c,char**v){t=atoi(v[1]);int m=atoi(v[2]);J=atoi(v[3]);vector<W>X;Gen G;G.f=[&](const W&w){X.push_back(w);};G.run(m,t);int best[2]={999,999};
 for(auto&x:X){unordered_map<W,int>cur{{x,0}};for(int s=m;s<=m+2*t+2;s++){
   vector<vector<W>>B(1);for(auto&p:cur){if((int)B.size()<=p.second)B.resize(p.second+1);B[p.second].push_back(p.first);}
   for(size_t d=0;d<B.size();d++)for(size_t i=0;i<B[d].size();i++){W y=B[d][i];if(cur[y]<(int)d)continue;nb(y,J,[&](const W&n){auto it=cur.find(n);if(it==cur.end()||it->second>(int)d+1){cur[n]=d+1;if(B.size()<=d+1)B.resize(d+2);B[d+1].push_back(n);}});}
   for(int f=0;f<2;f++)if(s==m+2*t+1+f){int M=s-1;W r;if(!f){for(int i=0;i<t;i++)r+=(char)(t-i),r+=(char)(M-t+1+i);r+=(char)0;for(char z:x)r+=(char)(M-t-z);}else{for(int i=0;i<=t;i++)r+=(char)(t-i),r+=(char)(M-t+i);for(char z:x)r+=(char)(t+1+z);}
     if(!graceful(r))abort();auto it=cur.find(r);if(it!=cur.end())best[f]=min(best[f],it->second);}
   unordered_map<W,int>nx;for(auto&p:cur)for(int g=t+1;g<=s;g++){W y=p.first;for(char&z:y)if(z>=g)z++;y.push_back(g);if(graceful(y)){auto it=nx.find(y);if(it==nx.end()||it->second>p.second)nx[y]=p.second;}}
   cur=nx;}}
 printf("t=%d m=%d J=%d, %zu cores X: fewest steps, %d leaves: %d ; %d leaves: %d  (999 = no turn)\n",t,m,J,X.size(),2*t+1,best[0],2*t+2,best[1]);}
