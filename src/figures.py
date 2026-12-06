#!/usr/bin/env python3
"""Publication figures from R11 CSVs. No cross-stage monetary totals."""
import argparse,csv
from pathlib import Path
import matplotlib as mpl
mpl.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
P=Path(__file__).resolve().parents[1];p=argparse.ArgumentParser();p.add_argument('--results',type=Path,default=P/'data'/'figure_inputs');p.add_argument('--figures',type=Path,default=P/'outputs'/'figures');a=p.parse_args();a.figures.mkdir(parents=True,exist_ok=True)
mpl.rcParams.update({'font.family':'DejaVu Sans','font.size':10,'axes.spines.top':False,'axes.spines.right':False,'axes.labelcolor':'#263648','axes.titlecolor':'#172b3c','xtick.color':'#334155','ytick.color':'#334155','axes.grid':True,'grid.color':'#dce3e9','grid.alpha':.65,'axes.axisbelow':True,'svg.hashsalt':'r11-figures','savefig.facecolor':'white','figure.facecolor':'white'})
colors=['#2b617f','#b66a3b','#498671','#7e688b']
def read(n):
 with (a.results/(n+'.csv')).open(encoding='utf-8') as f:return list(csv.DictReader(f))
def fig(title,ylabel,note,size=(7.6,4.8)):
 f,ax=plt.subplots(figsize=size);f.subplots_adjust(left=.13,right=.96,top=.83,bottom=.21);ax.set_title(title,loc='left',fontsize=13,fontweight='bold',pad=14);ax.set_ylabel(ylabel);f.text(.13,.045,note,fontsize=8,color='#475569',wrap=True);return f,ax
def save(f,n):
 f.savefig(a.figures/(n+'.png'),dpi=300,metadata={'Software':'R11 reproducible figures'});f.savefig(a.figures/(n+'.svg'),metadata={'Date':None,'Creator':'R11 reproducible figures'});plt.close(f)
# 1 - CRS coverage
r=read('crs_reporting_coverage');f,ax=fig('Bangladesh CRS reporting coverage, 2015–2025','Source records','Source: uploaded CRS files, R02 extract. 2025 is a partial reporting snapshot, not an investment decline.');x=np.arange(len(r));bars=ax.bar(x,[int(t['bangladesh_rows']) for t in r],color=[colors[0]]*10+[colors[1]]);bars[-1].set_hatch('///');ax.set_xticks(x,[t['year'] for t in r],rotation=35);ax.set_ylim(0,7200);ax.annotate('135 records', (10,135),xytext=(8.5,1600),arrowprops={'arrowstyle':'-','color':'#475569'},fontsize=9);save(f,'01_crs_coverage')
# 2 - matched execution curves
r=read('chinese_loan_execution');f,ax=fig('Selected Chinese loan execution','Cumulative disbursement / commitment (%)','Source: AidData narrative citing ERD. Matched snapshots only; underlying historical ERD tables not independently retrieved.');labels={'GCDF:52654':'National Data Center (T2)','GCDF:38335':'Info-Sarker III (T3)','GCDF:52765':'Telecom modernization (T3)'}
for i,(k,label) in enumerate(labels.items()):
 rr=[t for t in r if t['project_id']==k];ax.plot([int(t['as_of'][:4]) for t in rr],[float(t['ratio_pct']) for t in rr],marker=['o','s','^'][i],lw=2,color=colors[i],label=label)
ax.set_xticks([2018,2019,2020,2021]);ax.set_ylim(0,109);ax.legend(loc='lower right',frameon=False,fontsize=9);save(f,'02_chinese_loan_execution')
# 3 - matched composition as shares of cost, not new flows
r=[t for t in read('ipff_financing_composition') if t['tier'] in ('T2','T3')];f,ax=fig('IPFF II subproject financing composition','Share of reported project cost (%)','Source: World Bank IPFF II completion report. USD-equivalent financing composition; not a time series of cash receipts.');x=np.arange(len(r));bottom=np.zeros(len(r))
for i,(field,label) in enumerate([('equity_share_pct','Equity'),('facility_share_pct','Facility loan'),('other_share_pct','Other financing')]):
 vals=np.array([float(t[field]) for t in r]);ax.bar(x,vals,bottom=bottom,label=label,color=colors[i]);
 for j,v in enumerate(vals):ax.text(j,bottom[j]+v/2,f'{v:.1f}%',ha='center',va='center',color='white',fontsize=9,fontweight='bold')
 bottom+=vals
ax.set_xticks(x,['Felicity IDC\nT2','Summit\nT3','Fiber@Home\nT3']);ax.set_ylim(0,114);ax.legend(loc='upper center',ncol=3,frameon=False,fontsize=9);save(f,'03_ipff_financing_composition')
# 4 - cable cost only
r=read('cable_annual_cost_and_receipts');f,ax=fig('Third submarine cable: annual capital-cost additions','BDT crore','Source: BSCPLC FY2025 financial statements, Note 5. T3 complementary infrastructure. Capital costs, not financing receipts.');x=np.arange(len(r));vals=[float(t['cwip_additions_bdt'])/1e7 for t in r];ax.bar(x,vals,color=colors[0]);ax.set_xticks(x,[t['fiscal_year'] for t in r]);ax.set_ylim(0,580)
for j,v in enumerate(vals):ax.text(j,v+12,f'{v:,.2f}',ha='center',fontsize=9)
save(f,'04_cable_capital_cost')
# 5 - separate government receipts, missing not zero
f,ax=fig('Third submarine cable: government financing receipts','BDT crore','Source: BSCPLC FY2025 accounts. 2020–21 receipts unknown. Equity money is not issued shares.\nNot additive to capital costs.');x=np.arange(len(r));lo=[float(t['government_loan_receipts_bdt'])/1e7 if t['government_loan_receipts_bdt'] else np.nan for t in r];eq=[float(t['government_equity_money_receipts_bdt'])/1e7 if t['government_equity_money_receipts_bdt'] else np.nan for t in r];ax.bar(x,lo,color=colors[0],label='Development loans');ax.bar(x,eq,bottom=lo,color=colors[2],label='Equity money');ax.text(0,9,'Not reported',ha='center',fontsize=8);ax.set_xticks(x,[t['fiscal_year'] for t in r]);ax.set_ylim(0,205);ax.legend(frameon=False,loc='upper right');save(f,'05_cable_government_receipts')
# 6 - uncertainty by complete buckets
r=read('confidence_sensitivity');f,ax=fig('Confidence sensitivity of complete measurement groups','Complete groups (out of 15)','Source: R10 scoring rubric applied to the R11 approved subset. Scores are heuristics, not probabilities.');schemes=[('baseline','Baseline'),('attribution_first','Attribution-first'),('source_first','Source-first'),('no_corroboration_weight','No corroboration weight')]
for i,(key,lbl) in enumerate(schemes):
 rr=[t for t in r if t['scheme']==key];ax.plot([int(t['threshold']) for t in rr],[int(t['complete_buckets']) for t in rr],marker=['o','s','^','D'][i],color=colors[i],lw=2,label=lbl)
ax.set_xticks([50,60,70,80,85]);ax.set_ylim(-.5,16);ax.set_xlabel('Minimum confidence score');ax.legend(frameon=False,loc='lower left',fontsize=8);save(f,'06_confidence_sensitivity')
# 7 - coverage and approved observations, use counts on separate axes? one chart only approved vs no totals
r=read('source_family_coverage');r=[t for t in r if int(t['approved'])];r.sort(key=lambda t:int(t['approved']));f,ax=fig('Approved observations by source family','', 'Source: R11 approved subset. Counts reflect reporting granularity, not investment volume or source independence.',size=(8.3,4.5));f.subplots_adjust(left=.41,right=.95,top=.82,bottom=.20);labels={'Bangladesh Submarine Cables accounts':'Submarine cable accounts','Bangladesh procurement disclosure':'Government procurement','AidData/RAND shared lineage':'AidData/RAND','World Bank/IDA':'World Bank/IDA'};vals=[int(t['approved']) for t in r];ax.barh([labels[t['source_family']] for t in r],vals,color=colors[0]);ax.set_xlabel('Approved observations');ax.set_xlim(0,22)
for j,v in enumerate(vals):ax.text(v+.3,j,str(v),va='center')
save(f,'07_approved_source_coverage')
