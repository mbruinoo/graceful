# tally.awk RES TSV: res of fam32 joined with allroots.py; one line per class of root: tree root deg ecc diam leg lines universal LAST orbits(needed)
NR==FNR{l[$1]=($2=="CAPPED")?-1:$5;u[$1]=$7;L[$1]=$19;o[$1]=$17;next}
{ s=$1; need=o[s]; # leaves hanging on the root are not asked for
  sp=0; d=0; n=length(s); for(i=2;i<n;i++){c=substr(s,i,1); if(c=="("){d++; if(d==1&&substr(s,i+1,1)==")")sp=1} else d--}
  print $2,$3,$4,$5,$6,$7,l[s],u[s],L[s],need-sp,s }
