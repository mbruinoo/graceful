// All-purpose endings (helm, 30 Dec 2026). g++ -O2 -fopenmp -o ending ending.cpp ; [STEM=1] ./ending depth mmax R blocksF seconds
// One numbered node (number 0 here) with m unnumbered nodes still to hang below it. F: the m free numbers, relative (at most blocksF blocks, within -R..R, 0 excluded); L: the m unused lengths (at most 2 blocks, up to 2R).
// For every note of the given depth: is there one (F, L) that finishes EVERY branch with that note, even if the branch is then shown in full? No = a player with this note and one waiting node cannot be safe.
#include <bits/stdc++.h>
#include <omp.h>
using namespace std; typedef uint64_t U;
struct T{vector<int>ch;int size;};vector<T>R;vector<vector<int>>by(1);
void gen(int s){by.push_back({});if(s==1){R.push_back({{},1});by[1]={0};return;}vector<int>cur;function<void(int,int)>rec=[&](int left,int mx){if(!left){R.push_back({cur,s});by[s].push_back(R.size()-1);return;}for(int z=1;z<=left;z++)for(int t:by[z])if(t<=mx){cur.push_back(t);rec(left-z,t);cur.pop_back();}};rec(s-1,INT_MAX);}
bool STEM;string note(int t,int d){int e=t,len=0;if(STEM)while(R[e].ch.size()==1)e=R[e].ch[0],len++;string s="["+to_string(R[t].size)+(len?"s"+to_string(len):"");if(d>1){vector<string>c;for(int x:R[e].ch)c.push_back(note(x,d-1));sort(c.begin(),c.end());for(auto&x:c)s+=x;}return s+"]";}
string sh(int t){string s="(";for(int c:R[t].ch)s+=sh(c);return s+")";}
int W; // offset
typedef vector<pair<int,int>> Q; // waiting: position, tree
bool fin(U F,U L,Q&q){if(q.empty())return 1;auto [x,t]=q.back();q.pop_back();auto&ch=R[t].ch;
  function<bool(size_t,U,U,int)>go=[&](size_t j,U F,U L,int prev)->bool{if(j==ch.size()){Q z=q;return fin(F,L,z);}int from=j&&ch[j]==ch[j-1]?prev+1:0;
    for(U f=F>>from<<from;f;f&=f-1){int y=__builtin_ctzll(f),l=abs(y-x);if(!(L>>l&1))continue;bool p=R[ch[j]].size>1;if(p)q.push_back({y,ch[j]});bool r=go(j+1,F&~(1ull<<y),L&~(1ull<<l),y);if(p)q.pop_back();if(r)return 1;}return 0;};
  bool r=go(0,F,L,-1);q.push_back({x,t});return r;}
// TIDY=1: only one block of numbers a..a+m-1 and one block of lengths b..b+m-1; prints every (a,b) that serves all branches of a note, and how many notes each (a,b) serves.
int main(int c,char**v){int D=atoi(v[1]),M=atoi(v[2]);W=atoi(v[3]);int BF=atoi(v[4]);double lim=atof(v[5]);STEM=getenv("STEM");for(int s=1;s<=M+1;s++)gen(s);double t0=omp_get_wtime();
  for(int m=2;m<=M;m++){vector<U>Fs,Ls;
    function<void(vector<U>&,int,int,int,int,U,bool)>blk=[&](vector<U>&O,int pos,int hi,int left,int b,U cur,bool z){if(!left){O.push_back(cur);return;}if(!b)return;for(int s=pos;s<=hi;s++)for(int k=1;k<=left&&s+k-1<=hi;k++){U a=((1ull<<k)-1)<<s;if(z&&(a>>W&1))break;blk(O,s+k+1,hi,left-k,b-1,cur|a,z);}};
    blk(Fs,0,2*W,m,BF,0,1);blk(Ls,1,2*W,m,2,0,0);
    map<string,vector<int>>C;for(int t:by[m+1])C[note(t,D)].push_back(t);
    if(getenv("ZERO")){U F=((1ull<<m)-1)<<(W+1),L=((1ull<<m)-1)<<1;int bad=0;string ex;for(int t:by[m+1]){Q q{{W,t}};if(!fin(F,L,q)){bad++;ex+=" "+sh(t);}}printf("%d nodes: %zu rooted trees, root cannot be 0 in %d:%s\n",m+1,by[m+1].size(),bad,ex.c_str());fflush(stdout);continue;} // ZERO=1: rooted trees with no graceful labelling that puts 0 on the root
    if(getenv("TIDY")){map<pair<int,int>,int>cnt;int none=0;string ex;for(auto&[k,A]:C){string g;int has=0;for(int a=1;a+m-1<=W;a++)for(int b=1;b<=a;b++){U F=((1ull<<m)-1)<<(W+a),L=((1ull<<m)-1)<<b;bool all=1;for(size_t j=0;j<A.size()&&all;j++){Q q{{W,A[j]}};all=fin(F,L,q);if(!all&&j)swap(A[0],A[j]);}if(all){cnt[{a,b}]++;has++;g+=" "+to_string(a)+"/"+to_string(b);}}
        if(!has){none++;if(none<=6)ex+="  "+k;}if(m<=atoi(getenv("TIDY")))printf("   %s x%zu:%s\n",k.c_str(),A.size(),g.c_str());}
      printf("m %d: %zu notes, %d without a tidy ending%s | a/b:notes served",m,C.size(),none,ex.c_str());vector<pair<int,pair<int,int>>>o;for(auto&[p,q]:cnt)o.push_back({-q,p});sort(o.begin(),o.end());for(size_t i=0;i<o.size()&&i<10;i++)printf(" %d/%d:%d",o[i].second.first,o[i].second.second,-o[i].first);puts("");fflush(stdout);continue;}int bad=0,open=0,multi=0;string ex;U gF=0,gL=0;
    for(auto&[k,A]:C){if(A.size()==1)continue;multi++;atomic<bool>ok{0},late{0};
      #pragma omp parallel
      {vector<int>B=A;reverse(B.begin(),B.end());
        #pragma omp for schedule(dynamic,16)
        for(size_t i=0;i<Fs.size();i++){if(ok||late)continue;if(omp_get_wtime()-t0>lim){late=1;continue;}U dist=0;for(U f=Fs[i];f;f&=f-1)dist|=1ull<<abs(__builtin_ctzll(f)-W);
          int lo=min(W,(int)__builtin_ctzll(Fs[i])),hi=max(W,63-__builtin_clzll(Fs[i]));
          for(U L:Ls){if(ok)break;if(63-__builtin_clzll(L)>hi-lo||!(L&dist))continue;bool all=1;for(size_t j=0;j<B.size();j++){Q q{{W,B[j]}};if(!fin(Fs[i],L,q)){all=0;if(j)swap(B[0],B[j]);break;}}
            if(all){ok=1;
              #pragma omp critical
              gF=Fs[i],gL=L;}}}}
      if(!ok){if(late)open++;else{bad++;if(ex.empty())ex=k+" with "+to_string(A.size())+" branches, e.g. "+sh(A[0])+" "+sh(A.back());}}}
    printf("%sdepth %d, m %d: %zu notes, %d shared by several branches, %d with NO all-purpose ending%s%s",STEM?"stem ":"",D,m,C.size(),multi,bad,open?", undecided ":"",open?to_string(open).c_str():"");if(bad)printf("; first %s",ex.c_str());
    else if(multi&&m<=6){printf("; e.g. F");for(U f=gF;f;f&=f-1)printf(" %d",(int)__builtin_ctzll(f)-W);printf(" L");for(U f=gL;f;f&=f-1)printf(" %d",(int)__builtin_ctzll(f));}printf("  [%.0f s]\n",omp_get_wtime()-t0);fflush(stdout);if(open)break;}}
