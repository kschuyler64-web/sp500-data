from pathlib import Path
import json
import pandas as pd
O=Path("output")
a=pd.read_csv(O/"true_new_high_low_baseline.csv",parse_dates=["date"])
b=pd.read_csv(O/"true_new_high_low_corrected.csv",parse_dates=["date"])
cols=[c for c in a.columns if c in b.columns and c!="date"]
m=a.merge(b,on="date",suffixes=("_base","_corrected"),validate="one_to_one")
rows=[]
for _,r in m.iterrows():
 changes={}
 for c in cols:
  x,y=r[f"{c}_base"],r[f"{c}_corrected"]
  if pd.isna(x) and pd.isna(y): continue
  if x!=y: changes[c]={"baseline":None if pd.isna(x) else float(x),"corrected":None if pd.isna(y) else float(y)}
 if changes: rows.append({"date":r.date.date().isoformat(),"changes":changes})
expected={"2019-04-02","2019-06-03"}
assert {x["date"] for x in rows}==expected, rows
for x in rows:
 d=x["changes"]
 assert d["active_members"]["corrected"]-d["active_members"]["baseline"]==1,d
 assert d["priced_members"]["corrected"]-d["priced_members"]["baseline"]==1,d
 assert d["eligible_252_members"]["corrected"]-d["eligible_252_members"]["baseline"]==1,d
diff=pd.DataFrame([{"date":x["date"],"field":k,"baseline":v["baseline"],"corrected":v["corrected"]}
 for x in rows for k,v in x["changes"].items()])
diff.to_csv(O/"membership_correction_breadth_impact_v2.csv",index=False)
summary={"same_price_and_recycled_inputs_for_both_runs":True,
 "membership_difference_only":"BHF added 2019-04-02; FLR added 2019-06-03; next-day removal snapshots inserted",
 "dates_with_any_output_difference":[x["date"] for x in rows],
 "field_differences":{x["date"]:x["changes"] for x in rows},
 "interpretation":"Data correction impact diagnostic only; not a portfolio or strategy performance test."}
(O/"membership_correction_breadth_impact_v2.json").write_text(json.dumps(summary,indent=2))
print(json.dumps(summary,indent=2))
