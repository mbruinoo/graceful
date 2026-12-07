"""Check families Q (k=6m+1) and P (k=6m-1) from the definition, with this folder's checker
and with the independent windowodd checker. Usage: python3 checkall.py M"""
import sys; sys.dont_write_bytecode=True
from check import check
from famq import Q_legs
from famp import P_legs
import importlib.util
spec=importlib.util.spec_from_file_location('wo_check','../windowodd/check.py')
wo=importlib.util.module_from_spec(spec); spec.loader.exec_module(wo)
M=int(sys.argv[1]) if len(sys.argv)>1 else 300
bq=[m for m in range(1,M+1) if not (check(m,6*m+1,Q_legs(m))[0] and wo.is_top_block(m,6*m+1,Q_legs(m))[0])]
bp=[m for m in range(3,M+1) if not (check(m,6*m-1,P_legs(m))[0] and wo.is_top_block(m,6*m-1,P_legs(m))[0])]
print(f'Q (k=6m+1): m=1..{M}: {M} blocks, failures {bq}')
print(f'P (k=6m-1): m=3..{M}: {M-2} blocks, failures {bp}')
