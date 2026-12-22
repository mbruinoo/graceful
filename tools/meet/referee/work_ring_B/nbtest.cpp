// Control: the J-step routine of all_cores.cpp against brute force over all pairs of cores (brackets compared by position).
#define main main_ac
#include "all_cores.cpp"
#undef main
int main(){long pairs=0,bad=0;for(int j=2;j<=3;j++)for(int m=5;m<=14;m++)for(int s=0;s<m;s++){vector<W>X;Gen G;G.f=[&](const W&w){X.push_back(w);};G.run(m,s);if(X.size()>700)continue;
 auto P=[&](const W&w){vector<int>p(m);for(int i=1;i<m;i++)p[abs(w[i]-w[i-1])]=min(w[i],w[i-1]);return p;};
 for(auto&x:X){set<W>A,B;nb(x,j,[&](const W&n){A.insert(n);});auto p=P(x);for(auto&y:X)if(y!=x){auto q=P(y);int d=0;for(int l=1;l<m;l++)d+=p[l]!=q[l];if(d<=j)B.insert(y);
   if(j==2&&d<=2){pairs++;if(x.back()==y.back())puts("tip kept by a 2-step!");}}if(A!=B)bad++;}}
 printf("2-step pairs %ld, disagreements %ld\n",pairs,bad);}
