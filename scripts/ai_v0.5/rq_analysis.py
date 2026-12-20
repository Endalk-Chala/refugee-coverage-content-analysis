"""Investigator-only descriptive tables supplementing frozen v0.5 analyses."""
from pathlib import Path
import argparse, numpy as np, pandas as pd
from validate_and_analyze import lock_and_load, reliability, gate, control, binary, majority, vars_for_direction

def combined_need(d,status):
    f='carin_need_favourable';u='carin_need_unfavourable'
    eligibility,reason=gate(status,[f,u])
    rows=[]
    for case,g in d.groupby('case'):
        known=g[f].isin(['yes','no']) & g[u].isin(['yes','no'])
        cats={'favourable_only':(g[f].eq('yes')&g[u].eq('no')),'unfavourable_only':(g[f].eq('no')&g[u].eq('yes')),'both':(g[f].eq('yes')&g[u].eq('yes')),'neither':(g[f].eq('no')&g[u].eq('no')),'unknown':~known}
        for k,v in cats.items():
            rows.append(dict(case=case,classification=k,n=int(v.sum()),known=int(known.sum()),total=len(g),eligibility=eligibility,reason=reason))
    return rows

def need_voices(d,status):
    rows=[]
    for case,g in d.groupby('case'):
        for direction in ('favourable','unfavourable'):
            k='carin_need_'+direction;v=k+'_voice'
            e,r=gate(status,[k,v])
            active=g[g[k].eq('yes')]; counts=active[v].fillna('unknown_applicable').value_counts()
            for cat,n in counts.items():
                rows.append(dict(case=case,direction=direction,voice=cat,n=int(n),observed=int(active[v].notna().sum()),applicable=len(active),eligibility=e,reason=r))
    return rows

def outlet_patterns(d,status):
    rows=[]
    national=d[d.outlet_category.ne('minnesota')]
    for grouping in ('outlet_category','outlet'):
        for stratum,ds in national.groupby(grouping):
            both=ds.case.nunique()==2
            for case,g in ds.groupby('case'):
                req=['carin_control_favourable','carin_control_unfavourable']
                measures=[('H1a control present',control(g),req),('H1b unfavourable among control present',binary(g.loc[control(g).eq(1),req[1]]),req),('H2 favourable identity',binary(g.carin_identity_favourable),['carin_identity_favourable'])]
                side='favourable' if case=='afrikaner' else 'unfavourable'
                measures.append(('H3 article majority official, '+side,majority(g,side),vars_for_direction(side)))
                for measure,x,req in measures:
                    e,r=gate(status,req);x=x.dropna()
                    rows.append(dict(grouping=grouping,stratum=stratum,both_cases=both,case=case,measure=measure,yes=int(x.sum()),observed=len(x),share=float(x.mean()) if len(x) else np.nan,total=len(g),eligibility=e,reason=r))
    return rows

def main():
    p=argparse.ArgumentParser();p.add_argument('--root',type=Path,required=True);p.add_argument('--out',type=Path,required=True);a=p.parse_args();a.out.mkdir(parents=True,exist_ok=True)
    m,vs,dfs,records,coverage,issues=lock_and_load(a.root,a.out)
    status,complete=reliability(m,vs,dfs,records,coverage,a.out)
    if not complete: print('Not run: incomplete reliability');return
    for coder,d in dfs.items():
        d=d[d.phase.ne('training')]
        if len(d)!=91: print('Not run for coder',coder,': incomplete non-training corpus');continue
        out=a.out/('coder_'+coder);out.mkdir(exist_ok=True)
        pd.DataFrame(combined_need(d,status)).to_csv(out/'RQ1_need_joint_direction.csv',index=False)
        pd.DataFrame(need_voices(d,status)).to_csv(out/'RQ1_need_voice.csv',index=False)
        pd.DataFrame(outlet_patterns(d,status)).to_csv(out/'RQ3_national_strata.csv',index=False)
        # The frozen within-original-window sensitivity applied to the supplementary RQ descriptors.
        within=d[d.packet_flag.eq('')]
        pd.DataFrame(combined_need(within,status)).to_csv(out/'RQ1_need_joint_direction_within_original_windows.csv',index=False)
        pd.DataFrame(need_voices(within,status)).to_csv(out/'RQ1_need_voice_within_original_windows.csv',index=False)
        pd.DataFrame(outlet_patterns(within,status)).to_csv(out/'RQ3_national_strata_within_original_windows.csv',index=False)
        # RQ2 already produced by validate_and_analyze.py.
        print(coder,'RQ descriptive outputs saved; only firm variables qualify for unqualified AI-diagnostic claims.')
if __name__=='__main__':main()
