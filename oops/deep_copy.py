from copy import copy
from copy import deepcopy

arun_fvt_foods=[
    ["dosa","tea"],
    ["biriyani","lime juice"],
    ["chapathi","lime juice"]
]

resin_fvt_foods=deepcopy(arun_fvt_foods)

resin_fvt_foods[0][0]="idli"
print("arun",arun_fvt_foods)
print("resin",resin_fvt_foods)