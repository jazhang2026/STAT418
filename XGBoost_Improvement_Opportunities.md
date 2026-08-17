# What More Can XGBoost Do? — STAT418 Improvement Opportunities

> Current state: XGBoost regressor predicts latitude from 4 features. MAE 2.14°, R² +0.22.

---

## Quick Wins (Hours, Not Days)

### 1. Feature Importance Analysis

XGBoost has built-in `feature_importances_`. Two lines of code:

```python
importances = xgb.feature_importances_
for name, imp in zip(feature_names, importances):
    print(f"{name}: {imp:.4f}")
```

**What you'd learn**: Which of the 4 features drives predictions most.
Is longitude the dominant signal? Does month_sin matter more than year_centered?
This is **great interview material** — it shows you interrogate your models,
not just run them.

### 2. SHAP Values — Explain Individual Predictions

Feature importance tells you *overall* what matters. SHAP tells you *why a
specific prediction was made*:

```python
import shap
explainer = shap.TreeExplainer(xgb)
shap_values = explainer.shap_values(X_test)
shap.summary_plot(shap_values, X_test, feature_names=feature_names)
```

**Interview value**: "For this specific grid cell at 10°E, 55°N, XGBoost
predicted 58°N because the longitude (+2.1°) and month_sin (+0.8°) pushed
it north, while year_centered (-0.3°) pulled it slightly south."

This is the kind of explainability that Solutions Architects need to
demonstrate to customers.

### 3. Hyperparameter Tuning

The current model uses default XGBoost parameters. A grid search could
meaningfully improve R²:

```python
from sklearn.model_selection import GridSearchCV

param_grid = {
    'max_depth': [3, 5, 7, 9],
    'learning_rate': [0.01, 0.05, 0.1, 0.2],
    'n_estimators': [100, 200, 500],
    'subsample': [0.7, 0.8, 0.9, 1.0],
    'colsample_bytree': [0.7, 0.8, 0.9, 1.0],
    'reg_alpha': [0, 0.1, 0.5, 1.0],      # L1 regularization
    'reg_lambda': [0.1, 0.5, 1.0, 5.0],    # L2 regularization
}
```

Even a 10% improvement in R² would be significant. Regularization tuning
(alpha/lambda) could directly address the overfitting concern noted in the
writeup.

---

## Medium Effort (Days)

### 4. Quantile Regression — Add Uncertainty Bands

XGBoost supports quantile regression. Instead of a single point prediction,
train three models at different quantiles:

```python
# Predict 10th, 50th, and 90th percentiles
xgb_low = XGBRegressor(objective='reg:quantileerror', quantile_alpha=0.1)
xgb_mid = XGBRegressor(objective='reg:quantileerror', quantile_alpha=0.5)
xgb_high = XGBRegressor(objective='reg:quantileerror', quantile_alpha=0.9)
```

**Result**: A map with not just "gannets likely at 58°N" but "gannets likely
between 55°N and 61°N with 80% confidence." This is **much more honest**
scientifically and visually compelling.

### 5. Proper Spatial Cross-Validation

The current evaluation likely uses random train/test splits, which
overestimate performance because nearby grid cells are correlated. Switch to
**block cross-validation**:

```python
from sklearn.model_selection import GroupKFold

# Group by longitude bands — each fold tests on a geographic region
# the model has never seen
groups = pd.cut(df['decimalLongitude'], bins=10, labels=False)
cv = GroupKFold(n_splits=5)
```

**Expected result**: R² will drop. But this is the **real** performance —
the model's ability to generalize to unseen regions. A model with honest
spatial CV and lower R² is more trustworthy than one with inflated metrics.

### 6. XGBoost Classifier — The Natural Framing

Species distribution modeling is fundamentally a **classification** problem
(presence vs. absence), not regression. XGBoost has a classifier variant:

```python
# Generate pseudo-absences: random points in the North Atlantic
# where gannets were NOT observed
pseudo_absences = generate_random_points(n=len(presences), lat_range=(45,75), lon_range=(-30,30))

# Binary target: 1 = presence, 0 = pseudo-absence
xgb_clf = XGBClassifier(objective='binary:logistic')
```

**Benefits**:
- Outputs are calibrated probabilities (0-1), not arbitrary Gaussian scores
- Natural fit for the "heatmap" visualization
- Can use proper evaluation metrics: AUC-ROC, precision-recall
- More defensible statistically than post-hoc Gaussian smoothing

---

## Larger Efforts (Weeks)

### 7. Add Environmental Covariates

The writeup identifies this as the #1 limitation. XGBoost handles mixed
feature types well:

| Feature | Source | Why It Matters |
|---------|--------|---------------|
| **SST** (sea surface temperature) | Copernicus Marine | Gannets follow prey, prey follow temperature |
| **Chlorophyll-a** | Copernicus Marine | Proxy for primary productivity → fish abundance |
| **Bathymetry** (ocean depth) | GEBCO | Gannets dive to ~20m; depth constrains foraging |
| **Distance to colony** | Calculated | Strongest spatial prior — gannets are central-place foragers |
| **NAO index** | NOAA | Interannual climate variability affects prey distribution |

**Expected impact**: This is where R² could jump from 0.22 to 0.40-0.50.
Environmental covariates explain *why* gannets are where they are, not just
*where* they are.

### 8. Interaction Effect Analysis

XGBoost automatically captures feature interactions. Extract and visualize
them:

```python
# Which feature pairs interact most?
# E.g., longitude × month_sin: gannets shift east-west seasonally?
# longitude × year_centered: the northward shift varies by longitude?
```

**Interview value**: "XGBoost revealed that the northward range shift is
strongest at eastern longitudes (near Norway) and weakest in the western
Atlantic — suggesting different regional responses to climate change."

### 9. Temporal Train/Test Split

Current evaluation mixes all years. A proper temporal split tests whether
the model can predict the future:

```python
train = df[df['year'] < 2010]
test = df[df['year'] >= 2010]
```

If performance drops significantly, the linear year trend is insufficient —
you need non-linear temporal features or environmental covariates that
capture climate change directly.

---

## Summary — Interview Narrative

Here's how to present these ideas as a coherent story:

> "XGBoost was the right first choice — it was the only model with positive
> R². But there's significant room for improvement. I'd prioritize three
> things: **(1) environmental covariates** — SST and chlorophyll-a would
> explain *why* gannets shift, not just *where*; **(2) proper spatial
> cross-validation** — our current R² likely overestimates real-world
> performance because nearby grid cells aren't independent; and **(3)
> reframing as classification** — species distribution is naturally a
> presence/absence problem, and XGBoost's classifier would give calibrated
> probabilities instead of post-hoc Gaussian scores."

| Improvement | Effort | Impact | Interview Value |
|-------------|--------|--------|----------------|
| Feature importance | 30 min | Low | Shows model literacy |
| SHAP values | 1 hr | Medium | Shows explainability skills |
| Hyperparameter tuning | 2-4 hrs | Medium | Shows optimization mindset |
| Quantile regression | 1 day | High | Shows statistical rigor |
| Spatial cross-validation | 1 day | High | Shows evaluation honesty |
| XGBoost classifier | 2 days | High | Shows domain understanding |
| Environmental covariates | 1-2 weeks | Very High | Shows ambition + data engineering |
| Interaction effects | 1 day | Medium | Shows analytical depth |
