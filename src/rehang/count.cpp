#include "grid.h"
int main(int c,char**v){ int n=atoi(v[1]),cap=atoi(v[2]); long long t=0; for(int a=1;a<=n/2;a++){ Enum E; auto&o=E.run(a,n-a,cap); t+=o.size()*(2*a<n?1:1); printf(" %d:%zu",a,o.size()); } printf("  n=%d cap=%d total %lld\n",n,cap,t); }
