import sys; sys.path.insert(0,'WORK/giants/v4test'); import score, pandas as pd
for s in sys.argv[1:]:
    R=pd.read_csv(f'WORK/giants/v4test/sealed/work/practice_{s}.csv')
    for v in ('v2','v3','near'): print(s,v,*score.verdict(R.assign(result=R[v].astype(bool))))
