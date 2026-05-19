from pathlib import Path

import streamlit as st

ROOT = Path(__file__).resolve().parents[2]
lulc_dir = ROOT / "data" / "processed" / "lulc"

st.title("LULC Explorer")
files = sorted(lulc_dir.glob("*.tif")) if lulc_dir.exists() else []
if files:
    st.write([str(p.relative_to(ROOT)) for p in files])
else:
    st.info("No LULC rasters found yet.")
