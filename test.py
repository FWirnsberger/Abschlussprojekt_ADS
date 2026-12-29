from dataclasses import asdict
from pathlib import Path

import streamlit as st

from database.loader import load_master_data
from logic.models import Config, Order, Product, RawBatch, Station

DB_PATH = Path(__file__).parent / "data" / "team_7574_small.json"

SECTIONS = (
    ("Products", "products", Product),
    ("Config", "config", Config),
    ("Orders", "orders", Order),
    ("Raw Batches", "raw_batches", RawBatch),
    ("Stations", "stations", Station),
)

st.title("Database Viewer")

data = load_master_data(str(DB_PATH))

for title, table, model in SECTIONS:
    st.subheader(title)
    st.dataframe([asdict(model(**row)) for row in data[table]], hide_index=True)