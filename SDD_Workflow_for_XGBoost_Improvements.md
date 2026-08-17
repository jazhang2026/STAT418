# SDD Workflow — XGBoost Improvements for STAT418

> Applying Spec-Driven Development to the 9 XGBoost improvement opportunities.

---

## Step 0 — Initialize Spec-Kit

STAT418 does not have spec-kit yet. Run this once:

```bash
# Step 1: Init spec-kit in STAT418
cd ~/Documents/GitHub/Big\ Data/STAT418
specify init --here --ignore-agent-tools
 
# Step 2: Copy the two custom test skills
cp -r ~/Documents/GitHub/Big\ Data/ai-analytics-tool/.devin/skills/speckit-test-plan \
      ~/Documents/GitHub/Big\ Data/ai-analytics-tool/.devin/skills/speckit-test-run \
      .devin/skills/
```

Creates `.specify/` and `.devin/skills/` in the STAT418 project.



---

## Feature Grouping

Group the 9 improvements into 3 features by theme:

| Feature | Items | Scope |
|---------|-------|-------|
| `001-model-analysis` | 1. Feature importance, 2. SHAP, 3. Hyperparameter tuning | Quick wins |
| `002-model-enhancement` | 4. Quantile regression, 5. Spatial CV, 6. Classifier reframing | Architecture changes |
| `003-data-enrichment` | 7. Environmental covariates, 8. Interaction effects, 9. Temporal split | New data pipeline |

---

## SDD Workflow Per Feature

```
/speckit.specify     →  specs/<feature>/spec.md
/speckit.plan        →  plan.md, research.md, quickstart.md
/speckit.test-plan   →  test-plan.md (unit + integration test cases)
/speckit.tasks       →  tasks.md
/speckit.implement   →  writes code, executes tasks
/speckit.test-run    →  writes tests, runs all, reports coverage
```

---

## Feature 001 — Model Analysis (Quick Wins)

### `/speckit.specify`

```
Add model analysis to the XGBoost pipeline:
1. Compute and visualize feature importance scores for the 4 input features.
2. Generate SHAP values and summary plots to explain individual predictions.
3. Run hyperparameter tuning with GridSearchCV over max_depth, learning_rate,
   n_estimators, subsample, colsample_bytree, reg_alpha, reg_lambda.
Use the existing model.pkl as a baseline. Output feature importance charts
and SHAP summary plots to a new notebooks/ directory.
```

### `/speckit.plan`

```
Keep the existing FastAPI backend and Python stack. Add notebooks for
analysis. No new dependencies beyond shap and scikit-learn which are
already in requirements.
```

### `/speckit.test-plan`

### `/speckit.tasks`

### `/speckit.implement`

### `/speckit.test-run`

---

## Feature 002 — Model Enhancement (Architecture)

### `/speckit.specify`

```
Enhance the XGBoost model with:
1. Quantile regression — train at 10th, 50th, 90th percentiles for
   uncertainty bands.
2. Spatial cross-validation — use GroupKFold by longitude bands instead of
   random splits.
3. XGBoost classifier — reframe as presence/absence with pseudo-absences
   for calibrated probability outputs.
The enhanced model replaces the existing regressor in backend/model/.
```

### `/speckit.plan`

```
Backend Python. New model files: quantile regressor pkl, classifier pkl.
Update /predict endpoint to support quantile mode and classification mode
via request parameter.
```

### `/speckit.test-plan`

### `/speckit.tasks`

### `/speckit.implement`

### `/speckit.test-run`

---

## Feature 003 — Data Enrichment

### `/speckit.specify`

```
Add environmental covariates to the XGBoost model:
1. Integrate SST and chlorophyll-a from Copernicus Marine API.
2. Integrate bathymetry from GEBCO.
3. Compute distance-to-nearest-colony as a spatial prior.
4. Add NAO index for interannual climate variability.
5. Analyze feature interaction effects (longitude × month, longitude × year).
6. Implement temporal train/test split (pre-2010 train, post-2010 test).
The enriched dataset and retrained model replace the existing pipeline.
```

### `/speckit.plan`

```
New data pipeline: notebooks/data_enrichment.ipynb for fetching and merging
covariates. Updated backend/model/ with retrained model. The /predict
endpoint accepts the same year/month input — features are computed
server-side.
```

### `/speckit.test-plan`

### `/speckit.tasks`

### `/speckit.implement`

### `/speckit.test-run`

---

## Dependency Order

```
001-model-analysis    (no dependencies — works on existing model)
        ↓
002-model-enhancement (may use insights from 001's SHAP/importance)
        ↓
003-data-enrichment   (may benefit from 002's classifier framing)
```

Feature 001 can start immediately. 002 and 003 can overlap.

---

## Quick Start — Just Feature 001

```bash
cd ~/Documents/GitHub/Big\ Data/STAT418
specify init --here --ignore-agent-tools
```

Then run each command in sequence:

1. `/speckit.specify Add model analysis: feature importance, SHAP values, and hyperparameter tuning to the existing XGBoost pipeline.`
2. `/speckit.plan Python, scikit-learn, shap. Add analysis notebooks. No API changes.`
3. `/speckit.test-plan`
4. `/speckit.tasks`
5. `/speckit.implement`
6. `/speckit.test-run`
