from pathlib import Path

import pandas as pd
import streamlit as st

ROOT = Path(__file__).resolve().parents[2]
carbon_dir = ROOT / "data" / "processed" / "carbon"

st.title("Carbon Accounting")
tables = sorted(carbon_dir.glob("*.csv")) if carbon_dir.exists() else []
if tables:
    table = st.selectbox("Carbon table", tables, format_func=lambda p: p.name)
    df = pd.read_csv(table)
    st.dataframe(df, use_container_width=True)
    st.download_button("Download CSV", df.to_csv(index=False), file_name=table.name)
else:
    st.info("No carbon accounting outputs found yet.")
