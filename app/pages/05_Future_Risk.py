from pathlib import Path

import streamlit as st

ROOT = Path(__file__).resolve().parents[2]
prediction_dir = ROOT / "data" / "processed" / "predictions"

st.title("Future Risk")
files = sorted(prediction_dir.glob("*.tif")) if prediction_dir.exists() else []
if files:
    st.write([str(p.relative_to(ROOT)) for p in files])
else:
    st.info("No future risk probability maps found yet.")
