import os
from dotenv import load_dotenv
from fredapi import Fred
import pandas as pd


def get_fred_connection():
    load_dotenv()
    api_key = os.getenv("FRED_API_KEY")

    if api_key is None:
        raise ValueError("FRED_API_KEY not found. Please check your .env file.")

    return Fred(api_key=api_key)


def pull_macro_data(start_date="1990-01-01"):
    fred = get_fred_connection()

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
    df = df[df.index >= start_date]
    df = df.sort_index()

    return df


if __name__ == "__main__":
    data = pull_macro_data()
    print(data.tail())
