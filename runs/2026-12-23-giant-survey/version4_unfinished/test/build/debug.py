import sys,pickle,json,pandas as pd,numpy as np
sys.path.insert(0,'WORK/giants/v4test/sealed/build'); import make as K, ref, practice
seed=sys.argv[1]; k=pd.read_csv(K.O+f'practice_{seed}_key.csv'); T=pickle.load(open(K.O+f'practice_{seed}.pkl','rb')); R=practice.evaluate(k,T,('v2','v3','near')); R.to_csv(K.O+f'practice_{seed}.csv',index=False)
m=k.merge(R[['ref_text','near','v3','near_e']],on='ref_text')
for q in m[(m.kind=='planted')&~m.near.astype(bool)].itertuples(): print(q.group,q.note,round(q.normal,1),[(f['start'],f['end'],f['depth'],f['testable'],f['target']) for f in json.loads(q.fades)],q.near_e,q.v3)
