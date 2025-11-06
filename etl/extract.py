import requests
import pandas as pd

def extract_data(vs_currency="usd", per_page=100, page=1):
    """downloads crypto data from coingecko
    returnts dataframe with raw data"""
    url = "https://api.coingecko.com/api/v3/coins/markets"
    params = {
        "vs_currency": vs_currency,
        "order": "market_cap_desc",
        "per_page": per_page,
        "page": page,
        "sparkline": False,
        "price_change_percentage": "1h,24h,7d"
    }
    response = requests.get(url, params=params)
    response.raise_for_status() 
    data = response.json()

    df = pd.DataFrame(data)
    print(f"downloaded {len(df)} records")

    return df

if __name__ == "__main__":
    df = extract_data()
    print(df.head())