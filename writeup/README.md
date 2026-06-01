# Project Writeup

## 1. Introduction
Northern Gannets (*Morus bassanus*) are large seabirds native to the North Atlantic.
Their distribution is a useful indicator of ocean health and prey availability, and 
their range has been shifting northward in response to climate change. This project 
builds an interactive species distribution model (SDM) to visualise predicted habitat 
range across years and months.

## 2. Data Collection
Occurrence data was sourced from the **Global Biodiversity Information Facility (GBIF)** 
API, yielding 305,581 georeferenced records of *Morus bassanus*. Records were filtered 
to the North Atlantic bounding box (lat 45–75°N, lon -30–30°E) and records with missing 
coordinates or dates were removed.

## 3. Exploratory Data Analysis

### Spatial Distribution
Occurrences are concentrated around known breeding colonies:
- Bass Rock, Scotland
- St Kilda, Scotland  
- Bempton Cliffs, England
- Helgoland, Germany
- Various Icelandic and Norwegian sites

### Temporal Patterns
- Peak occurrence records in summer months (June–August) reflecting breeding season
- Records span from the 1970s to present, with increasing density in recent decades
  as citizen science reporting has grown
- Slight northward shift in mean latitude over time visible in the data

### Feature Engineering
Month was encoded cyclically to preserve adjacency between December and January:
- `month_sin = sin(2π × month / 12)`
- `month_cos = cos(2π × month / 12)`

Year was centered at 1980: `year_centered = year - 1980`

## 4. Methodology

### Model Framing
The model predicts `decimalLatitude` as a continuous target given:
- `decimalLongitude`
- `year_centered`
- `month_sin`
- `month_cos`

A Gaussian scoring function converts point latitude predictions to a 2D probability 
surface for visualisation:
score(lat) = exp(-0.5 × ((ŷ - lat) / 3)²)

### Models Compared

| Model | MAE (°) | R² |
|---|---|---|
| Baseline (mean) | 3.28 | -0.35 |
| Linear Regression | 4.16 | -0.64 |
| Random Forest | 1.97 | -0.11 |
| **XGBoost** | **2.14** | **+0.22** |

### Model Selection
XGBoost was selected as the only model with positive R², meaning it genuinely explains 
variance in the data rather than memorising local clusters. Random Forest achieved lower 
MAE but negative R² suggests overfitting. Linear Regression performing worse than 
baseline confirms the relationship is non-linear.

A 2.14° MAE corresponds to roughly 240km — reasonable given only 4 features with no 
environmental covariates.

## 5. Results
The deployed model produces interpretable range maps showing:
- Highest predicted probability around the UK, Ireland, Iceland, and Norway
- Northward range shift visible when comparing historical (1990) vs projected (2035) years
- Strong seasonal signal with summer months showing tighter, more northerly distributions

## 6. Limitations
- No environmental covariates (SST, chlorophyll-a, bathymetry) due to storage constraints
- Gaussian scoring is a visualisation choice, not a calibrated probability
- Predictions outside the training longitude range (-30 to 30°E) are unreliable
- Future projections assume the year trend extrapolates linearly

## 7. Future Work
- Binary presence/absence SDM with Copernicus Marine environmental features
- Addition of distance-to-colony as a spatial prior
- NAO index as an interannual climate covariate
- Proper train/test split by year to evaluate temporal generalisation