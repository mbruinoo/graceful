// Window lemma (section 4), brute force on whole words, from the statement.  Every word of L letters without 0 0 0 (REG letters or more of a regular stretch barred; REG=99: none barred),
// every p, q >= 3: longest run of neighbouring light windows without a good letter in the sense of the lemma; also steps (a) and (b) one by one.   usage: windowB L REG
#include <bits/stdc++.h>
#include <thread>
using namespace std; static int L,REG; static int nd(int l,int spine,int side){return side==spine?(l==2?2:1):(l?1:0);}
struct R{long words=0,win=0,bad=0,fa=0,fb=0;int run=0;string ex;};
static void test(const vector<int>&w,R&r){r.words++;int A[2][40]={},n=w.size();for(int i=0;i<n;i++)for(int s=0;s<2;s++)A[s][i+1]=A[s][i]+nd(w[i],i&1,s);
 for(int p=3;p<A[0][n];p++){int e[40];int m=0;for(int i=0;i<n;i++){int j=i+1;while(j<=n&&A[0][j]-A[0][i]<=p)j++;e[i]=j>n?0:j;if(e[i])m=i+1;}
  for(int q=3;q<=A[1][n];q++){int run=0;bool pb=false;for(int i=0;i<m;i++){int b=A[1][e[i]]-A[1][i];if(b>q){run=0;pb=false;continue;}r.win++;bool g=false;
    for(int c=1;c<=2;c++){int j=e[i]-c;if(j>i&&A[0][j]-A[0][i]==p&&A[1][j]-A[1][i]<=q-1)g=true;}
    int j=e[i]-1,l=w[j],a=A[0][e[i]]-A[0][i];bool claim=(j&1)==0&&a==p+1&&(l==2||(l==0&&w[j-1]!=0));if(!g&&!claim)r.fa++;                       // step (a)
    if(pb&&nd(w[i-1],(i-1)&1,0)==1&&!g)r.fb++;                                                                                                       // step (b)
    if(g)run=0;else{r.bad++;if(++run>r.run){r.run=run;r.ex.clear();for(int x:w)r.ex+=char('0'+x);r.ex+=" p "+to_string(p)+" q "+to_string(q);}}pb=!g;}}}}
static bool ok(const vector<int>&w){int n=w.size();if(n>=3&&!w[n-1]&&!w[n-2]&&!w[n-3])return false;if(n>=REG){bool one=true,alt=true;for(int i=n-REG;i<n;i++){one&=w[i]==1;alt&=w[i]!=1&&(i==n-REG||w[i]!=w[i-1]);}if(one||alt)return false;}return true;}
static void rec(vector<int>&w,R&r){if((int)w.size()==L){test(w,r);return;}for(int c=0;c<3;c++){w.push_back(c);if(ok(w))rec(w,r);w.pop_back();}}
int main(int,char**v){L=atoi(v[1]);REG=atoi(v[2]);R r[27];atomic<int>nx{0};vector<thread>T;for(int t=0;t<4;t++)T.emplace_back([&]{for(;;){int j=nx++;if(j>=27)break;vector<int>w;bool k=true;for(int d:{j/9,j/3%3,j%3}){w.push_back(d);k&=ok(w);}if(k)rec(w,r[j]);}});for(auto&t:T)t.join();
 R s;for(auto&x:r){s.words+=x.words;s.win+=x.win;s.bad+=x.bad;s.fa+=x.fa;s.fb+=x.fb;if(x.run>s.run)s.run=x.run,s.ex=x.ex;}
 printf("L %d, stretches of %d barred: %ld words, %ld light windows, %ld bad; (a) fails %ld, (b) fails %ld; longest run of bad light windows %d  %s\n",L,REG,s.words,s.win,s.bad,s.fa,s.fb,s.run,s.ex.c_str());}
