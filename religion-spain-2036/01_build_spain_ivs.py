"""Build a Spain-only, research-variable IVS extract (not the full global IVS).

Usage: python 01_build_spain_ivs.py --data-dir /path/to/original/files
Optional: --private-output /path/outside/public/repo/spain_ivs.pkl
The audit CSV contains counts of available answers, not religious outcomes.
Original codes and weights are preserved; no recoding of religious responses.
"""
import argparse
import hashlib
from pathlib import Path
import pandas as pd

EVS_FILE = 'ZA7503_v3-0-0.dta'
WVS_FILE = 'Trends_VS_1981_2022_Stata_v4_1.dta'
COMMON = ['version','doi','S001','S002VS','S003','S006','S007','S007_01',
          'S020','S021','S022','S023','mode','S017','S018','X001','X002','X003',
          'F024','F025','F028','F050']
# Programme-specific fields retained separately; unavailable in other source = NA.
EXTRA = ['S002EVS','S002','S036','pwght','pwgt']
VALID = {'F024': [0,1], 'F025': list(range(10)), 'F028': list(range(1,9)), 'F050': [0,1]}

def sha256(path):
    with path.open('rb') as f:
        return hashlib.file_digest(f, 'sha256').hexdigest()

def load_spain(path, study):
    # The official script uses append; fix its inconsistent wave-name casing.
    rename = {'s002vs':'S002VS'} if study == 1 else {'s002':'S002'}
    with pd.read_stata(path, iterator=True, convert_categoricals=False) as reader:
        original = reader.variable_labels()
    canonical = {rename.get(v,v): v for v in original}
    assert len(canonical) == len(original), 'Variable rename collision'
    assert set(COMMON) <= set(canonical), set(COMMON)-set(canonical)
    selected = [canonical[v] for v in COMMON+EXTRA if v in canonical]
    df = pd.read_stata(path, columns=selected, convert_categoricals=False).rename(columns=rename)
    print(f'{path.name}: {len(df):,} source records; {len(original)} source variables')
    print('SHA256:', sha256(path))
    spain = df.loc[df.S003.eq(724)].copy()
    assert spain.S001.eq(study).all()
    assert spain.S007_01.notna().all() and spain.S007_01.is_unique
    assert spain.S007_01.gt(0).all()
    # IDs stored as doubles by source: retain exact integers, without rounding.
    for c in ['S007_01','S021']:
        assert spain[c].notna().all() and (spain[c] % 1 == 0).all()
        assert spain[c].abs().lt(2**53).all()
        spain[c] = spain[c].astype('int64')
    print(spain[['version','doi']].drop_duplicates().to_string(index=False))
    return spain

def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--data-dir', type=Path, default=Path('.'))
    p.add_argument('--audit-output', type=Path, default=Path('ivs_spain_integration_audit.csv'))
    p.add_argument('--private-output', type=Path, default=None,
                   help='Optional local-only pickle; NEVER publish respondent records')
    args = p.parse_args()
    evs = load_spain(args.data_dir / EVS_FILE, 1)
    wvs = load_spain(args.data_dir / WVS_FILE, 2)
    ivs = pd.concat([evs,wvs], ignore_index=True, sort=False).reindex(columns=COMMON+EXTRA)
    assert len(ivs) == len(evs)+len(wvs)
    assert ivs.S003.eq(724).all()
    assert ivs.S007_01.is_unique and ivs.S007_01.notna().all()
    assert set(ivs.S002VS.unique()) == set(range(1,8))
    assert ivs.S021.nunique() == 10
    for original, study in [(evs,1),(wvs,2)]:
        # Verify every retained source field, including missing codes and weights.
        recovered = ivs.loc[ivs.S001.eq(study),original.columns].reset_index(drop=True)
        pd.testing.assert_frame_equal(recovered,original.reset_index(drop=True),check_dtype=False,check_exact=True)
    assert ivs.loc[ivs.S001.eq(1),'S002VS'].eq(ivs.loc[ivs.S001.eq(1),'S002EVS'].map({1:1,2:2,3:4,4:5,5:7})).all()
    assert ivs.loc[ivs.S001.eq(2),'S002VS'].eq(ivs.loc[ivs.S001.eq(2),'S002']).all()
    records=[]
    for (wave,study,year,survey), g in ivs.groupby(['S002VS','S001','S020','S021'],sort=True):
        row={'ivs_wave':int(wave),'study':'EVS' if study==1 else 'WVS','survey_year':int(year),
             'survey_id':int(survey),'n':len(g),'fieldwork_start':int(g.S022.min()),'fieldwork_end':int(g.S023.max()),
             'birth_year_recorded':int(g.X002.gt(0).sum()),'positive_weight':int(g.S017.gt(0).sum())}
        for var,valid_codes in VALID.items():
            v=g[var]; valid=v.isin(valid_codes)
            row[f'{var}_valid']=int(valid.sum())
            for code in range(-5,0): row[f'{var}_code_m{abs(code)}']=int(v.eq(code).sum())
            row[f'{var}_system_missing']=int(v.isna().sum())
            row[f'{var}_unexpected']=int((~valid & ~v.isin(range(-5,0)) & v.notna()).sum())
            assert row[f'{var}_unexpected']==0
            assert row[f'{var}_valid']+sum(row[f'{var}_code_m{i}'] for i in range(1,6))+row[f'{var}_system_missing']==len(g)
        records.append(row)
    audit=pd.DataFrame(records)
    args.audit_output.parent.mkdir(parents=True,exist_ok=True)
    audit.to_csv(args.audit_output,index=False)
    print('\nAudit by survey:')
    print(audit[['ivs_wave','study','survey_year','n','F050_valid','F024_valid','F025_valid','F028_valid','birth_year_recorded','positive_weight']].to_string(index=False))
    print('\nTotal counts by wave:')
    print(audit.groupby('ivs_wave')[['n','F050_valid','F024_valid','F025_valid','F028_valid','birth_year_recorded','positive_weight']].sum().to_string())
    print('\nAll integration assertions passed:',ivs.shape,'; pandas',pd.__version__)
    print('Audit saved:',args.audit_output)
    if args.private_output:
        args.private_output.parent.mkdir(parents=True,exist_ok=True)
        ivs.to_pickle(args.private_output)
        print('Private data saved locally; do not redistribute:',args.private_output)

if __name__ == '__main__':
    main()
