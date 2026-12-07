import math
def fee(cents, qty):
    p = cents/100.0
    raw = 0.07*qty*p*(1-p)
    charged = math.ceil(raw*100 - 1e-9)/100
    return raw, charged
# exact formula values (match agent-calc: 0.07*p*(1-p))
cases = [(85,1,0.0089250,0.01),(50,1,0.0175000,0.02),(70,1,0.0147000,0.02),
         (90,1,0.0063000,0.01),(95,1,0.0033250,0.01),(85,10,0.0892500,0.09)]
ok=True
for c,q,raw_exp,chg_exp in cases:
    raw,chg = fee(c,q)
    r = abs(raw-raw_exp)<1e-9 and abs(chg-chg_exp)<1e-9
    ok = ok and r
    print(f"{'PASS' if r else 'FAIL'} p={c}c q={q}: raw={raw:.7f} (exp {raw_exp}) charged=${chg:.2f} (exp ${chg_exp})")
print("ALL PASS" if ok else "FAILURES"); 
import sys; sys.exit(0 if ok else 1)
