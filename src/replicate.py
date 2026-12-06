#!/usr/bin/env python3
"""Recompute selected stage-specific financial measures and factorial sensitivity.
No national total, no cross-bucket aggregation, no network or external packages.
"""
import csv,itertools,json,argparse
from pathlib import Path
from decimal import Decimal as D
from collections import defaultdict
ROOT=Path(__file__).resolve().parents[1]
TIERS={'T1_only':{'T1'},'T1_T2_core':{'T1','T2'},'T1_T2_T3_separate':{'T1','T2','T3'}}
BOUNDARIES={'all_stage_specific':lambda r:True,'financing_only':lambda r:r['measure_family'] in {'commitment','facility_disbursement','government_development_loan_receipt','government_equity_money_receipt'},'observed_transfers_only':lambda r:r['measure_family'] in {'facility_disbursement','government_development_loan_receipt','government_equity_money_receipt'},'strict_core_segment_capital_cost':lambda r:r['measure_family']=='core_segment_capital_cost','exclude_mixed_procurement':lambda r:r['measure_family']!='signed_procurement'}
SCHEMES=['baseline','attribution_first','source_first','no_corroboration_weight']; THRESHOLDS=[50,60,70,80,85]
def read(path):
 with path.open(newline='',encoding='utf-8') as f:return list(csv.DictReader(f))
def write(path,rows):
 with path.open('w',newline='',encoding='utf-8') as f:
  w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
def group(rows):
 g=defaultdict(list); seen=set()
 for r in rows:
  if not r['obs_id'] or r['obs_id'] in seen:raise ValueError('Duplicate or missing observation identity')
  seen.add(r['obs_id']);g[r['bucket']].append(r)
 return dict(sorted(g.items()))
def measure(rows):
 if not rows:raise ValueError('Empty selection is not zero investment')
 for k in ['bucket','tier','measure_family','currency','price_basis']:
  if len({r[k] for r in rows})!=1:raise ValueError('Incompatible '+k)
 if len({r['obs_id'] for r in rows})!=len(rows):raise ValueError('Duplicate observation')
 if any(not r['amount_base'] or not D(r['amount_base']).is_finite() for r in rows):raise ValueError('Missing or nonfinite amount')
 return {**{k:rows[0][k] for k in ['bucket','tier','measure_family','currency','price_basis']},'amount':str(sum(D(r['amount_base']) for r in rows)),'observations':len(rows),'projects':len({r['project_id'] for r in rows})}
def run(rows):
 g=group(rows); base=[measure(rs) for rs in g.values()]; omits=['none']+sorted({r['source_family'] for r in rows}); scenarios=[]; details=[]
 for i,(tier,bound,scheme,threshold,omit) in enumerate(itertools.product(TIERS,BOUNDARIES,SCHEMES,THRESHOLDS,omits),1):
  sid=f'S{i:04d}'; eligible=[r for r in rows if r['tier'] in TIERS[tier] and BOUNDARIES[bound](r) and r['source_family']!=omit and D(r[scheme])>=threshold]; ids={r['obs_id'] for r in eligible};complete=[b for b,rs in g.items() if all(r['obs_id'] in ids for r in rs)]
  scenarios.append(dict(scenario_id=sid,tier_rule=tier,boundary=bound,scheme=scheme,threshold=threshold,omitted_source=omit,retained_observations=len(eligible),retained_projects=len({r['project_id'] for r in eligible}),complete_buckets=len(complete)))
  for b in complete:
   m=measure(g[b]);details.append(dict(scenario_id=sid,bucket=b,currency=m['currency'],amount=m['amount'],observations=m['observations']))
 return base,scenarios,details
def equal(actual,expected):
 assert len(actual)==len(expected),(len(actual),len(expected))
 for a,e in zip(actual,expected):
  assert set(a)==set(e)
  for k,v in a.items():
   if k=='amount':assert D(v)==D(e[k]),(k,v,e[k])
   else:assert str(v)==e[k],(k,v,e[k])
def main():
 p=argparse.ArgumentParser();p.add_argument('--output',type=Path,default=ROOT/'outputs');p.add_argument('--bucket',help='Report one complete named measure, never an overall sum');a=p.parse_args(); rows=read(ROOT/'data/selected_observations.csv');g=group(rows)
 if a.bucket:
  if a.bucket not in g:p.error('Unknown bucket; no overall total is defined')
  print(json.dumps(measure(g[a.bucket]),indent=2));return
 base,scenarios,details=run(rows);a.output.mkdir(parents=True,exist_ok=True)
 for name,rs in [('approved_measurements',base),('scenario_counts',scenarios),('scenario_bucket_results',details)]:
  equal(rs,read(ROOT/'expected'/f'{name}.csv'));write(a.output/f'{name}.csv',rs)
 print(json.dumps({'selected_observations':len(rows),'approved_measures':len(base),'scenarios':len(scenarios),'scenario_measure_results':len(details),'all_reference_values_matched':True,'scope':'curated-data replication only'},indent=2))
if __name__=='__main__':main()
