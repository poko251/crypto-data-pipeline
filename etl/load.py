from sqlalchemy import create_engine

def load_data(df, db_path="../data/crypto_pipeline.db"):
    """
    saves data to sqlite in table 'marekt data'
    """
    engine = create_engine(f"sqlite:///{db_path}")


    df.to_sql("market_data", con=engine, if_exists="append", index=False)

    print(f"saves {len(df)} records in database.")
