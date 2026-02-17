import os
from dotenv import load_dotenv
from fredapi import Fred
import pandas as pd

load_dotenv()

api_key = os.getenv("FRED_API_KEY")
fred = Fred(api_key=api_key)

def pull_macro_data():
    unemployment = fred.get_series("UNRATE")
    fed_funds = fred.get_series("FEDFUNDS")
    credit_spread = fred.get_series("BAA10Y")

    df = pd.concat(
        [unemployment, fed_funds, credit_spread],
        axis=1
    )

    df.columns = [
        "Unemployment_Rate",
        "Fed_Funds_Rate",
        "Credit_Spread"
    ]

    df = df.dropna()
    return df

if __name__ == "__main__":
    data = pull_macro_data()
    print(data.tail())
