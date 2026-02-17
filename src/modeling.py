import pandas as pd
import matplotlib.pyplot as plt
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import classification_report, roc_auc_score
from sklearn.model_selection import train_test_split
from data_pull import pull_macro_data

# Pull macro data
df = pull_macro_data()

# Create target variable (Credit Risk Proxy)
df["High_Risk"] = (df["Credit_Spread"] > df["Credit_Spread"].median()).astype(int)

# Create lag features (economic realism)
df["Unemployment_Lag1"] = df["Unemployment_Rate"].shift(1)
df["FedFunds_Lag1"] = df["Fed_Funds_Rate"].shift(1)
df["Spread_Lag1"] = df["Credit_Spread"].shift(1)

df = df.dropna()

# Features
X = df[[
    "Unemployment_Rate",
    "Fed_Funds_Rate",
    "Unemployment_Lag1",
    "FedFunds_Lag1",
    "Spread_Lag1"
]]

y = df["High_Risk"]

# Train-test split
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, shuffle=False
)

# Train model
model = LogisticRegression(max_iter=1000)
model.fit(X_train, y_train)

# Predictions
y_pred = model.predict(X_test)
y_proba = model.predict_proba(X_test)[:, 1]

# Evaluation
print("\nClassification Report:\n")
print(classification_report(y_test, y_pred))

roc = roc_auc_score(y_test, y_proba)
print("ROC-AUC:", roc)

# Plot predicted probabilities
plt.figure(figsize=(10,5))
plt.scatter(
    X_test.index,
    y_proba,
)
plt.title("Predicted Credit Risk Probability Over Time")
plt.xlabel("Time")
plt.ylabel("Probability of High Credit Risk")
plt.show()
