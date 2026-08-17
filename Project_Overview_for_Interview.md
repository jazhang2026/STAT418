# Northern Gannet Range Prediction

> **Live App**: https://gannet-app-472381907479.us-central1.run.app/
> **API Docs**: https://gannet-api-472381907479.us-central1.run.app/docs
> **GitHub**: STAT418/

---

## What This Project Does

Predicts where Northern Gannets (large North Atlantic seabirds) will be found
in any given month and year — from 1970 through 2035. As ocean temperatures rise,
seabird ranges are shifting north. This tool visualizes that shift on an
interactive map.

**In plain terms**: Think of it as a weather forecast, but for wildlife
distribution instead of temperature.

---

## How It Works (The Simple Version)

```
Historical Data (300K+ bird sightings)
    → Machine Learning Model (XGBoost)
        → Prediction API (FastAPI)
            → Interactive Map (Streamlit)
```

1. **300,000+ real bird observations** collected from a global biodiversity
   database (GBIF) spanning 45 years
2. An **XGBoost machine learning model** learns patterns in where birds appear
   based on location, season, and long-term trends
3. A **REST API** serves predictions — give it a year and month, get back a
   probability map of the North Atlantic
4. An **interactive web app** lets you drag a year slider, pick a month, and
   compare two time periods side by side — no code required

---

## Technical Stack

| Layer | Technology | Why It Matters |
|-------|-----------|----------------|
| Data Pipeline | Python, GBIF API, Pandas | Handles 300K+ records with automated cleaning and quality filtering |
| ML Model | XGBoost, scikit-learn | Chosen after comparing 4 models — the only one with positive predictive power |
| Backend API | FastAPI + Uvicorn | Production-grade async Python framework with auto-generated documentation |
| Frontend | Streamlit + Cartopy | Interactive map with year/month controls — built in hours, not weeks |
| Deployment | Docker + Google Cloud Run | Fully containerized, serverless, auto-scaling — costs pennies to run |
| Reproducibility | Docker Compose | One command (`podman-compose up --build`) runs the entire stack |

---

## What Makes This Project Stand Out

### vs. Typical Course Projects

| Typical Project | This Project |
|-----------------|--------------|
| Jupyter notebook only | Full-stack: data pipeline → model → API → UI → cloud |
| Runs locally | Deployed on Google Cloud Run with a public URL |
| Small dataset | 300K+ real-world records from a scientific database |
| One model | Compared 4 models with honest evaluation (R², MAE) |
| No documentation | 3 levels: proposal, README, full methodology writeup |
| "It works on my machine" | Docker Compose — one command to reproduce anywhere |

### Key Differentiators

1. **Real data, real problem** — not a toy dataset. GBIF is the same database
   used by conservation researchers and government agencies.

2. **Honest about limitations** — the writeup explicitly states what the model
   *can't* do (no environmental variables, extrapolation limits, 240km accuracy).
   Hiring managers value engineers who know what they don't know.

3. **Production-ready deployment** — Google Cloud Run with health/readiness
   probes, Docker containerization, and auto-scaling. This is how real services
   are shipped.

4. **Model evaluation rigor** — compared 4 models (baseline, linear regression,
   random forest, XGBoost) and selected based on R², not just accuracy. The
   Random Forest had lower error but was memorizing patterns — XGBoost was the
   only one that genuinely *explained* variance. This level of critical thinking
   about model selection is rare in course projects.

5. **Full reproducibility** — `docker-compose up` and everything runs. No
   "install these 20 dependencies first" instructions.

---

## Business-Relevant Skills Demonstrated

| Skill | Where Shown |
|-------|-------------|
| Data Engineering | GBIF API integration, 300K+ record pipeline, quality filtering |
| Machine Learning | Feature engineering, model comparison, evaluation with R²/MAE |
| Backend Development | FastAPI REST API with health checks and auto-docs |
| Frontend Development | Streamlit interactive dashboard with map visualization |
| DevOps | Docker, Docker Compose, Google Cloud Run deployment |
| Technical Writing | Multi-level documentation (proposal → README → methodology writeup) |
| Scientific Thinking | Hypothesis-driven modeling, honest about limitations and assumptions |

---

## Quick Demo Talking Points

When showing this to an interviewer:

1. **Open the live app** — show the interactive map with the year slider
2. **Compare 1990 vs 2035** — the northward shift is visually obvious
3. **Show the API docs** (`/docs`) — demonstrate the auto-generated Swagger UI
4. **Walk through the model comparison table** in the writeup — explain *why*
   XGBoost was chosen over Random Forest (R² vs. MAE tradeoff)
5. **Mention the limitations** — this shows maturity: "I know what this can and
   can't do"

---

## One-Sentence Summary for HR

> "I built an interactive web application that predicts how climate change is
> shifting seabird ranges in the North Atlantic, using 300,000 real-world
> observations, machine learning, and cloud deployment — and you can try it
> right now at this URL."
