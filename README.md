# Northern Gannet Range Prediction

An interactive species distribution modelling app that predicts Northern Gannet 
(*Morus bassanus*) habitat range across the North Atlantic by year and month.

## Live App
- **Streamlit App**: https://gannet-app-472381907479.us-central1.run.app/
- **FastAPI Docs**: https://gannet-api-472381907479.us-central1.run.app/docs

## Project Structure
| Directory | Description |
|-----------|-------------|
| `backend/` | FastAPI model serving API |
| `frontend/` | Streamlit web application |
| `notebooks/` | EDA and model development |
| `writeup/` | Full methodology and results writeup |
| `presentation/` | Project presentation slides |

## Quick Start (Local)
```bash
podman-compose up --build
# Streamlit: http://localhost:8501
# API: http://localhost:8000/docs
```

## Tech Stack
- **Data**: GBIF API (305,581 occurrence records)
- **Model**: XGBoost Regressor
- **API**: FastAPI + Uvicorn
- **Frontend**: Streamlit + Cartopy
- **Containerisation**: Docker/Podman
- **Deployment**: Google Cloud Run

## AI Assistant Usage
- Used Github Copilot in VSCode, Claude in browser
- Most helpful with visualizations and working with data, gave boilerplate code for modelling
- Had to change data collection code and API calls a lot, but helpful with pointing out data sources
