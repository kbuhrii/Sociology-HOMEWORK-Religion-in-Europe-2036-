# Religion in Spain, 2036

## Research objective

This project examines historical changes in believing, belonging and religious practice in Spain, investigates differences between birth cohorts and forecasts the prevalence of each dimension in 2036.

## 1. Data

The analysis uses the Integrated Values Surveys (IVS), combining the European Values Study (EVS) and World Values Survey (WVS) trend files.

Spain was selected because it provides sufficient historical coverage for longitudinal analysis and forecasting.

- Observation period: 1981–2017/2018
- Integrated survey waves: 7
- Individual surveys: 10
- Original Spanish sample: 15,168 respondents
- Final analytical sample: 15,164 adults

One respondent under the age of 18 and three respondents with missing age or birth-year information were excluded.

## 2. Operationalisation

| Dimension | Variable | Operational definition |
|---|---|---|
| Believing | F050 | Belief in God |
| Belonging | F025 | Affiliation with any religious denomination |
| Practice | F028 | Attendance at religious services at least monthly |

Believing is coded as 1 for affirmative responses and 0 for negative responses. Belonging is coded as 1 for denomination categories 1–9 and 0 for no denomination. Practice is coded as 1 for attendance categories 1–3 and 0 for categories 4–8.

Missing and uncertain responses are excluded separately for each indicator.

Four birth cohorts are represented in the analytical sample:

- Born before 1940
- Born between 1940 and 1959
- Born between 1960 and 1979
- Born between 1980 and 1999

## 3. Data preparation and validation

The EVS and WVS datasets were integrated by appending respondents and harmonising variable names. Sample sizes, respondent identifiers, survey years, response coding and preservation of original values were independently verified using Python.

An inconsistency was identified in WVS 2000. A comparison between F025 and the detailed denomination variable F025_WVS revealed that 188 respondents classified as non-religious were coded as Roman Catholic in the harmonised variable.

Their analytical belonging indicators were corrected while preserving the original data. The weighted belonging estimate for WVS 2000 consequently changed from 100% to 84.07%. This is a documented analytical correction rather than an officially confirmed WVS erratum.

## 4. Statistical analysis

Historical proportions were calculated using the original S017 survey weights. Respondent-level pooling was selected as the primary approach.

Sensitivity analyses examined alternative pooling strategies, unweighted estimates, the treatment of uncertain beliefs, alternative attendance thresholds and the effect of the WVS 2000 correction.

The analysis produced 75 estimates across 25 observed cohort-wave combinations and three religious dimensions.

## 5. Historical findings

| Dimension | 1981 | 2017–2018 | Change (percentage points) |
|---|---:|---:|---:|
| Believing | 91.95% | 68.01% | −23.94 |
| Belonging | 91.05% | 62.51% | −28.55 |
| Practice | 53.66% | 23.17% | −30.49 |

All three dimensions show substantial long-term decline. Younger birth cohorts generally exhibit lower religiosity, particularly in religious practice. Changes within birth cohorts are also observed, suggesting that generational replacement alone does not account for the overall decline.

## 6. Forecasting method

A separate logit-linear time trend was fitted for each dimension using weighted national proportions and calendar time.

For integrated waves containing surveys conducted in different years, an effective survey year was calculated using indicator-specific weight sums.

The model was estimated using ordinary least squares on logit-transformed proportions. Predictions were transformed back into percentages, ensuring that estimates remain between 0% and 100%.

Model-based 95% prediction intervals were calculated using the Student's t distribution.

## 7. Historical back-cast

The model was fitted using the first six integrated waves and evaluated against the excluded seventh wave (2017–2018).

| Dimension | Predicted | Actual | Absolute error |
|---|---:|---:|---:|
| Believing | 71.33% | 68.01% | 3.32 pp |
| Belonging | 71.50% | 62.51% | 9.00 pp |
| Practice | 16.32% | 23.17% | 6.85 pp |

The mean absolute error was 6.39 percentage points, compared with 8.45 percentage points for a no-change baseline.

The actual belonging and practice estimates fell outside their respective prediction intervals. The model captures the general historical direction but has limited predictive precision.

## 8. Forecast for 2036

| Dimension | Central forecast | Prediction range |
|---|---:|---:|
| Believing | 49.08% | 26.33–72.23% |
| Belonging | 47.29% | 32.00–63.10% |
| Practice | 9.55% | 4.91–17.77% |

The forecast suggests continued secularisation, with regular religious practice remaining considerably less prevalent than personal belief or religious affiliation.

## 9. Visualisations

The first three charts illustrate historical changes in believing, belonging and practice across birth cohorts. Each coloured line represents respondents born during a particular period, while the horizontal axis represents the year of the survey.

The fourth chart presents historical national estimates and the 2036 forecasts with prediction intervals. The fifth chart compares predicted and observed results for the latest survey wave.

![Historical cohort trends, forecast and back-cast](figures/religion_spain_charts.svg)

## 10. Repository structure and reproducibility

- `01_build_spain_ivs.py` — dataset integration and validation.
- `02_cohort_analysis.py` — data preparation, weighted historical estimates, cohort analysis and sensitivity checks.
- `03_forecast.py` — forecasting and historical back-cast.
- `ivs_spain_integration_audit.csv` — integration validation results.
- `cohort_results/` — aggregate statistical results and validation documentation.
- `figures/` — analytical visualisations.
- `MY_FORECAST.md` — original independent forecast.
- `SCENARIO.md` — scenario for a general reader.
- `AI_log.md` — documentation of AI assistance and independent verification.

Obtain the original Stata datasets:

- `ZA7503_v3-0-0.dta`
- `Trends_VS_1981_2022_Stata_v4_1.dta`

Store both files in a private local directory.

The original integration script requires Python 3.11 or later because of its checksum function. Install the necessary packages:

    python -m pip install pandas==2.2.3 numpy scipy

Run the analytical scripts:

    python 01_build_spain_ivs.py --data-dir "/path/to/raw_data"
    python 02_cohort_analysis.py --data-dir "/path/to/raw_data" --output-dir cohort_results
    python 03_forecast.py --results-dir cohort_results

The cohort analysis script reconstructs the analytical dataset directly from the original files. The forecasting script uses the resulting aggregate estimates.

The published SVG visualisations were constructed from the exported aggregate results.

## 11. Limitations

The forecast is based on seven historical waves, with the most recent Spanish observations collected in 2017–2018. Differences in survey procedures and missing responses may affect comparability.

The indicators capture specific dimensions of religion rather than religiosity in its entirety. Repeated cross-sectional surveys allow comparisons between birth cohorts over time but do not follow the same individuals or independently identify age, period and cohort effects.

The forecasting model extrapolates national trends rather than explicitly modelling demographic replacement. Generations born after 1999 are not represented in the observed Spanish analytical sample.

The back-cast is a retrospective holdout test rather than a fully blind prospective prediction. Prediction intervals are conditional on model assumptions and do not account for all possible future social, political or cultural changes.

A discrepancy between the WVS filename, internal version information and supplementary documentation was identified. Variable coding was therefore checked directly against the supplied datasets.

## 12. Data sources

EVS (2022). *EVS Trend File 1981–2017*. GESIS Data Archive, Cologne. ZA7503, Version 3.0.0. https://doi.org/10.4232/1.14021

World Values Survey Association. *World Values Survey Trend File 1981–2022*. Internal data version 4.0.0; supplied filename v4_1. https://doi.org/10.14281/18241.27

Integrated Values Surveys documentation:

https://www.gesis.org/en/european-values-study/data-and-documentation/integrated-values-surveys-ivs-1981-2022

https://www.worldvaluessurvey.org/WVSEVStrend.jsp

Original respondent-level datasets are not redistributed. Only aggregate analytical results are published in accordance with the data-use conditions.
