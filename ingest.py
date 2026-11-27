import json, pathlib, subprocess, pandas as pd
root=pathlib.Path('pulse')
if not root.exists(): subprocess.run(['git','clone','--depth','1','https://github.com/PhonePe/pulse.git',str(root)],check=True)
rows=[]
for p in root.glob('data/aggregated/transaction/country/india/state/*/*/*.json'):
 s,y,q=p.parts[-3:]; d=json.loads(p.read_text())['data']
 for t in d.get('transactionData',[]) or []:
  for v in t['paymentInstruments']:
   rows.append([s,int(y),int(pathlib.Path(q).stem),t['name'],v['count'],v.get('amount')])
df=pd.DataFrame(rows,columns=['state','year','quarter','category','transactions','amount']); assert not df.empty
assert not df.duplicated(['state','year','quarter','category']).any(), 'Unexpected duplicate categories'
df.to_parquet('transactions.parquet',index=False); print(df.shape,df.year.min(),df.year.max(),df.amount.notna().sum())
