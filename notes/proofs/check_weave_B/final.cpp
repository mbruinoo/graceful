// final check, knows nothing of the construction. stdin/file: int32 lo[N], int32 hi[N] (hi counted from the upper end).
// prints "bad ..." or the stretches "u v length" between nodes with not exactly two neighbours.
#include <cstdio>
#include <vector>
#include <cstdlib>
int main(int c,char**v){long N=atol(v[2]);std::vector<int>a(N),b(N);FILE*f=fopen(v[1],"rb");if(!f||fread(a.data(),4,N,f)!=(size_t)N||fread(b.data(),4,N,f)!=(size_t)N){puts("bad file");return 0;}fclose(f);
 std::vector<char>L(N+1,0);std::vector<int>d(N+2,0);int mx=-1,mn=N+1;
 for(long i=0;i<N;i++){b[i]=N-b[i];if(a[i]<0||b[i]>N||b[i]<=a[i]||L[b[i]-a[i]]){puts("bad length");return 0;}L[b[i]-a[i]]=1;if(a[i]>mx)mx=a[i];if(b[i]<mn)mn=b[i];d[a[i]]++;d[b[i]]++;}
 if(mx>=mn){puts("bad: not alpha");return 0;}
 for(long i=0;i<=N;i++)if(!d[i]){puts("bad: number not used");return 0;}
 std::vector<int>s(N+2,0),y(2*N);for(long i=0;i<=N;i++)s[i+1]=s[i]+d[i];std::vector<int>p(s.begin(),s.end()-1);
 for(long i=0;i<N;i++){y[p[a[i]]++]=b[i];y[p[b[i]]++]=a[i];}
 // connected: N edges on N+1 numbers and everything reached from 0 -> a tree
 std::vector<char>S(N+1,0);std::vector<int>st{0};S[0]=1;long n=0;while(!st.empty()){int u=st.back();st.pop_back();n++;for(int i=s[u];i<s[u+1];i++)if(!S[y[i]]){S[y[i]]=1;st.push_back(y[i]);}}
 if(n!=N+1){puts("bad: not connected");return 0;}
 for(int u=0;u<=N;u++)if(d[u]!=2)for(int i=s[u];i<s[u+1];i++){int q=u,x=y[i];long l=1;while(d[x]==2){int z=y[s[x]]==q?y[s[x]+1]:y[s[x]];q=x;x=z;l++;}if(u<x)printf("%d %d %ld\n",u,x,l);}
 puts("end");}
