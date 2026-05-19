from pathlib import Path

import streamlit as st

ROOT = Path(__file__).resolve().parents[2]
hotspot_dir = ROOT / "data" / "processed" / "hotspots"

st.title("Hotspot Analysis")
files = sorted(hotspot_dir.glob("*")) if hotspot_dir.exists() else []
if files:
    st.write([str(p.relative_to(ROOT)) for p in files if p.is_file()])
else:
    st.info("No hotspot outputs found yet.")
