// spare BMAX BRUTE: from the formula list (typed in from list.py's output), for each b: lines of F(j;1,b), j=1,2, on which x comes off alone or with one other leaf (literal removal).
// a third argument also lists the odd b.  BRUTE: for b <= BRUTE the core lines are found by brute force over all slots instead, and compared with the list.
#include "gl.h"
typedef array<int,5> C; // B,A,x,s1,s2 (0 = none)
void addc(set<C>&S,int N,int B,int A4,int x4,vector<int> s4){ // values given times 12, checked integral
 if(A4%12||x4%12)return;C c={B,A4/12,x4/12,0,0};for(size_t i=0;i<s4.size();i++){if(s4[i]%12)return;c[3+i]=s4[i]/12;}if(c[4]&&c[3]>c[4])swap(c[3],c[4]);S.insert(c);}
bool val(int N,int i,const C&c){vector<char> o(N+1,0),l(N+1,0);for(int k=0;k<3+i;k++){if(c[k]<1||c[k]>=N||o[c[k]])return false;o[c[k]]=1;}auto p=[&](int d){d=abs(d);if(!d||d>N||l[d])return false;l[d]=1;return true;};
 if(!p(N)||!p(c[1])||!p(c[0])||!p(c[2]-c[1]))return false;for(int k=0;k<i;k++)if(!p(N-c[3+k]))return false;for(int t=1;t<N;t++)if(!o[t]&&!p(c[0]-t))return false;return true;}
set<C> formula(int i,int N){set<C> S,R;int T=12*N;
 if(i==0){addc(S,N,N-1,(2*T-24)/3,(T-12)/3,{});if((T-12)%2==0)addc(S,N,N-1,(T-12)/2,(3*T-36)/4,{});}
 if(i==1){addc(S,N,N-1,12,T-24,{24});addc(S,N,1,T-12,T/2,{24});addc(S,N,N-1,2*T/3-12,T/3,{2*T/3});addc(S,N,N-1,2*T/3-12,T/3-12,{T/3});addc(S,N,N-1,(T-12)/2,(3*T-60)/4,{(3*T-12)/4});addc(S,N,N-1,T/2-12,3*T/4-12,{T/2});}
 if(i==2){addc(S,N,N-1,24,T-36,{36,48});addc(S,N,2,T-24,T/2,{12,48});addc(S,N,N-1,2*T/3-16,T/3+4,{2*T/3+8,2*T/3-4});addc(S,N,N-1,2*T/3-16,T/3-8,{T/3+4,2*T/3-4});addc(S,N,N-1,2*T/3-16,T/3-20,{T/3+4,T/3-8});
  addc(S,N,N-1,T/2-6,3*T/4-21,{3*T/4+3,3*T/4-9});addc(S,N,N-1,T/2-12,3*T/4-18,{T/2,3*T/4-6});addc(S,N,N-1,T/2-18,3*T/4-15,{T/2+6,T/2-6});}
 for(auto&c:S)if(val(N,i,c))R.insert(c);return R;}
set<C> brute(int i,int N){set<C> S;for(int A=1;A<N;A++)for(int x=1;x<N;x++)if(x!=A&&abs(x-A)!=A)for(int B=1;B<N;B++)if(B!=A&&B!=x&&B!=abs(x-A)){if(i==0){C c={B,A,x,0,0};if(val(N,i,c))S.insert(c);}
  else for(int s=1;s<N;s++){if(i==1){C c={B,A,x,s,0};if(val(N,i,c))S.insert(c);}else for(int t=s+1;t<N;t++){C c={B,A,x,s,t};int l[]={A,B,abs(x-A),N-s,N-t};bool ok=true;for(int p=0;p<5&&ok;p++)for(int q=0;q<p;q++)ok&=l[p]!=l[q];if(ok&&val(N,i,c))S.insert(c);}}}return S;}
Line build(int i,int out,int N,const C&c){ // v on 0 : slot t -> N-t, spares hung outside c
 Line L;set<int> o;for(int k=0;k<3+i;k++)o.insert(c[k]);auto f=[&](int t){return N-t;};L.push_back({0,N});L.push_back({N,f(c[1])});L.push_back({N,f(c[0])});L.push_back({f(c[2]),f(c[1])});for(int k=0;k<i;k++)L.push_back({0,f(c[3+k])});for(int t=1;t<N;t++)if(!o.count(t))L.push_back({f(t),f(c[0])});for(int k=1;k<=out;k++)L.push_back({0,N+k});norm(L);return L;}
int main(int a,char**v){bool ODD=a>3;int BM=atoi(v[1]),BR=atoi(v[2]);long df=0,nb=0;for(int i=0;i<=2;i++)for(int b=2;b<=(i==2?BR:BR+20);b++){auto X=brute(i,b+i+4),Y=formula(i,b+i+4);for(auto&c:X){nb++;if(!Y.count(c)){df++;if(b>5)printf("NOT ON LIST i=%d b=%d\n",i,b);}}for(auto&c:Y)if(!X.count(c))puts("formula line not found by brute force");}
 printf("brute force to b=%d (i=2), %d (i=0,1): %ld core lines, %ld not on a formula (all b<=5 unless listed)\n",BR,BR+20,nb,df);
 for(int j=1;j<=2;j++){vector<int> none;map<string,vector<int>> who;for(int b=2;b<=BM;b++){bool any=false;for(int i=0;i<=j;i++){auto S=b<=5?brute(i,b+i+4):formula(i,b+i+4);for(auto&c:S){Line L=build(i,j-i,b+i+4,c);if(!graceful(L)){puts("bug");return 1;}
    int N=b+i+4,x=N-c[2];string h;if(graceful(take(L,{x})))h="alone";auto d=degs(L);for(int y=1;y<dots(L);y++)if(d[y]==1&&y!=x&&h.empty()&&graceful(take(L,{x,y})))h="pair";if(h.size()){any=true;if(b%2==0||b<=5||ODD)who["core "+to_string(i)+" B="+(2*c[0]>N?"N-"+to_string(N-c[0]):to_string(c[0]))+" A~"+(8*c[1]<N?"0":2*c[1]<N+1&&3*c[1]<2*N-6?"N/2":8*c[1]>7*N?"N":"2N/3")+" "+h+(b%2?" (odd b<=5)":"")].push_back(b);}}}if(!any)none.push_back(b);}
  printf("j=%d: b<=%d with NO line letting x peel (alone or with a leaf): %zu values:",j,BM,none.size());for(size_t k=0;k<none.size()&&k<12;k++)printf(" %d",none[k]);bool ev=true;set<int> q(none.begin(),none.end());for(int b=6;b<=BM;b++)ev&=(bool)q.count(b)==(b%2==0);printf(" ; exactly the even b>=6 (above 5): %s\n",ev?"yes":"no");
  for(auto&z:who){printf("   b even (or <=5), x served by %s: %zu values, first",z.first.c_str(),z.second.size());for(size_t k=0;k<z.second.size()&&k<6;k++)printf(" %d",z.second[k]);puts("");}}return 0;}
