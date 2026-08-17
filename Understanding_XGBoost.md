# Understanding XGBoost — In the Context of the Northern Gannet Model

## What XGBoost Is

**XGBoost** (eXtreme Gradient Boosting) is an **ensemble** method that builds trees
**sequentially** — each new tree tries to fix the errors of the previous ones.

```
Tree 1: "Gannets are roughly at 55°N" → error: ±5°
Tree 2: "Except near Iceland, they're at 62°N" → error: ±3°
Tree 3: "And in summer they shift north by 2°" → error: ±2°
...
Final prediction = sum of all trees' predictions
```

Unlike Random Forest (which builds trees independently and averages them), XGBoost
learns from its mistakes.

## Why It Won in This Project

From the model comparison table:

| Model | MAE (°) | R² |
|-------|---------|-----|
| Baseline (mean) | 3.28 | -0.35 |
| Linear Regression | 4.16 | -0.64 |
| Random Forest | **1.97** | -0.11 |
| **XGBoost** | 2.14 | **+0.22** |

**Random Forest had lower error** (MAE 1.97° vs 2.14°) but **negative R²** — meaning
it was memorizing patterns in the training data, not learning generalizable
relationships. It's like a student who memorizes the textbook but fails the exam.

**XGBoost was the only model with positive R²** — it genuinely explained variance in
the data. This is exactly what XGBoost's **regularization** provides: it penalizes
overly complex trees, preventing overfitting.

## Key XGBoost Features Used

| Feature | What It Does | In This Project |
|---------|-------------|-----------------|
| **Gradient boosting** | Each tree corrects previous errors | Captured non-linear relationship between longitude and latitude |
| **Regularization** | Penalizes complex trees | Prevented overfitting (unlike Random Forest) |
| **Handles non-linearity** | Trees split on feature thresholds | Handled the fact that gannets cluster near colonies, not uniformly |
| **Feature importance** | Ranks which inputs matter most | Extractable: "longitude is the strongest predictor, followed by month_sin" |

## Three Things to Say in an Interview

1. **"XGBoost was the only model with positive R²"** — This shows you understand the
   difference between accuracy and generalization. Lower error doesn't always mean a
   better model.

2. **"Boosting learns sequentially from mistakes"** — Random Forest trees are
   independent; XGBoost trees are chained. This matters when your features interact
   non-linearly (like location × season in the gannet data).

3. **"Regularization prevented overfitting"** — With 300K records and only 4 features,
   Random Forest could easily memorize the training data. XGBoost's built-in
   regularization forced it to find real patterns.

## One Limitation Worth Mentioning

XGBoost doesn't natively model **spatial autocorrelation** — the fact that gannets
near a colony are more likely than gannets far away. A proper species distribution
model (like MaxEnt or a spatial GLM) would account for this. The Gaussian scoring
function was a clever post-processing workaround, but a dedicated spatial model
would be more statistically rigorous. Acknowledging this in an interview shows you
understand where XGBoost's limits are.
