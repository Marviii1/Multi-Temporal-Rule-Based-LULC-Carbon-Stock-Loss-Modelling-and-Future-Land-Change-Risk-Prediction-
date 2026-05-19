from pathlib import Path

import streamlit as st

ROOT = Path(__file__).resolve().parents[2]
priority_dir = ROOT / "data" / "processed" / "priority_zones"

st.title("Priority Zones")
files = sorted(priority_dir.glob("*")) if priority_dir.exists() else []
if files:
    st.write([str(p.relative_to(ROOT)) for p in files if p.is_file()])
else:
    st.info("No priority zone outputs found yet.")
