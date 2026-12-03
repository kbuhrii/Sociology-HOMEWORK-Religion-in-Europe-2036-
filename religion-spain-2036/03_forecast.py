"""Forecast national religiosity from the verified aggregate outputs of 02_cohort_analysis.py.
Python 3.9+, pandas, numpy, scipy. No microdata required.
Run: python 03_forecast.py --results-dir cohort_results
"""
import argparse
from pathlib import Path
import numpy as np
import pandas as pd
from scipy.special import expit, logit
from scipy.stats import t

WAVE = {1981:1,1990:2,1995:3,1999:4,2000:4,2007:5,2008:5,2011:6,2017:7}
IND = ['believing','belonging','practice']

def fit_predict(data, year):
    x = data.year.to_numpy(dtype=float) - 2000
    y = logit(data.weighted_pct.to_numpy(dtype=float) / 100)
    X = np.column_stack((np.ones(len(x)), x))
    beta = np.linalg.lstsq(X, y, rcond=None)[0]
    residual = y-X@beta
    df = len(y)-2
    sigma = np.sqrt((residual@residual)/df)
    future = np.array([1.,year-2000])
    pred = future@beta
    # Prediction interval for a future wave-level observation on the logit scale.
    se = sigma*np.sqrt(1+future@np.linalg.solve(X.T@X,future))
    delta = t.ppf(.975,df)*se
    return 100*expit(np.array([pred,pred-delta,pred+delta]))

def main():
    p=argparse.ArgumentParser(); p.add_argument('--results-dir',type=Path,default=Path('cohort_results')); a=p.parse_args()
    national=pd.read_csv(a.results_dir/'national_wave_estimates.csv')
    survey=pd.read_csv(a.results_dir/'national_survey_estimates.csv')
    survey['S002VS']=survey.S020.map(WAVE)
    assert survey.S002VS.notna().all()
    # Use valid-response weight sums to assign the effective calendar year for each pooled estimate.
    survey['weighted_year']=survey.S020*survey.weight_sum
    survey['weighted_outcome']=survey.weighted_pct*survey.weight_sum
    grouped=survey.groupby(['S002VS','indicator'])[['weighted_year','weighted_outcome','weight_sum']].sum()
    grouped['year']=grouped.weighted_year/grouped.weight_sum
    grouped['check_pct']=grouped.weighted_outcome/grouped.weight_sum
    d=national.merge(grouped[['year','check_pct']].reset_index(),on=['S002VS','indicator'],validate='one_to_one')
    assert len(d)==21 and np.allclose(d.weighted_pct,d.check_pct,rtol=0,atol=1e-10)
    assert d.weighted_pct.between(0,100,inclusive='neither').all()
    records=[]
    for v in IND:
        g=d[d.indicator.eq(v)].sort_values('year')
        train=g[g.S002VS.lt(7)]; test=g[g.S002VS.eq(7)]
        assert len(train)==6 and len(test)==1 and train.year.max()<test.year.iloc[0]
        actual=test.weighted_pct.iloc[0]
        pred,lo,hi=fit_predict(train,2017)
        records.append(dict(indicator=v,task='backcast',target_year=2017,n_training_waves=6,predicted_pct=pred,low_pct=lo,high_pct=hi,actual_pct=actual,error_pp=pred-actual,inside_range=bool(lo<=actual<=hi)))
        pred,lo,hi=fit_predict(g,2036)
        records.append(dict(indicator=v,task='forecast',target_year=2036,n_training_waves=7,predicted_pct=pred,low_pct=lo,high_pct=hi,actual_pct=np.nan,error_pp=np.nan,inside_range=None))
    result=pd.DataFrame(records)
    assert ((result.low_pct>=0)&(result.low_pct<=result.predicted_pct)&(result.predicted_pct<=result.high_pct)&(result.high_pct<=100)).all()
    d[['S002VS','indicator','year','weighted_pct']].to_csv(a.results_dir/'forecast_inputs.csv',index=False)
    result.to_csv(a.results_dir/'forecast_results.csv',index=False)
    print(result.round(2).to_string(index=False))
    print('Backcast MAE (percentage points):',round(result.error_pp.abs().mean(),2))
    print('Checks passed: wave reconstruction, no held-out wave in fit, ordered bounded intervals.')

if __name__=='__main__': main()
