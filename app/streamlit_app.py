"""Streamlit dashboard skeleton."""

from __future__ import annotations

from pathlib import Path
import sys

import pandas as pd
import streamlit as st
import yaml

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))


def load_config(path: Path) -> dict:
    if not path.exists():
        return {}
    return yaml.safe_load(path.read_text(encoding="utf-8")) or {}


def list_outputs(folder: Path) -> list[Path]:
    if not folder.exists():
        return []
    return sorted([p for p in folder.rglob("*") if p.is_file()])


st.set_page_config(page_title="LandChange Carbon Intelligence", layout="wide")
st.title("LandChange Carbon Intelligence")

config = load_config(ROOT / "config" / "project_config.yml")
study_area = load_config(ROOT / "config" / "study_area.yml")

st.subheader("Project Overview")
st.write(config.get("project", {}).get("title", "Project configuration not found."))
st.write(f"Study area: {study_area.get('study_area_name', 'Not configured')}")
st.write(f"Selected epochs: {config.get('epochs', {}).get('selected_years', [])}")

outputs = list_outputs(ROOT / "outputs")
st.subheader("Available Outputs")
if outputs:
    selected = st.selectbox("Output file", outputs, format_func=lambda p: str(p.relative_to(ROOT)))
    st.write(selected)
    if selected.suffix.lower() == ".csv":
        df = pd.read_csv(selected)
        st.dataframe(df, use_container_width=True)
        st.download_button("Download CSV", df.to_csv(index=False), file_name=selected.name)
else:
    st.info("No outputs are available yet. Run the CLI scripts after adding datasets.")

st.subheader("Expected Products")
st.write("- LULC maps by epoch")
st.write("- Change maps and transition matrices")
st.write("- Carbon stock and loss accounts")
st.write("- Hotspot and driver analysis outputs")
st.write("- Future risk and scenario maps")
st.write("- REDD+, reforestation, and land-use control priority zones")
