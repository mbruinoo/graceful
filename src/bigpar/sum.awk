# sum.awk: totals of fam32 output: trees with no universal line, no par-universal line, and with a leaf class that no line serves (LAST fails)
/CAPPED/ {c++; next}
{d++; s+=$5; if ($5==0) z=z "\n   NO LINE " $1; if ($7==0) {u++; if (u<=4) U=U "\n   U fails " $1 " lines " $5} if ($9==0) p++; if ($19<$17-1) {l++; L=L "\n   LAST fails " $1 " lines " $5 " served " $19 " of " ($17-1)}}
END {printf "decided %d capped %d no universal %d no par %d LAST fails %d%s%s%s\n", d, c, u, p, l, U, L, z}
