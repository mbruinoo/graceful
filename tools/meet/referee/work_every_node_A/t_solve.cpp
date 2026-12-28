#include "lab.h"
int main(int argc,char**argv){ mt19937 r(atoi(argv[1])); int fail=0,tot=0,ex=0; time_t T=time(0);
 for(int it=0;it<400&&time(0)-T<200;it++){ int L=8+r()%80; Word w; while((int)w.size()<L){ int c=r()%4; int s=w.size(); if(!c&&s>=2&&!w[s-1]&&!w[s-2]) continue; w.push_back(c);} 
   int p=r()%5,q=r()%9; Tree t=build(w); End a={p,(bool)(r()&1)}; End b={q,a.top}; if(r()&1){b={1+(int)(r()%2),(bool)(r()&1)};} 
   if(t.n<26) continue; if(p==0&&q<5&&b.val==q) continue;
   if(excluded(w.data(),L,a,b)){ex++; continue;} int sf=t.sz[0],sl=t.sz[t.col[t.spine[L-1]]];
   int pa=a.top?sf-1-a.val:a.val, pb=b.top?sl-1-b.val:b.val; if(t.col[t.spine[L-1]]==0&&pa==pb) continue;
   Lab l; tot++; if(!solve(w,a,b,l)){fail++; printf("fail L=%d p=%d%d q=%d%d w=",L,a.val,a.top,b.val,b.top); for(int c:w)printf("%d",c); puts("");} else if(!isAlpha(t,l)) {puts("BAD");} fflush(stdout); }
 printf("tot %d fail %d excluded %d\n",tot,fail,ex); }
