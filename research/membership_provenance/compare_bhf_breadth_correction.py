from pathlib import Path
import pandas as pd
OUT=Path("output")
a=pd.read_csv(OUT/"true_new_high_low_baseline.csv",parse_dates=["date"])
b=pd.read_csv(OUT/"true_new_high_low_corrected.csv",parse_dates=["date"])
keys=["date"]
cols=[c for c in a.columns if c in b.columns and c!="date"]
m=a.merge(b,on="date",suffixes=("_base","_corrected"),validate="one_to_one")
rows=[]
for _,r in m.iterrows():
    changes={}
    for c in cols:
        x,y=r[f"{c}_base"],r[f"{c}_corrected"]
        if pd.isna(x) and pd.isna(y): continue
        if x!=y: changes[c]={"baseline":None if pd.isna(x) else float(x),"corrected":None if pd.isna(y) else float(y)}
    if changes: rows.append({"date":r["date"].date().isoformat(),"changes":changes})
assert len(rows)==1 and rows[0]["date"]=="2019-04-02", rows[:10]
diff=pd.DataFrame([{"date":x["date"],"field":k,"baseline":v["baseline"],"corrected":v["corrected"]}
                   for x in rows for k,v in x["changes"].items()])
diff.to_csv(OUT/"bhf_breadth_correction_impact.csv",index=False)
assert int(diff.loc[diff.field=="active_members","corrected"].iloc[0] - diff.loc[diff.field=="active_members","baseline"].iloc[0])==1
summary={
 "same_price_and_recycled_inputs_for_both_runs":True,
 "membership_difference_only":"BHF added to April 2, 2019 membership",
 "dates_with_any_output_difference":[x["date"] for x in rows],
 "field_differences":rows[0]["changes"],
 "interpretation":"This is a data correction impact check, not a strategy performance test."
}
import json
(OUT/"bhf_breadth_correction_impact.json").write_text(json.dumps(summary,indent=2))
print(json.dumps(summary,indent=2))
