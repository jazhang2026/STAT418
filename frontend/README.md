# Frontend — Streamlit App

Interactive map interface for exploring predicted Northern Gannet range.

## Features
- Year slider (1970–2030)
- Month slider with named months
- Compare mode: side-by-side two-year view
- Cartopy map with probability heatmap overlay
- Cached API calls via st.cache_data

## Run Locally
```bash
streamlit run streamlit_app.py
```
Requires `API_URL` environment variable pointing to the FastAPI service.