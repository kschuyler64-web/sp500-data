import unittest
import pandas as pd
from build_sp500_breadth_v21 import (
    split_primary_and_supplemental_sources,
    resolve_source_choices,
    apply_coverage_policy,
)

class BreadthContracts(unittest.TestCase):
    def test_patch_and_splice_are_supplemental(self):
        x=pd.DataFrame([
            {"ticker":"AAA","source":"tiingo","source_rows":100},
            {"ticker":"AAA","source":"tiingo-patch","source_rows":2},
            {"ticker":"AAA","source":"crsp-splice","source_rows":10},
            {"ticker":"AAA","source":"carried-patch","source_rows":1},
        ])
        primary,supp=split_primary_and_supplemental_sources(x)
        self.assertEqual(primary.source.tolist(),["tiingo"])
        self.assertEqual(set(supp.source),{"tiingo-patch","crsp-splice","carried-patch"})

    def test_ambiguous_primary_source_fails_closed(self):
        x=pd.DataFrame([
            {"ticker":"AAA","source":"tiingo","source_rows":100},
            {"ticker":"AAA","source":"crsp","source_rows":10},
        ])
        with self.assertRaises(ValueError):
            resolve_source_choices(x)

    def test_explicit_priority_selects_without_row_count(self):
        x=pd.DataFrame([
            {"ticker":"AAA","source":"tiingo","source_rows":100},
            {"ticker":"AAA","source":"crsp","source_rows":10},
        ])
        chosen=resolve_source_choices(x,["crsp","tiingo"])
        self.assertEqual(chosen.iloc[0].source,"crsp")

    def test_metric_specific_coverage_masks_only_affected_metrics(self):
        x=pd.DataFrame({
            "coverage_price":[1.0],"coverage_20d":[1.0],"coverage_50d":[.96],
            "coverage_200d":[.80],"coverage_52w_low":[.70],
            "pct_above_20d":[70.0],"pct_above_50d":[60.0],
            "pct_above_200d":[55.0],"pct_within_1pct_52w_low":[8.0],
            "volume_coverage_active":[1.0],"volume_coverage_directional_active":[1.0],
            "volume_coverage_directional":[1.0],"advancing_volume_observed":[100.0],
            "declining_volume_observed":[50.0],"up_volume_share_observed":[.67],
        })
        y=apply_coverage_policy(x,.95,.95)
        self.assertEqual(y.pct_above_20d.iloc[0],70.0)
        self.assertEqual(y.pct_above_50d.iloc[0],60.0)
        self.assertTrue(pd.isna(y.pct_above_200d.iloc[0]))
        self.assertTrue(pd.isna(y.pct_within_1pct_52w_low.iloc[0]))
        self.assertFalse(bool(y.coverage_flag.iloc[0]))

if __name__=="__main__":
    unittest.main()
