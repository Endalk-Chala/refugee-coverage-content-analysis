"""Statistical utilities for two independent ARL coding records; no adjudication."""
import argparse, csv, json, math, pathlib, collections
import numpy as np
import pandas as pd
from scipy.stats import fisher_exact, chi2_contingency, mannwhitneyu, binomtest
from scipy.stats.contingency import odds_ratio
HERE=pathlib.Path(__file__).resolve().parent
PHASES=('training','reliability','main')
CRITERIA=('control','attitude','reciprocity','identity','need')

def wilson(k,n):
    if not n:return (np.nan,np.nan)
    z=1.95996398454;p=k/n;d=1+z*z/n;center=(p+z*z/(2*n))/d;rad=z*math.sqrt(p*(1-p)/n+z*z/(4*n*n))/d
    return max(0,center-rad),min(1,center+rad)

def anyyes(df,keys):
    z=df[keys];return pd.Series(np.where(z.eq('yes').any(axis=1),1,np.where(z.eq('no').all(axis=1),0,np.nan)),index=df.index)

def binary(s):return s.map({'yes':1,'no':0})

def official_voice(df,side,voice):
    # Among articles with a judgment in this direction, whether at least one criterion assigns the dominant voice to the specified category.
    present=[f'carin_{c}_{side}' for c in CRITERIA]; voices=[x+'_voice' for x in present]
    y=anyyes(df,present); obs=df[voices].eq(voice).any(axis=1); unresolved=pd.Series(False,index=df.index)
    for p,v in zip(present,voices):unresolved |= df[p].isna() | (df[p].eq('yes') & df[v].isna())
    return pd.Series(np.where(y.ne(1),np.nan,np.where(obs,1,np.where(unresolved,np.nan,0))),index=df.index)

def compare(rows,label,a,b,ga,gb,scope):
    a=a.dropna().astype(int);b=b.dropna().astype(int);ka=int(a.sum());kb=int(b.sum());na=len(a);nb=len(b)
    r=dict(test=label,scope=scope,group_a=ga,group_b=gb,a_yes=ka,a_n=na,b_yes=kb,b_n=nb,a_share=ka/na if na else np.nan,b_share=kb/nb if nb else np.nan)
    r['a_ci_low'],r['a_ci_high']=wilson(ka,na);r['b_ci_low'],r['b_ci_high']=wilson(kb,nb)
    r.update(odds_ratio=np.nan,or_ci_low=np.nan,or_ci_high=np.nan,p=np.nan,test_type='not_estimable')
    t=[[ka,na-ka],[kb,nb-kb]]
    if na and nb and 0<ka+kb<na+nb:
        _,p,_,ex=chi2_contingency(t,correction=False)
        if (ex<5).any(): _,p=fisher_exact(t);method='Fisher exact (two-sided)'
        else:method='Pearson chi-square (two-sided)'
        o=odds_ratio(t,kind='conditional'); ci=o.confidence_interval();r.update(odds_ratio=o.statistic,or_ci_low=ci.low,or_ci_high=ci.high,p=p,test_type=method)
    rows.append(r)

def alpha_pair(a,b,lom):
    pairs=[(x,y) for x,y in zip(a,b) if pd.notna(x) and pd.notna(y)]
    if not pairs:return (np.nan,0,np.nan)
    n=len(pairs);v=[k for pair in pairs for k in pair]
    if lom in ('ordinal','ratio','interval'):
        try:pairs=[(float(x),float(y)) for x,y in pairs];v=[k for pair in pairs for k in pair]
        except ValueError:return np.nan,n,np.nan
    counts=collections.Counter(v);cats=sorted(counts);N=2*n
    def delta(x,y):
        if x==y:return 0.
        if lom=='nominal':return 1.
        if lom=='ratio':return ((x-y)/(x+y))**2 if x+y else 0.
        if lom=='interval':return (x-y)**2
        lo,hi=sorted((x,y));return (sum(counts[z] for z in cats if lo<=z<=hi)-(counts[lo]+counts[hi])/2)**2
    do=sum(delta(x,y) for x,y in pairs)/n;de=sum(counts[x]*counts[y]*delta(x,y) for x in cats for y in cats)/(N*(N-1))
    return (1-do/de if de else np.nan,n,sum(x==y for x,y in pairs)/n)
