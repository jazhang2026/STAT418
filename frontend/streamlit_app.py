import streamlit as st
import requests
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import cartopy.crs as ccrs
import cartopy.feature as cfeature
import os

API_URL = os.getenv("API_URL", "http://localhost:8000/predict")

st.set_page_config(page_title="Northern Gannet Range Predictor", layout="wide")
st.title("🐦 Northern Gannet Predicted Range")

col1, col2 = st.columns([1, 4])

with col1:
    month = st.slider("Month", min_value=1, max_value=12, value=7)
    month_names = ["Jan","Feb","Mar","Apr","May","Jun",
                   "Jul","Aug","Sep","Oct","Nov","Dec"]
    st.caption(f"Month: {month_names[month-1]}")

    compare_mode = st.toggle("Compare two years")

    if compare_mode:
        year_a = st.slider("Year A", 1980, 2030, 1990)
        year_b = st.slider("Year B", 1980, 2030, 2035)
        label_a = st.text_input("Label A", "Historical")
        label_b = st.text_input("Label B", "Projected")
    else:
        year = st.slider("Year", 1980, 2030, 2024)

@st.cache_data
def fetch_predictions(year: int, month: int):
    resp = requests.post(API_URL, json={"year": year, "month": month})
    resp.raise_for_status()
    return resp.json()

def plot_on_ax(ax, data, title):
    ax.add_feature(cfeature.LAND, facecolor="lightgray", zorder=0)
    ax.add_feature(cfeature.OCEAN, facecolor="aliceblue", zorder=0)
    ax.add_feature(cfeature.COASTLINE, linewidth=0.5, zorder=2)
    ax.add_feature(cfeature.BORDERS, linewidth=0.3, linestyle=":", zorder=2)
    ax.set_extent([-30, 30, 45, 75], crs=ccrs.PlateCarree())

    score_grid = np.array(data["score_grid"])
    lat_range  = np.array(data["lat_range"])
    lon_range  = np.array(data["lon_range"])

    mesh = ax.pcolormesh(
        lon_range, lat_range, score_grid,
        cmap="YlOrRd",
        alpha=0.6,
        vmin=0, vmax=1,
        transform=ccrs.PlateCarree(),
        zorder=1,
        shading="auto",
    )
    plt.colorbar(mesh, ax=ax, label="Predicted Occurrence Probability", shrink=0.7)
    ax.set_title(title)

with col2:
    try:
        if compare_mode:
            data_a = fetch_predictions(year_a, month)
            data_b = fetch_predictions(year_b, month)

            fig, axes = plt.subplots(
                1, 2, figsize=(16, 6),
                subplot_kw={"projection": ccrs.PlateCarree()}
            )
            plot_on_ax(axes[0], data_a, f"{year_a} ({label_a}) — {month_names[month-1]}")
            plot_on_ax(axes[1], data_b, f"{year_b} ({label_b}) — {month_names[month-1]}")

        else:
            data = fetch_predictions(year, month)

            fig, ax = plt.subplots(
                figsize=(14, 7),
                subplot_kw={"projection": ccrs.PlateCarree()}
            )
            plot_on_ax(ax, data, f"{year} — {month_names[month-1]}")

        plt.tight_layout()
        st.pyplot(fig)
        plt.close(fig)

    except requests.exceptions.ConnectionError:
        st.error("Cannot reach API at `localhost:8000`. Is FastAPI running?")