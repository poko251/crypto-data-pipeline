from datetime import datetime

def transform_data(df):
    """
    chooses columns and adds timestamp
    """

    df = df[[
        "id", "symbol", "name",
        "current_price", "market_cap", "total_volume",
        "price_change_percentage_1h_in_currency",
        "price_change_percentage_24h_in_currency",
        "price_change_percentage_7d_in_currency"
    ]]


    df["timestamp"] = datetime.now()

    return df
