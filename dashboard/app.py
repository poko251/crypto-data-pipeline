import streamlit as st
import pandas as pd
import plotly.express as px
from sqlalchemy import create_engine
from pathlib import Path

#site settings
st.set_page_config(page_title="Crypto Dashboard", layout="wide")
st.title("📈 Crypto Market Dashboard")

#database connection
base_dir = Path(__file__).resolve().parent.parent
db_path = base_dir / "data" / "crypto_pipeline.db"

engine = create_engine(f"sqlite:///{db_path}")
df = pd.read_sql("SELECT * FROM market_data", engine)


# filters
all_coins = sorted(df["name"].unique())
selected_coins = st.multiselect("Choose crypto", all_coins, ["Bitcoin", "Ethereum"])

filtered_df = df[df["name"].isin(selected_coins)]

#data viewvs
st.subheader("Data table")
st.dataframe(filtered_df.sort_values(by="market_cap", ascending=False))

# chart1 : price
st.subheader("Price (USD)")
fig1 = px.bar(filtered_df, x="name", y="current_price", color="name", text_auto=".2s")
st.plotly_chart(fig1, use_container_width=True)

# chart2: price change
st.subheader("Price change in 24h")
fig2 = px.bar(filtered_df, x="name", y="price_change_percentage_24h_in_currency", color="name")
st.plotly_chart(fig2, use_container_width=True)

#chart3: volume vs capitalization
st.subheader("volume vs capitalization")
fig3 = px.scatter(
    filtered_df,
    x="market_cap",
    y="total_volume",
    size="current_price",
    color="name",
    log_x=True,
    log_y=True,
    hover_name="name"
)
st.plotly_chart(fig3, use_container_width=True)


st.markdown("Data: CoinGecko API • Author: poko251")
