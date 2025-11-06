# Crypto Data Pipeline

This project was created to learn and practice the basics of Prefect orchestration, ETL automation, and Streamlit dashboard development.

Project for collecting, transforming, and visualizing cryptocurrency market data using the CoinGecko API.



## Features
- Automated ETL pipeline (Extract, Transform, Load) with Prefect  
- SQLite database for data storage  
- Streamlit dashboard with Plotly visualizations  
- Optional scheduling via Prefect  

## Structure
```
crypto_pipeline/
│
├── etl/
│   ├── extract.py
│   ├── transform.py
│   ├── load.py
│   └── prefect_flow.py
│
├── dashboard/
│   └── app.py
│
├── data/
│   └── crypto_pipeline.db
│
├── requirements.txt
├── README.md
└── .gitignore
```

## Running the ETL
Run the automated ETL pipeline using Prefect:
```bash
cd etl
python prefect_flow.py
```

## Running the Dashboard
Launch the Streamlit dashboard to explore the data:
```bash
cd dashboard
streamlit run app.py
```

## Technology Stack
- Python  
- Pandas  
- SQLAlchemy  
- Prefect  
- Streamlit  
- Plotly  
- SQLite
