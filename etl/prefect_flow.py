from prefect import flow, task
from extract import extract_data
from transform import transform_data
from load import load_data

@task
def extract_task():
    df = extract_data()
    return df

@task
def transform_task(df):
    df_clean = transform_data(df)
    return df_clean

@task
def load_task(df):
    load_data(df)

@flow(name="Crypto ETL Pipeline")
def crypto_pipeline_flow():
    df = extract_task()
    df_clean = transform_task(df)
    load_task(df_clean)

if __name__ == "__main__":
    crypto_pipeline_flow()
