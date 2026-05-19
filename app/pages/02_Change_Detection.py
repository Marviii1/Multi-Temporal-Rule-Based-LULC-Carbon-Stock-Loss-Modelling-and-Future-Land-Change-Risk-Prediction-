from pathlib import Path

import pandas as pd
import streamlit as st

ROOT = Path(__file__).resolve().parents[2]
table_dir = ROOT / "data" / "processed" / "transition_matrices"

st.title("Change Detection")
tables = sorted(table_dir.glob("*.csv")) if table_dir.exists() else []
if tables:
    table = st.selectbox("Transition matrix", tables, format_func=lambda p: p.name)
    df = pd.read_csv(table)
    st.dataframe(df, use_container_width=True)
    st.download_button("Download CSV", df.to_csv(index=False), file_name=table.name)
else:
    st.info("No transition matrices found yet.")
