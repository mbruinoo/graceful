// Reader B's own check of the two small-shape rules. Uses nothing from src/zeronode.
// ./check        : all tests, exit 0 only if everything agrees
// ./check wrong  : same tests against deliberately wrong rules; must exit non-zero
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <vector>
#include <algorithm>
using namespace std;
static bool wrong=false; static long bad=0;
static void fail(const char*w,int a,int b){ static const char*last=0; static int shown=0;
  if(!last||strcmp(last,w)){ last=w; shown=0; } if(shown++<2) printf("  first MISMATCHes: %s a=%d b=%d\n",w,a,b); bad++; }

// Generic exhaustive search: tree as parent array in placing order; nodes 0 and 1
// are the ends of the edge that must be longest. twin[i] = earlier sibling leaf
// (its number must be smaller). The last `tail` nodes are leaves hanging on node 0:
// they can be finished exactly when every unused number x has its length |x-f[0]|
// unused (then give the leaves those numbers), so that step needs no branching.
struct Tree{ vector<int> par,twin; int tail=0; };
struct Solver{
  const Tree&t; int N; vector<int> f; vector<char> num,len;
  Solver(const Tree&t):t(t),N(t.par.size()-1),f(N+1),num(N+1),len(N+1){}
  bool go(int i){
    if(i>N) return true;
    if(i==N+1-t.tail){ for(int x=0;x<=N;x++) if(!num[x]&&len[abs(x-f[0])]) return false; return true; }
    int lo=t.twin[i]>=0?f[t.twin[i]]+1:0;
    for(int x=lo;x<=N;x++){
      if(num[x]) continue; int d=abs(x-f[t.par[i]]); if(len[d]) continue;
      num[x]=len[d]=1; f[i]=x; bool r=go(i+1); num[x]=len[d]=0; if(r) return true;
    }
    return false;
  }
  bool run(){ for(int e=0;e<2;e++){ f[0]=e?N:0; f[1]=N-f[0];
      fill(num.begin(),num.end(),0); fill(len.begin(),len.end(),0);
      num[0]=num[N]=len[N]=1; if(go(2)) return true; } return false; }
};
static int add(Tree&t,int p,int tw=-1){ t.par.push_back(p); t.twin.push_back(tw); return t.par.size()-1; }
static Tree shape1(int a,int b){ Tree t; add(t,-1); add(t,0); int v=add(t,1); int prev=-1;
  for(int i=0;i<b;i++) prev=add(t,v,prev); prev=-1; for(int i=0;i<a;i++) prev=add(t,0,prev); t.tail=a; return t; }
static Tree shape2(int a){ Tree t; add(t,-1); add(t,0); int p=add(t,1); add(t,p); int r=add(t,1); add(t,r);
  int prev=-1; for(int i=0;i<a;i++) prev=add(t,0,prev); t.tail=a; return t; }

// graceful test for an explicit labelling
static bool graceful(const Tree&t,const vector<int>&f){ int N=t.par.size()-1; vector<char>n(N+1),l(N+1);
  for(int i=0;i<=N;i++){ if(f[i]<0||f[i]>N||n[f[i]]) return false; n[f[i]]=1;
    if(i){ int d=abs(f[i]-f[t.par[i]]); if(!d||l[d]) return false; l[d]=1; } } return true; }

static bool rule1(int a,int b,int*Y=0){ int N=a+b+2;
  for(int y=1;y<N;y++){ if(N%y) continue; int k=N/y-1, r=b+1-k;
    if(r<0||r>y-1) continue; if(!wrong && y%2 && r%2) continue;   // wrong: drop parity clause
    if(Y)*Y=y; return true; }
  return false; }
static bool rule2(int a){ if(wrong) return a%2==1;                 // wrong: drop the fifths
  return a%2==1||a%5==0; }

// brute force over all permutations, to test the Solver itself
static bool perms(const Tree&t){ int N=t.par.size()-1; vector<int>f(N+1); for(int i=0;i<=N;i++)f[i]=i;
  do{ if(abs(f[0]-f[1])==N && graceful(t,f)) return true; }while(next_permutation(f.begin(),f.end())); return false; }

int main(int argc,char**argv){
  wrong=argc>1&&!strcmp(argv[1],"wrong");
  // 0. solver against all permutations
  { int c=0; for(int a=0;a<=6;a++) for(int b=0;a+b<=6;b++){ Tree t=shape1(a,b); if(Solver(t).run()!=perms(t)) fail("solver/perm1",a,b); c++; }
    for(int a=0;a<=3;a++){ Tree t=shape2(a); if(Solver(t).run()!=perms(t)) fail("solver/perm2",a,0); c++; }
    printf("0 solver = all permutations on %d small trees\n",c); }
  // 1. rule 1 against exhaustive search of the whole tree
  { int c=0,y=0; for(int a=0;a<=12;a++) for(int b=0;b<=12;b++){ Tree t=shape1(a,b); bool s=Solver(t).run(); c++; y+=s; if(s!=rule1(a,b)) fail("rule1",a,b); }
    printf("1 rule 1 vs search, a,b <= 12: %d trees, %d yes\n",c,y); fflush(stdout); }
  // 2. rule 1 lemma: map z->|z-y| is a bijection C-y -> C-(N-y) iff C has the stated form
  { long c=0; for(int N=2;N<=18;N++) for(int y=1;y<N;y++) for(int m=0;m<(1<<(N-1));m++){
      int C=m<<1; auto in=[&](int z){return z>0&&z<N&&(C>>z&1);};
      if(!in(y)||!in(N-y)) continue;
      int img=0; bool ok=true; for(int z=1;z<N&&ok;z++) if(in(z)&&z!=y){ int w=abs(z-y); if(!in(w)||w==N-y||(img>>w&1)) ok=false; else img|=1<<w; }
      if(ok) ok = img==(C&~(1<<(N-y)));
      bool form=N%y==0; if(form){ for(int z=1;z<N;z++){ if(z>=y&&z%y==0){ if(!in(z)) form=false; }
            else if(z>y){ if(in(z)) form=false; } else if(in(z)&&!in(y-z)) form=false; } }
      c++; if(ok!=form) fail("lemma",N,y); }
    printf("2 lemma, every set C for N <= 18: %ld cases\n",c); }
  // 3. witnesses of rule 1, far out
  { long c=0; for(int a=0;a<=200;a++) for(int b=0;b<=200;b++){ int y; if(!rule1(a,b,&y)) continue;
      int N=a+b+2,k=N/y-1,r=b+1-k; vector<int>R;
      if(r%2) R.push_back(y/2);
      for(int z=1;2*z<y && (int)R.size()+1<r;z++){ R.push_back(z); R.push_back(y-z); }
      vector<char>C(N+1); for(int i=1;i<=k;i++)C[i*y]=1; for(int z:R)C[z]=1;
      Tree t=shape1(a,b); vector<int>f={0,N,y}; for(int z=1;z<N;z++) if(C[z]&&z!=y) f.push_back(z);
      for(int z=1;z<N;z++) if(!C[z]) f.push_back(z);
      if((int)f.size()!=N+1||!graceful(t,f)) fail("witness1",a,b); c++; }
    printf("3 rule 1 witnesses built and verified, a,b <= 200: %ld\n",c); }
  // 4. rule 2 against search of the whole tree
  { for(int a=0;a<=40;a++){ Tree t=shape2(a); if(Solver(t).run()!=rule2(a)) fail("rule2",a,0); }
    printf("4 rule 2 vs search, a <= 40\n"); fflush(stdout); }
  // 5. rule 2: all quadruples; for odd N every solution must be (1,4,3,2) or (3,2,1,4) times N/5
  { long sols=0; for(int a=0;a<=100;a++){ int N=a+5; bool any=false;
      for(int p=1;p<N;p++) for(int q=1;q<N;q++){ if(q==p) continue;
       for(int r=1;r<N;r++){ if(r==p||r==q) continue;
        for(int s=1;s<N;s++){ if(s==p||s==q||s==r) continue;
          int C[4]={p,q,r,s}, L[4]={N-p,abs(p-q),N-r,abs(r-s)}; sort(C,C+4); sort(L,L+4);
          if(memcmp(C,L,sizeof C)) continue; any=true; sols++;
          if(N%2){ int t=N/5; bool ok=N%5==0&&((p==t&&q==4*t&&r==3*t&&s==2*t)||(p==3*t&&q==2*t&&r==t&&s==4*t));
                   if(!ok) fail("odd solution",a,0); } } } }
      if(any!=rule2(a)) fail("rule2 quad",a,0); }
    printf("5 rule 2, all quadruples a <= 100: %ld solutions\n",sols); }
  // 6. rule 2 witnesses, far out
  { long c=0; for(int a=0;a<=5000;a++){ int N=a+5; vector<int>v;
      if(a%2){ if(N>=8) v={N-2,N/2-1,2,1}; else v={1,2,3,5}; }
      else if(a%5==0){ int t=N/5; v={t,4*t,3*t,2*t}; } else continue;
      vector<char>used(N+1); for(int z:v)used[z]=1; vector<int>f={0,N}; f.insert(f.end(),v.begin(),v.end());
      for(int z=1;z<N;z++) if(!used[z]) f.push_back(z);
      Tree t=shape2(a); if((int)f.size()!=N+1||!graceful(t,f)) fail("witness2",a,0); c++; }
    printf("6 rule 2 witnesses verified, a <= 5000: %ld\n",c); }
  printf("mismatches: %ld\n",bad); return bad?1:0;
}
