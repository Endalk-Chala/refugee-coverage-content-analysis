#!/usr/bin/env python3
"""Frozen ARL v0.5 production validation and analysis. Never imputes/adjudicates ratings.
AI-only agreement does not establish human intercoder reliability.
Inputs remain private. Run after the independent coding records are locked.
"""
import argparse, collections, csv, hashlib, json, math, pathlib, sys
import numpy as np
import pandas as pd
from scipy import stats
from scipy.special import expit
from scipy.optimize import minimize
from analysis_helpers import alpha_pair, wilson, compare, binary, anyyes, official_voice
ROOT=pathlib.Path(__file__).resolve().parent
PHASES=('training','reliability','main')
C=('control','attitude','reciprocity','identity','need')
HASH='fba107afb7343cfae61d5cf554cc5d0c8a149f5f38df3d8fe3fa74355392b0d4'
COMMIT='5099cb42b1922eefe8f07b691ee1b9aa5801fa1b'
N={'training':10,'reliability':50,'main':41}
def read(p):return json.loads(p.read_text(encoding='utf-8'))
def hash_file(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def validate(x,p,vs):
    keys={'item_id','status','codes','evidence','uncertainties','flag_adjudication','coder_notes'}
    if not isinstance(x,dict) or set(x)!=keys:return ['Incorrect record keys']
    errors=[]
    if x['item_id']!=p['item_id']:errors.append('Item ID mismatch')
    if x['status'] not in ('coded','blocked') or x['flag_adjudication'] not in ('yes','no'):errors.append('Invalid status/flag')
    c=x['codes'];ev=x['evidence'];u=x['uncertainties'];names={v['name'] for v in vs}
    if not isinstance(c,dict) or set(c)!=names:return errors+['Incorrect code keys']
    if not isinstance(ev,dict) or not isinstance(u,list) or not isinstance(x['coder_notes'],str):return errors+['Malformed evidence/uncertainty/notes']
    uncertain=set()
    for z in u:
        if not isinstance(z,dict) or z.get('variable') not in names or not isinstance(z.get('reason'),str) or not z.get('reason','').strip() or not isinstance(z.get('alternatives'),list):errors.append('Malformed uncertainty');continue
        uncertain.add(z['variable'])
    if (u or p['packet_flags']) and x['flag_adjudication']!='yes':errors.append('Missing adjudication flag')
    if x['status']=='blocked':
        if any(v is not None for v in c.values()) or x['flag_adjudication']!='yes' or not x['coder_notes'].strip():errors.append('Blocked record requires nulls, flag, reason')
        return errors
    locations={'H','FULL_TEXT'}|set(p['paragraphs'])
    for v in vs:
        k=v['name'];val=c[k]
        if val is not None:
            if v['lom']=='ratio':
                if type(val) is not int or val<0:errors.append('Invalid count '+k)
            elif isinstance(val,bool) or str(val) not in {str(t[0]) for t in v['values']}:errors.append('Invalid value '+k)
            e=ev.get(k)
            if not isinstance(e,dict) or not isinstance(e.get('locations'),list) or not e['locations'] or any(t not in locations for t in e['locations']) or not isinstance(e.get('rationale'),str) or not e['rationale'].strip():errors.append('Missing or invalid evidence '+k)
        structural=(k=='official_claim_treatment' and c.get('official_claim_contradicted')=='na') or (k=='numeric_claims_sourced' and c.get('numeric_claims_present')=='no') or (k.startswith('carin_') and k.endswith('_voice') and c.get(k[:-6])=='no')
        if val is None and not structural and k not in uncertain:errors.append('Unexplained null '+k)
        if k.startswith('carin_') and k.endswith('_voice') and val is not None and c.get(k[:-6])!='yes':errors.append('Voice without judgment '+k)
    if c.get('numeric_claims_present')=='no' and c.get('numeric_claims_sourced') is not None:errors.append('Numeric source when no numeric claim')
    if c.get('secondary_frame') is not None and c['secondary_frame']!='none' and c.get('refugee_frame')==c['secondary_frame']:errors.append('Secondary equals primary')
    total=c.get('n_sources_total')
    if type(total) is int:
        for k in ('n_sources_official','n_sources_refugee','n_sources_advocacy'):
            if type(c[k]) is int and c[k]>total:errors.append('Source category exceeds total '+k)
        vals=[c[k] for k in ('n_sources_official','n_sources_refugee','n_sources_advocacy')]
        if all(type(x) is int for x in vals) and sum(vals)>total:errors.append('Source category sum exceeds total')
    return errors
def agreement_status(a,n):
    return 'not_estimable' if n<2 or pd.isna(a) else 'firm' if a>=.8 else 'tentative' if a>=.667 else 'below_threshold'
def lock_and_load(root,out):
    assert hash_file(root/'codebook_v0.5.md')==HASH
    with (root/'frozen_input_hashes.csv').open(newline='') as f:
        for row in csv.DictReader(f):
            assert hash_file(root/row['path'])==row['sha256'], 'Frozen input changed: '+row['path']
    m=pd.read_csv(root/'approved_manifest.csv',dtype=str,keep_default_na=False)
    assert len(m)==101 and m.item_id.is_unique and m.phase.value_counts().to_dict()=={'reliability':50,'main':41,'training':10}
    allrows={'01':[],'02':[]};coverage=[];issues=[];digests=[];records={}
    for phase in PHASES:
        ph=root/phase; ins=read(ph/'instrument.json');idx=read(ph/'packet_index.json');vs=ins['variables']
        assert ins['version']=='0.5' and ins['commit']==COMMIT and ins['codebook_sha256']==HASH and hashlib.sha256(ins['codebook'].encode()).hexdigest()==HASH
        assert idx['instrument_commit']==COMMIT and len(vs)==43 and len(idx['items'])==N[phase]
        expected={i['item_id'] for i in idx['items']};assert expected==set(m.loc[m.phase==phase,'item_id'])
        for coder in ('01','02'):
            count=0;blocked=0;valid=0
            directory=ph/'outputs'/coder
            extras={p.stem for p in directory.glob('*.json')}-expected
            for x in sorted(extras):issues.append(dict(coder=coder,phase=phase,item_id=x,error='Unexpected output'))
            for i in idx['items']:
                item=i['item_id'];p=read(ph/'packets'/f'{item}.json')
                assert p['sha256']==i['sha256']==m.loc[m.item_id==item,'source_sha256'].iat[0]
                f=directory/f'{item}.json'
                if not f.exists():continue
                count+=1
                try:r=read(f);err=validate(r,p,vs)
                except Exception as ex:err=[str(ex)]
                if err:
                    issues.extend(dict(coder=coder,phase=phase,item_id=item,error=x) for x in err);continue
                valid+=1;blocked+=r['status']=='blocked'
                digests.append(dict(coder=coder,phase=phase,item_id=item,sha256=hash_file(f),status=r['status']))
                if r['status']=='blocked':continue
                records[(coder,item)]=r
                allrows[coder].append(dict(item_id=item,**{k:(str(v) if v is not None else None) for k,v in r['codes'].items()}))
            coverage.append(dict(coder=coder,phase=phase,expected=N[phase],files_present=count,valid_records=valid,coded=valid-blocked,blocked=blocked,missing_or_invalid=N[phase]-valid))
    def write(name,rows,fields=None):pd.DataFrame(rows,columns=fields).to_csv(out/name,index=False)
    write('coverage.csv',coverage)
    write('validation_issues.csv',issues,['coder','phase','item_id','error'])
    write('record_hashes.csv',digests,['coder','phase','item_id','sha256','status'])
    names=[v['name'] for v in vs]
    dfs={c:m.merge(pd.DataFrame(rows,columns=['item_id']+names),how='inner',on='item_id',validate='one_to_one') for c,rows in allrows.items()}
    return m,vs,dfs,records,coverage,issues
def reliability(m,vs,dfs,records,coverage,out):
    ids=m.loc[m.phase.eq('reliability'),'item_id'].tolist()
    ds={k:v.set_index('item_id').reindex(ids) for k,v in dfs.items()}
    complete=all(r['coded']==50 for r in coverage if r['phase']=='reliability')
    rr=[];review=[]
    for v in vs:
        k=v['name'];a=ds['01'][k];b=ds['02'][k]
        al,n,pa=alpha_pair(a,b,v['lom']);status=agreement_status(al,n) if complete else 'incomplete_sample'
        rr.append(dict(variable=k,lom=v['lom'],expected_items=50,paired_nonmissing=n,coder_01_only=int((a.notna()&b.isna()).sum()),coder_02_only=int((b.notna()&a.isna()).sum()),both_missing=int((a.isna()&b.isna()).sum()),exact_agree=int((a.notna()&b.notna()&a.eq(b)).sum()),percent_agreement=100*pa if pd.notna(pa) else np.nan,alpha=al if complete else np.nan,status=status,eligibility='firm' if status=='firm' else 'tentative_only' if status=='tentative' else 'no'))
        for item in ids:
            if (('01',item) not in records) or (('02',item) not in records):continue
            x,y=a[item],b[item]
            if (pd.isna(x) and pd.isna(y)) or x==y:continue
            one,two=records[('01',item)],records[('02',item)]
            review.append(dict(item_id=item,variable=k,coder_01=x,coder_02=y,evidence_01=json.dumps(one['evidence'].get(k),ensure_ascii=False),evidence_02=json.dumps(two['evidence'].get(k),ensure_ascii=False),adjudicated_value='',adjudication_notes=''))
    table=pd.DataFrame(rr);table.to_csv(out/'coder_agreement.csv',index=False)
    pd.DataFrame(review,columns=['item_id','variable','coder_01','coder_02','evidence_01','evidence_02','adjudicated_value','adjudication_notes']).to_csv(out/'disagreements_investigator_only.csv',index=False)
    return dict(zip(table.variable,table.status)),complete
def gate(status,vars):
    bad=[f'{v}={status.get(v,"missing")}' for v in vars if status.get(v) not in ('firm','tentative')]
    if bad:return 'not_tested_unreliable','; '.join(bad)
    tentative=[v for v in vars if status[v]=='tentative']
    return ('tentative_only','; '.join(tentative)) if tentative else ('firm_AI_agreement','')
def vars_for_direction(side):
    return [f'carin_{c}_{side}{suffix}' for c in C for suffix in ('','_voice')]
def control(d):return anyyes(d,['carin_control_favourable','carin_control_unfavourable'])
def any_direction(d,c):return anyyes(d,[f'carin_{c}_favourable',f'carin_{c}_unfavourable'])
def test_binary(rows,label,scope,aa,bb,ga,gb,fn,req,status):
    eligibility,reason=gate(status,req)
    r=dict(test=label,scope=scope,group_a=ga,group_b=gb,eligibility=eligibility,reason=reason,required_variables=';'.join(req),a_total=len(aa),b_total=len(bb))
    if eligibility.startswith('not_tested'):
        rows.append({**r,'test_type':'not_run'});return
    tmp=[];compare(tmp,label,fn(aa),fn(bb),ga,gb,scope);rows.append({**tmp[0],**r})
def majority(d,side):
    keys=[f'carin_{c}_{side}' for c in C];obs=d[keys].notna().all(axis=1);n=d[keys].eq('yes').sum(axis=1);off=pd.Series(0,index=d.index)
    for k in keys:
        obs &= ~(d[k].eq('yes') & d[k+'_voice'].isna())
        off += (d[k].eq('yes') & d[k+'_voice'].eq('official')).astype(int)
    return pd.Series(np.where(obs & n.gt(0),off.gt(n/2).astype(int),np.nan),index=d.index)
def fit_logit(d,c,status):
    req=[f'carin_{c}_favourable',f'carin_{c}_unfavourable'];elig,reason=gate(status,req)
    row=dict(criterion=c,eligibility=elig,reason=reason)
    if elig.startswith('not_tested'):return [row]
    f=d[['case','outlet_category']].copy();f['y']=any_direction(d,c);f=f.dropna()
    if f.empty:return [{**row,'reason':'no data'}]
    Z=pd.get_dummies(f[['case','outlet_category']],drop_first=True,dtype=float);Z.insert(0,'intercept',1.)
    X=Z.to_numpy();y=f.y.to_numpy(dtype=float);k=X.shape[1];n=len(y);events=min(y.sum(),n-y.sum());epv=events/k
    row.update(n=n,minority_events=events,parameters=k,epv=epv)
    if len(f.case.unique())<2 or epv<10 or np.linalg.matrix_rank(X)<k:return [{**row,'reason':'Not fitted: EPV < 10, missing case contrast or rank deficient'}]
    obj=lambda b:np.logaddexp(0,X@b).sum()-y@(X@b)
    grad=lambda b:X.T@(expit(X@b)-y)
    res=minimize(obj,np.zeros(k),jac=grad,method='BFGS',options={'gtol':1e-7,'maxiter':500})
    b=res.x;p=expit(X@b);info=X.T@((p*(1-p))[:,None]*X)
    if (not res.success and np.max(np.abs(grad(b)))>1e-5) or np.max(np.abs(b))>15 or np.linalg.cond(info)>1e8:return [{**row,'reason':'Not fitted: convergence or separation'}]
    se=np.sqrt(np.diag(np.linalg.inv(info)))
    return [{**row,'term':term,'odds_ratio':np.exp(coef),'ci_low':np.exp(coef-1.96*s),'ci_high':np.exp(coef+1.96*s),'p':2*stats.norm.sf(abs(coef/s)),'reason':'Unadjusted for within-outlet clustering; diagnostic only'} for term,coef,s in zip(Z.columns,b,se)]
def analyze(d,status,out):
    out.mkdir(parents=True,exist_ok=True)
    tests=[];voice=[];ordinal=[];outlets=[];descs=[];co=[];reg=[];allvars=[]
    for scope,base in [('all_approved',d),('within_original_windows',d[d.packet_flag.eq('')]),('exclude_training',d[d.phase.ne('training')]),('exclude_training_within_windows',d[d.phase.ne('training')&d.packet_flag.eq('')])]:
        # Cases contrasted within same national outlets; all national is sensitivity.
        national=base[base.outlet_category.eq('national_elite')];a=national[national.case.eq('afrikaner')];p=national[national.case.eq('parris')]
        common=set(a.outlet)&set(p.outlet)
        for design,aa,pp in [('matched_national_outlets',a[a.outlet.isin(common)],p[p.outlet.isin(common)]),('all_national',a,p)]:
            s=scope+'/'+design;req=['carin_control_favourable','carin_control_unfavourable']
            test_binary(tests,'H1a control present',s,pp,aa,'parris','afrikaner',control,req,status)
            fn=lambda z:binary(z.loc[control(z).eq(1),'carin_control_unfavourable'])
            test_binary(tests,'H1b unfavourable among control-present',s,pp,aa,'parris','afrikaner',fn,req,status)
            test_binary(tests,'H2 favourable identity',s,aa,pp,'afrikaner','parris',lambda z:binary(z.carin_identity_favourable),['carin_identity_favourable'],status)
            for case,side,dd in [('afrikaner','favourable',aa),('parris','unfavourable',pp)]:
                e,r=gate(status,vars_for_direction(side));row=dict(scope=s,test='H3 article majority official',case=case,direction=side,eligibility=e,reason=r)
                if not e.startswith('not_tested'):
                    x=majority(dd,side).dropna();k=int(x.sum());n=len(x);lo,hi=wilson(k,n);row.update(official=k,known=n,share=k/n if n else np.nan,ci_low=lo,ci_high=hi,p=stats.binomtest(k,n,.5,alternative='greater').pvalue if n else np.nan)
                voice.append(row)
                for c in C:
                    key=f'carin_{c}_{side}';e,r=gate(status,[key,key+'_voice']);row=dict(scope=s,test='H3 criterion descriptive',criterion=c,case=case,direction=side,eligibility=e,reason=r)
                    if not e.startswith('not_tested'):
                        v=dd.loc[dd[key].eq('yes'),key+'_voice'].dropna();k=int(v.eq('official').sum());n=len(v);lo,hi=wilson(k,n);row.update(official=k,known=n,share=k/n if n else np.nan,ci_low=lo,ci_high=hi)
                    voice.append(row)
        local=base[base.case.eq('parris')&base.outlet_category.eq('minnesota')]
        for label,ll in [('parris_local_vs_national',local),('parris_local_vs_national_excluding_sahan',local[local.outlet.ne('Sahan Journal')])]:
            s=scope+'/'+label
            for c in ('need','reciprocity'):
                key=f'carin_{c}_favourable';test_binary(tests,'H4 favourable '+c,s,ll,p,'minnesota','national',lambda z:binary(z[key]),[key],status)
            test_binary(tests,'H5 refugee favourable voice',s,ll,p,'minnesota','national',lambda z:official_voice(z,'favourable','refugee'),vars_for_direction('favourable'),status)
            for key in ('refugee_voice','n_sources_refugee'):
                e,r=gate(status,[key]);row=dict(scope=s,test='H5',variable=key,eligibility=e,reason=r)
                if not e.startswith('not_tested'):
                    l=pd.to_numeric(ll[key],errors='coerce').dropna();b=pd.to_numeric(p[key],errors='coerce').dropna();n1,n2=len(l),len(b);row.update(local_n=n1,national_n=n2,local_median=l.median(),national_median=b.median())
                    if n1 and n2:
                        z=stats.mannwhitneyu(l,b,alternative='two-sided');row.update(u=z.statistic,p=z.pvalue,rank_biserial=2*z.statistic/(n1*n2)-1)
                ordinal.append(row)
        for (case,outlet),g in base.groupby(['case','outlet']):
            for k in status:
                for code,n in g[k].value_counts(dropna=False).items():outlets.append(dict(scope=scope,case=case,outlet=outlet,variable=k,value=code,n=n,total=len(g),eligibility=status[k]))
        for case,g in base.groupby('case'):
            for k in status:
                for code,n in g[k].value_counts(dropna=False).items():allvars.append(dict(scope=scope,case=case,variable=k,value=code,n=n,total=len(g),eligibility=status[k]))
            for c in C:
                for side in ('favourable','unfavourable'):
                    k=f'carin_{c}_{side}';x=binary(g[k]);n=int(x.notna().sum());y=int(x.sum());lo,hi=wilson(y,n);descs.append(dict(scope=scope,case=case,criterion=c,direction=side,yes=y,known=n,total=len(g),ci_low=lo,ci_high=hi,eligibility=status[k]))
                for c2 in C:
                    if c>=c2:continue
                    x,y=any_direction(g,c),any_direction(g,c2);n=int((x.notna()&y.notna()).sum());e,r=gate(status,[f'carin_{t}_{s}' for t in (c,c2) for s in ('favourable','unfavourable')]);co.append(dict(scope=scope,case=case,criterion_a=c,criterion_b=c2,both=int((x.eq(1)&y.eq(1)).sum()),known=n,eligibility=e,reason=r))
        for c in C:
            reg.extend(dict(scope=scope,**r) for r in fit_logit(base,c,status))
    for filename,rows in [('hypothesis_tests',tests),('H3_voice',voice),('H5_ordinal_count',ordinal),('outlet_strata',outlets),('carin_descriptives',descs),('criterion_cooccurrence',co),('all_variable_distributions',allvars),('logistic_models',reg)]:
        pd.DataFrame(rows).to_csv(out/f'{filename}.csv',index=False)
def main():
    p=argparse.ArgumentParser();p.add_argument('--root',type=pathlib.Path,default=ROOT);p.add_argument('--out',type=pathlib.Path,default=ROOT/'investigator_review');p.add_argument('--validate-only',action='store_true');a=p.parse_args();a.out.mkdir(parents=True,exist_ok=True)
    m,vs,dfs,records,coverage,issues=lock_and_load(a.root,a.out)
    print(pd.DataFrame(coverage).to_string(index=False));print('Validation issues:',len(issues))
    status,complete=reliability(m,vs,dfs,records,coverage,a.out)
    if not complete:
        print('FORMAL RELIABILITY INCOMPLETE: alpha and eligibility not reported.');return
    print('AI–AI agreement:',dict(collections.Counter(status.values())))
    if a.validate_only:return
    for k,d in dfs.items():
        if len(d)==101:analyze(d,status,a.out/f'coder_{k}')
        elif len(d[d.phase.ne('training')])==91:analyze(d[d.phase.ne('training')],status,a.out/f'coder_{k}_91_excluding_training')
        else:print('No full or non-training sample tests:',k,len(d))
    print('Independent AI analyses are diagnostic. No human validation or adjudication implied.')
if __name__=='__main__':main()
