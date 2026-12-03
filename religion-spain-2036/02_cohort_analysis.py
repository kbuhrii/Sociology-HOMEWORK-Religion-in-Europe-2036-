"""Spain IVS cohort analysis. Python 3.9+, pandas 2.2.3, numpy.
Run: python 02_cohort_analysis.py --data-dir /path/to/raw --output-dir results
Exports aggregates only. Source files are never modified. The 2000 F025
correction is an analytical decision, not an official WVS erratum.
"""
import argparse
from pathlib import Path
import numpy as np
import pandas as pd

IND = ['believing','belonging','practice']
KEY = ['S002VS','cohort']
COHORTS = ['Before 1940','1940-1959','1960-1979','1980-1999','2000 onward']
FILES = {1:'ZA7503_v3-0-0.dta',2:'Trends_VS_1981_2022_Stata_v4_1.dta'}
COLS = ['S001','S003','S002VS','S020','S007_01','X002','X003','S017','F050','F024','F025','F028']

def load(data_dir):
    parts = []
    for programme, filename in FILES.items():
        path = data_dir / filename
        wave = 's002vs' if programme == 1 else 'S002VS'
        cols = [wave if c == 'S002VS' else c for c in COLS]
        if programme == 2: cols += ['F025_WVS']
        raw = pd.read_stata(path, columns=cols, convert_categoricals=False)
        assert len(raw) == {1:224434,2:442473}[programme]
        s = raw.loc[raw.S003.eq(724)].copy().rename(columns={wave:'S002VS'})
        assert len(s) == {1:8849,2:6319}[programme]
        assert s.S001.eq(programme).all()
        parts.append(s)
    ivs = pd.concat(parts,ignore_index=True,sort=False)
    assert len(ivs)==15168 and ivs.S007_01.is_unique and ivs.S007_01.notna().all()
    for s in parts:
        pd.testing.assert_frame_equal(ivs.loc[ivs.S001.eq(s.S001.iloc[0]),s.columns].reset_index(drop=True),s.reset_index(drop=True),check_dtype=False,check_exact=True)
    for v, valid in {'F050':[0,1],'F024':[0,1],'F025':range(10),'F028':range(1,9)}.items():
        assert (ivs[v].isin(list(valid)+list(range(-5,0))) | ivs[v].isna()).all()
    adult = ivs.loc[ivs.X003.ge(18)&ivs.X002.gt(0)].copy()
    assert len(adult)==15164 and adult.S017.notna().all() and adult.S017.gt(0).all()
    adult['believing']=adult.F050.map({0:0,1:1})
    adult['belonging_original']=adult.F025.map({0:0,**dict.fromkeys(range(1,10),1)})
    adult['belonging']=adult.belonging_original.copy()
    affected=adult.S001.eq(2)&adult.S020.eq(2000)&adult.F025_WVS.eq(100000020)&adult.F025.eq(1)
    assert affected.sum()==188
    adult.loc[affected,'belonging']=0
    assert adult.loc[~affected,'belonging'].equals(adult.loc[~affected,'belonging_original'])
    adult['practice']=adult.F028.map({**dict.fromkeys([1,2,3],1),**dict.fromkeys(range(4,9),0)})
    adult['believing_dk_zero']=adult.F050.map({-1:0,0:0,1:1})
    adult['practice_weekly']=adult.F028.map({1:1,2:1,**dict.fromkeys(range(3,9),0)})
    adult['cohort']=pd.cut(adult.X002,[-np.inf,1939,1959,1979,1999,np.inf],labels=COHORTS)
    assert adult.cohort.notna().all()
    assert adult[IND].count().to_dict()=={'believing':13142,'belonging':15087,'practice':15042}
    return adult

def estimates(d,keys,indicators=IND):
    records=[]
    for k,g in d.groupby(keys,observed=True,sort=True):
        k=k if isinstance(k,tuple) else (k,)
        for v in indicators:
            h=g.loc[g[v].notna()]; n=len(h)
            if not n: continue
            w=h.S017.to_numpy(dtype=float); y=h[v].to_numpy(dtype=float)
            p=np.average(y,weights=w); neff=w.sum()**2/np.dot(w,w)
            assert 0<=p<=1 and 0<neff<=n+1e-8
            # Wilson approximation using Kish n_eff; not a design-based CI.
            z=1.959963984540054; den=1+z*z/neff
            center=(p+z*z/(2*neff))/den
            half=z*np.sqrt(p*(1-p)/neff+z*z/(4*neff**2))/den
            records.append({**dict(zip(keys,k)), 'indicator':v,'n':n,'n_total':len(g),'weight_sum':w.sum(),'effective_n':neff,'weighted_pct':100*p,'unweighted_pct':100*y.mean(),'approx_low_pct':100*max(0,center-half),'approx_high_pct':100*min(1,center+half)})
    return pd.DataFrame(records)

def main():
    p=argparse.ArgumentParser(description=__doc__); p.add_argument('--data-dir',type=Path,required=True); p.add_argument('--output-dir',type=Path,default=Path('results')); a=p.parse_args()
    d=load(a.data_dir); a.output_dir.mkdir(parents=True,exist_ok=True)
    print('Adult counts:',d[IND].count().to_dict())
    co=estimates(d,KEY); survey=estimates(d,KEY+['S001','S020']); nat=estimates(d,['S002VS']); nat_s=estimates(d,['S001','S020'])
    assert len(co)==75
    expected_counts = [[1096,1134,1134],[828,897,897],[246,271,271],[1317,1368,1367],[1383,1479,1475],[1161,1284,1291],[383,383,378],[358,371,368],[417,445,437],[620,637,638],[663,697,690],[886,952,956],[97,105,104],[301,507,500],[327,668,670],[559,1024,1022],[243,480,479],[136,138,137],[297,310,309],[420,456,458],[260,272,269],[88,89,89],[309,320,317],[451,477,470],[296,323,316]]
    observed_counts = d.groupby(KEY,observed=True)[IND].count()
    np.testing.assert_array_equal(observed_counts.to_numpy(),expected_counts)
    # Independent aggregation of survey estimates by their valid weight sums.
    s=survey.assign(weighted_num=survey.weighted_pct*survey.weight_sum).groupby(KEY+['indicator'],observed=True).agg(equal_survey_pct=('weighted_pct','mean'),weighted_num=('weighted_num','sum'),sum_w=('weight_sum','sum'),surveys=('weighted_pct','size')).reset_index()
    s['reconstructed_pct']=s.weighted_num/s.sum_w
    co=co.merge(s,on=KEY+['indicator'],validate='one_to_one')
    np.testing.assert_allclose(co.weighted_pct,co.reconstructed_pct,atol=1e-10)
    co['pooling_diff_pp']=co.weighted_pct-co.equal_survey_pct
    # Independent national estimate reconstructed from cohort estimates.
    cn=co.assign(num=co.weighted_pct*co.weight_sum).groupby(['S002VS','indicator']).agg(num=('num','sum'),den=('weight_sum','sum')).reset_index()
    chk=nat.merge(cn,on=['S002VS','indicator'],validate='one_to_one')
    np.testing.assert_allclose(chk.weighted_pct,chk.num/chk.den,atol=1e-10)
    expected=np.array([[91.95,91.05,53.66],[85.97,85.66,40.98],[90.91,86.18,37.50],[84.81,83.01,36.06],[76.25,77.52,23.50],[75.89,76.34,19.52],[68.01,62.51,23.17]])
    np.testing.assert_allclose(nat.pivot(index='S002VS',columns='indicator',values='weighted_pct')[IND].to_numpy(),expected,atol=.006)
    nat_alt=estimates(d,['S002VS'],['believing_dk_zero','belonging_original','practice_weekly'])
    nat_alt['indicator']=nat_alt.indicator.map({'believing_dk_zero':'believing','belonging_original':'belonging','practice_weekly':'practice'})
    nat_alt=nat[['S002VS','indicator','weighted_pct']].merge(nat_alt[['S002VS','indicator','weighted_pct','n']],on=['S002VS','indicator'],suffixes=('_primary','_alternative'),validate='one_to_one')
    nat_alt['alternative_minus_primary_pp']=nat_alt.weighted_pct_alternative-nat_alt.weighted_pct_primary
    alt=estimates(d,KEY,['believing_dk_zero','belonging_original','practice_weekly'])
    alt['indicator']=alt.indicator.map({'believing_dk_zero':'believing','belonging_original':'belonging','practice_weekly':'practice'})
    alt=co[KEY+['indicator','weighted_pct']].merge(alt[KEY+['indicator','weighted_pct','n']],on=KEY+['indicator'],suffixes=('_primary','_alternative'),validate='one_to_one')
    alt['alternative_minus_primary_pp']=alt.weighted_pct_alternative-alt.weighted_pct_primary
    # Symmetric decomposition for the four cohorts present in waves 5 and 7.
    # Shares are among valid responders weighted by S017, not population census shares.
    dec=[]
    for v in IND:
        q=co.loc[co.indicator.eq(v)&co.S002VS.isin([5,7])].copy()
        q['share']=q.weight_sum/q.groupby('S002VS').weight_sum.transform('sum')
        pvt=q.pivot(index='cohort',columns='S002VS',values=['share','weighted_pct'])
        p0,p1=pvt['weighted_pct'][5],pvt['weighted_pct'][7]; s0,s1=pvt['share'][5],pvt['share'][7]
        within=((s1+s0)/2*(p1-p0)).sum(); comp=((p1+p0)/2*(s1-s0)).sum(); total=(s1*p1).sum()-(s0*p0).sum()
        assert np.isclose(within+comp,total)
        dec.append({'indicator':v,'change_pp':total,'within_cohort_pp':within,'composition_pp':comp})
    dec=pd.DataFrame(dec)
    for name,t in [('cohort_estimates',co),('cohort_survey_estimates',survey),('national_wave_estimates',nat),('national_survey_estimates',nat_s),('cohort_sensitivity',alt),('national_sensitivity',nat_alt),('cohort_decomposition',dec)]:
        t.to_csv(a.output_dir/(name+'.csv'),index=False)
    for field in ['weighted_pct','effective_n','pooling_diff_pp']:
        print('\n'+field+'\n',co.pivot(index=KEY,columns='indicator',values=field)[IND].round(2).to_string())
    print('\nMaximum pooling differences:',co.groupby('indicator').pooling_diff_pp.apply(lambda x:x.abs().max()).round(2).to_dict())
    print('\nLargest sensitivity differences:\n',alt.loc[alt.groupby('indicator').alternative_minus_primary_pp.apply(lambda x:x.abs().idxmax())].to_string(index=False))
    print('\nDecomposition:\n',dec.round(2).to_string(index=False))
    print('\nSmall effective n:\n',co.loc[co.effective_n.lt(100),KEY+['indicator','n','effective_n','weighted_pct','approx_low_pct','approx_high_pct']].round(2).to_string(index=False))
    print('\nAll assertions passed; pandas',pd.__version__)

if __name__=='__main__': main()
