# Macroeconomic Credit Risk Forecasting Model

## Overview

This project builds a macroeconomic-driven credit risk forecasting model using U.S. economic indicators from the Federal Reserve (FRED API).

The goal is to estimate periods of elevated systemic credit risk based on macroeconomic stress signals such as unemployment, interest rates, and credit spreads.

This project demonstrates:

- API data ingestion
- Feature engineering on time-series macro data
- Logistic regression modeling
- Risk probability estimation
- Model evaluation using ROC-AUC and classification metrics
- Visualization of predicted risk over time



## Business Problem

Financial institutions must anticipate periods of elevated credit risk in order to:

- Adjust lending standards
- Increase capital buffers
- Reduce exposure to high-risk borrowers
- Strengthen portfolio stress testing

Macroeconomic conditions are leading indicators of systemic credit stress. This project translates macro signals into a predictive risk probability model.



## Data Sources

Data is pulled from the Federal Reserve (FRED API):

- **UNRATE** – Unemployment Rate  
- **FEDFUNDS** – Federal Funds Rate  
- **BAA10Y** – BAA Corporate Bond Spread  

These variables are commonly associated with economic downturns and credit stress.



## Methodology

### 1. Data Collection
- Pulled time-series macroeconomic data via FRED API
- Merged into unified dataset
- Removed missing values

### 2. Feature Engineering
- Lagged macro variables
- Rolling averages
- Binary stress indicator based on credit spread threshold

### 3. Modeling
- Logistic Regression classifier
- Predict probability of high credit risk

### 4. Evaluation
- Classification Report
- ROC-AUC Score
- Probability visualization over time



## Model Performance

- Accuracy: ~97%
- ROC-AUC: ~0.99
- High precision and recall across classes

The model effectively distinguishes between normal and elevated credit risk environments.


## Key Insights

- Rising unemployment strongly increases predicted credit stress probability.
- Elevated credit spreads are highly predictive of systemic risk.
- Monetary tightening (higher Fed Funds Rate) interacts with spreads to amplify risk.


