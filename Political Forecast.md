# **Political context and the forecast of religiosity in Spain**

## **Supplementary exploratory experiment**

### **1\. Research motivation**

My initial forecast anticipated increasing religiosity in Spain due to the growing political influence of right-wing parties. However, the main EVS/WVS analysis predicted a decline in believing, belonging and practice by 2036\.

The purpose of this experiment was to investigate whether recent political developments could influence these trajectories and whether there were sufficient grounds to reconsider the original forecast.

### **2\. Political context and academic evidence**

In the Spanish parliamentary election of 29 November 2026, Partido Popular (PP) and Vox obtained a combined 184 out of 350 parliamentary seats according to provisional results. Their combined parliamentary representation increased compared with the 2023 election, although PP individually lost seats.

The increasing political visibility of Christianity, its association with national identity and potential changes in educational policies could influence religious socialisation, particularly among younger generations.

Ruiz Andrés (2022) examines how Christianity can acquire renewed political significance as a cultural identity despite continuing secularisation. This suggests that political developments could influence religious belonging without necessarily increasing personal belief or religious practice.

Furthermore, research published by Funcas (2026) identifies changing patterns of religious identification among young Spaniards, although the evidence does not establish a general religious revival.

However, the relationship between political preferences and religiosity may operate in both directions. Cordero (2014) demonstrates how Spanish political parties can mobilise existing religious divisions during electoral competition. Increasing support for conservative parties therefore does not necessarily mean that political developments are making people more religious.

### **3\. Data sources**

The numerical experiment uses the same weighted historical estimates as the main forecast:

* European Values Study Trend File 1981–2017.  
* World Values Survey Trend File 1981–2022.  
* Seven integrated Spanish survey waves between 1981 and 2017–2018.  
* `cohort_results/forecast_inputs.csv`.  
* `cohort_results/forecast_results.csv`.

Election results and academic research were used to contextualise the experiment, not as numerical explanatory variables.

Additional datasets were investigated for a possible empirical extension:

| Dataset | Potential contribution |
| ----- | ----- |
| EVS/WVS | Ideological self-placement (E033) alongside the three original religious indicators |
| CIS | Recent political preferences, religious identification and attendance |
| European Social Survey | Political ideology, religious affiliation and practice |
| ISSP Religion | Detailed religious beliefs and religious socialisation |
| Official election results | National and regional political context |
| Spanish Political Attitudes Panel (POLAT) | Potential longitudinal investigation of political and religious change |

These additional datasets were not incorporated into the numerical model. Their variable coverage, measurement compatibility and availability of repeated religious outcomes require further verification.

### **4\. Methodology**

The experiment retains the original logit-linear regression estimated separately for each religious dimension.

The historical coefficients were calculated from seven weighted national estimates:

| Dimension | Historical annual log-odds coefficient |
| ----- | ----- |
| Believing | −0.046285 |
| Belonging | −0.044646 |
| Practice | −0.042392 |

The original model's predicted values for 2026 were used as starting points. These are extrapolated estimates rather than observed survey results.

The historical trend coefficient was adjusted after 2026 according to the following formula:

`logit(p_t) = logit(p_2026) + beta * (1 - adjustment) * (t - 2026)`

Four scenarios were constructed:

| Scenario | Believing adjustment | Belonging adjustment | Practice adjustment |
| ----- | ----- | ----- | ----- |
| Historical trend | 0% | 0% | 0% |
| Political-context scenario | 25% | 50% | 25% |
| Stabilisation | 100% | 100% | 100% |
| Religious revival | 150% | 150% | 150% |

The political-context scenario assumes a reduction in the historical rate of secularisation. Belonging receives a stronger adjustment because religious identification may respond more readily to cultural and political developments than personal belief or regular religious practice.

The stabilisation scenario assumes that the historical decline stops after 2026\. The religious revival scenario assumes that the historical trend reverses at half its previous magnitude.

All adjustment parameters are illustrative assumptions proposed by AI for sensitivity analysis rather than empirically estimated political effects.

### **5\. Results**

| Dimension | Original forecast | Political-context scenario | Stabilisation | Religious revival |
| ----- | ----- | ----- | ----- | ----- |
| Believing | 49.08% | 51.98% | 60.50% | 65.87% |
| Belonging | 47.29% | 52.87% | 58.37% | 63.67% |
| Practice | 9.55% | 10.51% | 13.90% | 16.63% |

Compared with the original 2036 forecast, the political-context scenario produces the following differences, calculated before rounding:

* Believing: \+2.89 percentage points.  
* Belonging: \+5.57 percentage points.  
* Practice: \+0.96 percentage points.

The original 95% model-based prediction intervals remain unchanged:

| Dimension | Original prediction interval |
| ----- | ----- |
| Believing | 26.33–72.23% |
| Belonging | 32.00–63.10% |
| Practice | 4.91–17.77% |

The alternative scenario estimates are conditional point estimates, not statistical prediction intervals.

### **6\. Interpretation**

Under the political-context scenario, religiosity continues to decline, although more slowly than predicted by the original model.

The greatest difference occurs in belonging. Religious affiliation becomes slightly more prevalent than belief in God, illustrating how religion could acquire greater significance as a cultural identity without an equivalent increase in personal religious convictions.

Religious practice remains considerably less prevalent than believing or belonging under all four scenarios.

Generational differences could be important, particularly if political developments affect younger people through education, religious socialisation or cultural identity. However, this experiment does not estimate separate political effects for different generations.

The religious revival scenario is closer to my initial expectations. Nevertheless, there is insufficient empirical evidence to establish that such a reversal will occur.

### **7\. Methodological limitations**

* The political adjustments are hypothetical rather than empirically estimated.  
* The model does not establish a causal relationship between political preferences and religiosity.  
* Reverse causality is possible: existing religious convictions may influence political preferences.  
* The original Spanish survey observations end in 2017–2018.  
* The predicted 2026 starting values are not contemporary observations.  
* Future political conditions, government composition and implemented policies are unknown.  
* The alternative scenarios cannot be independently back-tested as political effects.  
* The model does not explicitly account for demographic or generational replacement.

A more statistically justified extension would require estimating associations between ideological self-placement and religious outcomes using respondent-level data.

A political composition model could subsequently examine how changes in the distribution of political preferences influence national religiosity. Recent CIS and ESS observations could provide external validation, subject to differences in measurement.

Such a model would require historical back-testing and comparison with the predictive accuracy of the original time-trend model.

### **8\. My involvement and reflection**

I formulated the initial hypothesis about the possible influence of political developments on religiosity. After obtaining the main statistical results, I requested an additional investigation into Spanish election results, political parties' positions and academic evidence concerning the relationship between politics and religion.

I asked AI to consider evidence both supporting and contradicting my expectations, distinguish potential mechanisms from documented findings, and investigate available datasets and statistical methodologies, including reverse causality.

The numerical scenario adjustments were proposed by AI as illustrative assumptions. I requested that this experiment be documented separately from the main forecast.

**Personal reflection:**

I understand that the political impact on religiosity is difficult to predict, especially because the government and political landscape may change considerably before 2036\. Nevertheless, this assumption was part of my original expectations, and I did not want to disregard it simply because the data-based forecast showed a different trend. I thought it would be interesting to at least try to investigate this relationship and explore whether and how political factors could be incorporated into the forecast.

### **9\. Conclusion**

The experiment demonstrates how different assumptions about future secularisation could influence numerical forecasts for Spain. However, it does not establish that political developments will produce these changes.

The original EVS/WVS forecast therefore remains the primary result of the assignment. The politically adjusted forecast is presented exclusively as supplementary exploratory analysis.

### **10\. Sources**

* EVS (2022). *EVS Trend File 1981–2017*. Version 3.0.0. [https\://doi.org/10.4232/1.14021](https://doi.org/10.4232/1.14021)  
* World Values Survey Association. *World Values Survey Trend File 1981–2022*. [https\://doi.org/10.14281/18241.27](https://doi.org/10.14281/18241.27)  
* Ruiz Andrés, R. (2022). Historical Sociology and Secularisation: The Political Use of ‘Culturalised Religion’ by the Radical Right in Spain. *Journal of Historical Sociology, 35*(2), 250–263. [https\://doi.org/10.1111/johs.12369](https://doi.org/10.1111/johs.12369)  
* Cordero García, G. (2014). La activación del voto religioso en España (1979–2011). *Revista Española de Investigaciones Sociológicas*, 147, 3–20. [https\://doi.org/10.5477/cis/reis.147.3](https://doi.org/10.5477/cis/reis.147.3)  
* Funcas (2026). ¿Son los jóvenes españoles de hoy más religiosos? Del “giro católico” a la juventud postsecular. *Panorama Social*, 44\. [https\://www\.funcas.es/articulos/son-los-jovenes-espanoles-de-hoy-mas-religiosos-del-giro-catolico-a-la-juventud-postsecular/](https://www.funcas.es/articulos/son-los-jovenes-espanoles-de-hoy-mas-religiosos-del-giro-catolico-a-la-juventud-postsecular/)  
* LSE European Politics (1 December 2026). What happened in Spain's 2026 general election? [https\://blogs.lse.ac.uk/europpblog/2026/12/01/what-happened-in-spains-2026-general-election/](https://blogs.lse.ac.uk/europpblog/2026/12/01/what-happened-in-spains-2026-general-election/)  
* Spanish Ministry of the Interior. [https\://infoelectoral.interior.gob.es/](https://infoelectoral.interior.gob.es/)  
* Centro de Investigaciones Sociológicas. [https\://www\.cis.es/](https://www.cis.es/)  
* European Social Survey. [https\://ess.sikt.no/](https://ess.sikt.no/)  
* ISSP Religion cumulative dataset. [https\://doi.org/10.4232/1.14482](https://doi.org/10.4232/1.14482)  
* Spanish Political Attitudes Panel (POLAT). [https\://doi.org/10.34810/data1486](https://doi.org/10.34810/data1486)

### **Appendix: complete reproducible code**

The following Python code reconstructs the original regression, verifies agreement with the main forecast, calculates the four scenarios and exports the results and graphs.

Required packages: pandas, numpy and matplotlib.

The code can be extracted from this document and executed from the repository's main directory. It does not modify the original analytical results. The complete Python implementation was not executed in the AI environment before delivery; its numerical calculations were independently reproduced.

```
from pathlib import Path
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

DATA = Path("cohort_results")
OUT = Path("political_experiment")
OUT.mkdir(exist_ok=True)

history = pd.read_csv(DATA / "forecast_inputs.csv")
original = pd.read_csv(DATA / "forecast_results.csv")

INDICATORS = ["believing", "belonging", "practice"]

# Illustrative assumptions, not estimated political effects.
ADJUSTMENTS = {
    "Historical trend": [0.00, 0.00, 0.00],
    "Political-context scenario": [0.25, 0.50, 0.25],
    "Stabilisation": [1.00, 1.00, 1.00],
    "Religious revival": [1.50, 1.50, 1.50],
}

START = 2026
END = 2036
YEARS = np.arange(START, END + 1)

def logit(p):
    return np.log(p / (1 - p))

def expit(z):
    return 1 / (1 + np.exp(-z))

def fit_baseline(data):
    x = data["year"].to_numpy(dtype=float) - 2000
    p = data["weighted_pct"].to_numpy(dtype=float) / 100

    assert len(data) == 7
    assert np.all((p > 0) & (p < 1))

    X = np.column_stack((np.ones(len(x)), x))
    intercept, slope = np.linalg.lstsq(
        X, logit(p), rcond=None
    )[0]

    return intercept, slope

records = []
coefficients = []

for i, indicator in enumerate(INDICATORS):

    data = history[
        history["indicator"] == indicator
    ].sort_values("year")

    intercept, slope = fit_baseline(data)

    anchor_logit = intercept + slope * (START - 2000)
    anchor_pct = 100 * expit(anchor_logit)

    coefficients.append({
        "indicator": indicator,
        "intercept": intercept,
        "historical_slope": slope,
        "model_estimate_2026": anchor_pct
    })

    # Verify agreement with the original 2036 forecast.
    baseline = 100 * expit(
        intercept + slope * (END - 2000)
    )

    reference = original[
        (original["indicator"] == indicator)
        & (original["task"] == "forecast")
    ]["predicted_pct"].iloc[0]

    assert np.isclose(
        baseline, reference, atol=1e-8, rtol=0
    )

    # Calculate alternative trajectories.
    for scenario, adjustments in ADJUSTMENTS.items():

        adjustment = adjustments[i]
        adjusted_slope = slope * (1 - adjustment)

        for year in YEARS:

            z = anchor_logit + adjusted_slope * (
                year - START
            )

            prediction = 100 * expit(z)

            records.append({
                "indicator": indicator,
                "scenario": scenario,
                "year": year,
                "adjustment": adjustment,
                "predicted_pct": prediction
            })

results = pd.DataFrame(records)
coefficients = pd.DataFrame(coefficients)

# Validation
assert len(results) == 3 * 4 * len(YEARS)
assert results["predicted_pct"].between(0, 100).all()

for indicator in INDICATORS:
    starting_values = results.loc[
        (results["indicator"] == indicator)
        & (results["year"] == START),
        "predicted_pct"
    ]
    assert np.allclose(
        starting_values, starting_values.iloc[0]
    )

# Export numerical results.
results.to_csv(
    OUT / "scenario_trajectories.csv", index=False
)

coefficients.to_csv(
    OUT / "model_coefficients.csv", index=False
)

summary = results[
    results["year"] == END
].pivot(
    index="indicator",
    columns="scenario",
    values="predicted_pct"
)

summary = summary.reindex(
    index=INDICATORS,
    columns=list(ADJUSTMENTS)
)

summary["political_difference_pp"] = (
    summary["Political-context scenario"]
    - summary["Historical trend"]
)

summary.to_csv(OUT / "scenario_comparison_2036.csv")

print(coefficients.round(6).to_string(index=False))
print(summary.round(2).to_string())

# Generate graphs.
definitions = {
    "believing": "Belief in God",
    "belonging": "Religious affiliation",
    "practice": "Attendance at least monthly"
}

styles = ["-", "-", "--", ":"]

fig, axes = plt.subplots(3, 1, figsize=(10, 15))

for ax, indicator in zip(axes, INDICATORS):

    for j, scenario in enumerate(ADJUSTMENTS):

        d = results[
            (results["indicator"] == indicator)
            & (results["scenario"] == scenario)
        ]

        ax.plot(
            d["year"],
            d["predicted_pct"],
            linestyle=styles[j],
            linewidth=2,
            label=scenario
        )

    ax.set_title(
        definitions[indicator] + " in Spain, 2026–2036"
    )
    ax.set_xlabel("Year")
    ax.set_ylabel("Predicted share of adults (%)")
    ax.set_xticks(np.arange(2026, 2037, 2))

    # A smaller scale makes changes in practice visible.
    ax.set_ylim(
        0, 20 if indicator == "practice" else 80
    )

    ax.grid(alpha=0.2)
    ax.legend()

fig.suptitle("Alternative scenarios of religiosity in Spain")
fig.text(
    0.5, 0.01,
    "Conditional sensitivity analysis; "
    "political effects are not empirically estimated.",
    ha="center",
    fontsize=10
)

fig.tight_layout(rect=(0, 0.03, 1, 0.97))
fig.savefig(OUT / "alternative_political_forecast.svg")
plt.close(fig)

print("Validation passed.")
print("Original forecast reproduced successfully.")
print("Supplementary results saved in:", OUT)
```

