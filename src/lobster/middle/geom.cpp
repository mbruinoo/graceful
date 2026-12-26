// Counting only: for a pair with no cut, is there a stretch of at least RUN consecutive windows M (first spine letter i) where the slide lemma applies?
//  (1) M is the shortest window from i with p+1 nodes on side 0, b(M)<=q   (2) b(suffix from i) >= q+12   (3) a(M) >= b(y)+s, b(M) >= a(y)+s   (4) y has at least C nodes  (5) b(N) >= a(y)+s
// in one of the four forms (word forwards/backwards, places from the bottom/top).  Words: a few stretches, each of a periodic type (slopes 1/2 .. 2) or random.
#include "../anyletters/common.h"
struct W{vector<int> A,B;int L;W(const string&w){L=w.size();A.assign(L+1,0);B=A;for(int i=0;i<L;i++){int l=w[i]-'0',o=l==2?2:1,h=l?1:0;A[i+1]=A[i]+(i&1?h:o);B[i+1]=B[i]+(i&1?o:h);}}};
static int s=25,C=40,RUN=3,MA=12,ONE=0;
static int best(const W&w,int p,int q,int t){ // longest stretch
 const vector<int>&A=w.A,&B=t?w.B:w.A;int L=w.L,r=0,b=0;const vector<int>&S1=w.B; // side 1 counts
 int j=0;for(int i=1;i<L;i++){if(j<i)j=i;while(j<L&&A[j]-A[i]<p+1)j++;if(A[j]-A[i]<p+1)break;int bm=S1[j]-S1[i],am=A[j]-A[i],ay=A[L]-A[j],by=S1[L]-S1[j],bn=S1[i];bool c3=ONE?(am>=by+s||bm>=ay+s):(am>=by+s&&bm>=ay+s);
  bool ok=bm<=q&&bm+by>=q+MA&&c3&&ay+by>=C&&bn>=ay+s;r=ok?r+1:0;b=max(b,r);}return b;}
int main(int c,char**v){int n=atoi(v[1]),N=atoi(v[2]);ONE=c>3?atoi(v[3]):0;int K=c>4?atoi(v[4]):150;mt19937 g(7);const char*P[]={"10","01","12","21","20","02","1","R","R","20","1021"};long asked=0,cut=0,ok=0,bad=0,one=0;map<int,long> tail;const char*KND=getenv("KIND");
 for(int t=0;t<N;t++){string w;int k=1+g()%4;for(int z=0;z<k;z++){int m=n/k/2+g()%(n/k);const char*x=KND?KND:P[g()%11];int q=0;for(int i=0;q<m;i++){char ch=*x=='R'?'0'+g()%3:x[(w.size()+0*i)%strlen(x)];if(ch=='0'&&w.size()>1&&w[w.size()-1]=='0'&&w[w.size()-2]=='0')ch='1';w+=ch;q+=ch-'0'+1;}}
  if((w.size()&1))w+='1';if(w.find("000")!=string::npos)continue;string r(w.rbegin(),w.rend());W f(w),b(r);int A=f.A[f.L],B=f.B[f.L];
  for(int z=0;z<200;z++){int p=K+g()%max(1,A-2*K),q=K+g()%max(1,B-2*K);asked++;bool ct=false;
   for(int i=1;i<f.L&&!ct;i++){if(f.A[i]>p&&f.B[i]<=q)ct=true;if(A-f.A[i]<=p&&B-f.B[i]>q)ct=true;}if(ct){cut++;continue;}
   int m=0;m=max(m,best(f,p,q,1));m=max(m,best(b,q,p,1));m=max(m,best(f,A-1-p,B-1-q,1));m=max(m,best(b,B-1-q,A-1-p,1));if(m>=RUN)ok++;else{if(bad++<10){printf("no long slide (%d): A%d B%d p%d q%d word ",m,A,B,p,q);/*print slopes*/for(int i=1;i<=8;i++){int j=f.L*i/8;printf("(%d,%d) ",f.A[j],f.B[j]);}puts("");}}}}
 printf("asked %ld, cut %ld, long slide %ld, none %ld\n",asked,cut,ok,bad);}
