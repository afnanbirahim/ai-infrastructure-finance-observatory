import unittest,sys
from pathlib import Path
from decimal import Decimal
ROOT=Path(__file__).resolve().parents[1];sys.path.insert(0,str(ROOT/'src'))
from replicate import group,measure,read,run,equal
class TestReplication(unittest.TestCase):
 @classmethod
 def setUpClass(cls):
  cls.rows=read(ROOT/'data/selected_observations.csv');cls.groups=group(cls.rows);cls.base,cls.scenarios,cls.details=run(cls.rows)
 def test_baseline(self):
  self.assertEqual(len(self.rows),33);self.assertEqual(len(self.base),15);equal(self.base,read(ROOT/'expected/approved_measurements.csv'))
 def test_scenario_counts(self):
  self.assertEqual(len(self.scenarios),1500);equal(self.scenarios,read(ROOT/'expected/scenario_counts.csv'))
 def test_scenario_measures(self):
  self.assertEqual(len(self.details),3172);equal(self.details,read(ROOT/'expected/scenario_bucket_results.csv'))
 def test_cross_bucket_rejected(self):
  with self.assertRaises(ValueError):measure(self.rows)
 def test_duplicate_rejected(self):
  with self.assertRaises(ValueError):group(self.rows+[self.rows[0]])
  with self.assertRaises(ValueError):measure([self.rows[0],self.rows[0]])
 def test_missing_rejected(self):
  with self.assertRaises(ValueError):measure([{**self.rows[0],'amount_base':''}])
 def test_mixed_currency_rejected(self):
  with self.assertRaises(ValueError):measure([self.rows[0],{**self.rows[0],'obs_id':'test-new','currency':'XYZ'}])
 def test_empty_is_not_zero(self):
  with self.assertRaises(ValueError):measure([])
 def test_no_t1(self):
  self.assertTrue(all(r['complete_buckets']==0 for r in self.scenarios if r['tier_rule']=='T1_only'))
 def test_strict_capital(self):
  r=next(r for r in self.scenarios if r['tier_rule']=='T1_T2_T3_separate' and r['boundary']=='strict_core_segment_capital_cost' and r['scheme']=='baseline' and r['threshold']==50 and r['omitted_source']=='none');self.assertEqual(r['complete_buckets'],1)
 def test_no_source_substitute(self):
  baseline=[r for r in self.scenarios if r['tier_rule']=='T1_T2_T3_separate' and r['boundary']=='all_stage_specific' and r['scheme']=='baseline' and r['threshold']==50]; self.assertEqual(sorted(r['complete_buckets'] for r in baseline),[8,11,13,13,15])
 def test_threshold_monotonic(self):
  keys={(r['tier_rule'],r['boundary'],r['scheme'],r['omitted_source']) for r in self.scenarios}
  for k in keys:
   rs=sorted([r for r in self.scenarios if (r['tier_rule'],r['boundary'],r['scheme'],r['omitted_source'])==k],key=lambda x:x['threshold']); self.assertTrue(all(a['complete_buckets']>=b['complete_buckets'] for a,b in zip(rs,rs[1:])))
if __name__=='__main__':unittest.main()
