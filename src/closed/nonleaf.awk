# counts (tree, non-leaf root) pairs without a build in a ROOTS=all result
{ delete d; split($0,h,"|"); m=split(h[1],e," "); for(i=3;i<=m;i++){split(e[i],q,"-"); d[q[1]]++; d[q[2]]++}
  k=split(h[2],r," "); for(i=1;i<=k;i++){split(r[i],q,":"); if(d[q[1]]>1){a++; if(q[2]!~/^1/){b++; if(b<4)print h[1],"root",q[1],q[2]}}} } END{print "trees",NR,"non-leaf roots",a,"not found",b+0}
