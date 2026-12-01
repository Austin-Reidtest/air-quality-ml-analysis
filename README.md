# air-quality-ml-analysis
# Air Quality Regression and Classification Models

## Purpose of the Program
This project consumes the cleaned UCI Air Quality dataset (`AirQualityUCI_Clean.csv`, containing 9,357 hourly environmental records) to evaluate how reliably low-cost metal-oxide sensor arrays, meteorological measurements, and time-of-day features can estimate urban air pollution without expensive reference chemical analyzers.

Specifically, the program performs two predictive modeling tasks:
1. **Regression:** Predicts continuous ground-truth carbon monoxide concentration (`CO(GT)` in mg/m³) using **Linear Regression** and a **Random Forest Regressor**.
2. **Classification:** Categorizes hourly air quality severity into three balanced tiers—**Low** (`< 1.3 mg/m³`), **Moderate** (`1.3–2.4 mg/m³`), and **High** (`> 2.4 mg/m³`)—using **Logistic Regression** and a **Random Forest Classifier**.

## Required Software Libraries and Dependencies
- **Python 3.10+**
- `pandas` — Data loading, datetime parsing, and feature aggregation
- `numpy` — Numerical operations and error calculations
- `scikit-learn` — Preprocessing (`StandardScaler`), pipelines, train-test splitting, regression/classification models, and evaluation metrics
- `matplotlib` & `seaborn` — Exploratory data visualizations, correlation heatmaps, parity plots, and confusion matrices

Install all dependencies locally via:
```bash
pip install -r requirements.txt


## Data Source & Attribution
This project uses a cleaned version of the **Air Quality** dataset from the UCI Machine Learning Repository, licensed under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/):
- De Vito, S., Massera, E., Piga, M., Martinotto, L., & Di Francia, G. (2008). *On field calibration of an electronic nose for benzene estimation in an urban pollution monitoring scenario*. Sensors and Actuators B: Chemical, 129(2), 750–757. [https://doi.org/10.24432/C59K5F](https://doi.org/10.24432/C59K5F)
