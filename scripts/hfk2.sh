# HF energy (eps_DFT + Sigma_x - v_xc) of the highest occupied and lowest empty band at each band-path k-point
for d in "$@"; do
  printf "%-16s" $d
  awk '/kpoint:/{if(k)printf " k%s:%9.4f/%8.4f", k, ho, lu; k=$2; ho=-1e9; lu=1e9} $2=="(occ)"{e=$4+$6-$7; if(e>ho)ho=e} $2=="(vir)"{e=$4+$6-$7; if(e<lu)lu=e} END{printf " k%s:%9.4f/%8.4f\n", k, ho, lu}' $d/bandstructure_SCF_and_G0W0
done
