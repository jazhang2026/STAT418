# Production Readiness — Gap Analysis

> Moving STAT418 from a course project to a production-grade system.

---

## Summary

| Category | Current | Target |
|----------|---------|--------|
| Testing | None | Unit + integration + E2E |
| CI/CD | None | GitHub Actions pipeline |
| Observability | None | Structured logging, metrics, alerts |
| Security | None | Auth, rate limiting, input validation |
| Model lifecycle | Pickle in git | Versioned, monitored, retrainable |
| Config management | Hardcoded | Environment variables, config files |
| Infrastructure | Manual Docker | Terraform/IaC, multi-environment |
| Data pipeline | Manual notebooks | Automated, scheduled, validated |
| Error handling | Try/except + print | Structured, retryable, graceful |

---

## 1. Testing (CRITICAL)

**Current state**: Zero automated tests. Two Python files, no `tests/` directory.

### Missing

| Layer | What to Test | Priority |
|-------|-------------|----------|
| **Unit — Model** | Feature engineering (sin/cos encoding, year centering), prediction shape, Gaussian scoring function | P0 |
| **Unit — API** | `/health` returns 200, `/ready` returns 200 when model loaded, `/predict` with valid/invalid inputs | P0 |
| **Integration** | End-to-end: POST `/predict` → verify response shape (lat_range, lon_range, score_grid dimensions) | P0 |
| **Integration** | Frontend fetches from API, handles connection errors gracefully | P1 |
| **Contract** | API response schema validation (Pydantic) | P1 |
| **Performance** | `/predict` latency under 500ms, concurrent request handling | P2 |

### How to Add

```text
backend/
├── tests/
│   ├── conftest.py          # Test fixtures (TestClient, sample data)
│   ├── test_model.py        # Unit: feature engineering, scoring
│   ├── test_api.py          # Unit: health, predict endpoints
│   └── test_integration.py  # Integration: full request/response cycle
```

Use `pytest` + `fastapi.testclient.TestClient`. Run in CI on every push.

---

## 2. CI/CD Pipeline (CRITICAL)

**Current state**: No CI/CD. Deployment is manual.

### Missing

| Stage | What | Priority |
|-------|------|----------|
| **Lint** | Black, isort, flake8 on every PR | P0 |
| **Test** | pytest on every push to main and PRs | P0 |
| **Build** | Docker image build + push to container registry | P1 |
| **Deploy** | Auto-deploy to staging on merge to main | P1 |
| **Deploy** | Manual approval gate for production | P2 |

### How to Add

```yaml
# .github/workflows/ci.yml
name: CI
on: [push, pull_request]
jobs:
  test:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-python@v5
        with: { python-version: "3.11" }
      - run: pip install -r requirements.txt pytest
      - run: pytest backend/tests/ -v
  build:
    needs: test
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - run: docker build -t gannet-api backend/
      - run: docker build -t gannet-app frontend/
```

---

## 3. Observability (HIGH)

**Current state**: No logging, no metrics, no monitoring. If the app fails in production, you won't know until a user complains.

### Missing

| Capability | What to Add | Priority |
|-----------|-------------|----------|
| **Structured logging** | Replace `print()` with `structlog` or `logging` — JSON format, include request_id, timestamp, level | P0 |
| **Request logging** | Log every `/predict` call with year, month, latency, status code | P0 |
| **Health checks** | Already has `/health` and `/ready` ✅ — ensure Cloud Run uses them | P0 |
| **Metrics** | Prometheus endpoint (`/metrics`) — request count, latency histogram, error rate | P1 |
| **Alerting** | Cloud Monitoring alert on error rate > 1%, latency > 2s, or service down | P1 |
| **Tracing** | OpenTelemetry for distributed tracing across frontend → API → model | P2 |

---

## 4. Security (HIGH)

**Current state**: No authentication, no rate limiting, no input validation beyond Pydantic types.

### Missing

| Threat | Fix | Priority |
|--------|-----|----------|
| **No auth** | Anyone can call `/predict` — add API key authentication (simple for internal use) or OAuth2 for multi-user | P1 |
| **No rate limiting** | One user could hammer the API — add `slowapi` or Cloud Run concurrency limits | P1 |
| **Input validation** | Year < 1900 or > 2100 should be rejected; negative month should be rejected | P0 |
| **Dependency scanning** | `pip-audit` or Dependabot to catch vulnerable packages | P1 |
| **No HTTPS enforcement** | Ensure Cloud Run forces HTTPS (likely already does) | P0 |
| **CORS** | Restrict to known origins in production | P2 |

---

## 5. Model Lifecycle (HIGH)

**Current state**: `model.pkl` is a 36MB binary committed directly to git. No versioning, no retraining pipeline, no drift detection.

### Missing

| Capability | Fix | Priority |
|-----------|-----|----------|
| **Model versioning** | Store models in cloud storage (GCS/S3) with versioned paths: `models/xgboost_v2.1.pkl` | P0 |
| **Model registry** | Track model metadata: training date, data range, metrics (MAE, R²), feature list | P1 |
| **Retraining pipeline** | Scheduled notebook/script that retrains on new GBIF data monthly | P2 |
| **A/B deployment** | Serve old and new model simultaneously, route traffic gradually | P2 |
| **Drift detection** | Monitor prediction distribution over time; alert if distribution shifts significantly | P2 |
| **Feature store** | Centralized feature engineering so training and serving use identical transforms | P2 |

---

## 6. Configuration Management (MEDIUM)

**Current state**: Hardcoded values in code (`year - 1980`, `np.arange(45, 75, 1)`, Gaussian sigma=3).

### Missing

| Issue | Fix | Priority |
|-------|-----|----------|
| **Hardcoded constants** | Move bounding box, grid resolution, Gaussian sigma to a config file or env vars | P0 |
| **No .env file** | Create `.env.example` with documented variables; never commit `.env` | P0 |
| **Environment separation** | dev/staging/prod should use different configs (different model paths, different logging levels) | P1 |
| **Secrets management** | API keys in Google Secret Manager or environment variables, never in code | P1 |

---

## 7. Infrastructure as Code (MEDIUM)

**Current state**: Docker Compose for local dev, manual Cloud Run deployment.

### Missing

| Capability | Fix | Priority |
|-----------|-----|----------|
| **Terraform** | Define Cloud Run services, IAM, networking in `.tf` files | P1 |
| **Multi-environment** | Separate `dev`/`prod` projects or namespaces | P1 |
| **DNS + SSL** | Custom domain with managed certificate | P2 |
| **Load testing** | Verify Cloud Run auto-scaling handles expected traffic | P2 |

---

## 8. Data Pipeline (MEDIUM)

**Current state**: Data collection done once in a Jupyter notebook. No automation.

### Missing

| Capability | Fix | Priority |
|-----------|-----|----------|
| **Automated collection** | Schedule GBIF API calls (monthly) via Cloud Scheduler + Cloud Run job | P2 |
| **Data validation** | Great Expectations or simple schema checks on incoming data | P1 |
| **Data versioning** | DVC or timestamped storage for each data pull | P2 |
| **Quality monitoring** | Alert if record count drops >20% month-over-month | P2 |

---

## 9. Error Handling & Resilience (MEDIUM)

**Current state**: Basic try/except in frontend. Backend has no error handling.

### Missing

| Issue | Fix | Priority |
|-------|-----|----------|
| **API error responses** | Return structured error JSON with error codes, not raw exceptions | P0 |
| **Retry logic** | Frontend should retry on 5xx with exponential backoff | P1 |
| **Graceful degradation** | If model fails to load, `/ready` returns 503 — good. Add cache fallback for `/predict` | P2 |
| **Timeout handling** | Set request timeouts (30s) so slow predictions don't hang | P1 |
| **Circuit breaker** | Stop calling API after N consecutive failures; auto-recover | P2 |

---

## 10. Documentation Gaps (LOW)

| Gap | Fix |
|-----|-----|
| No API versioning | Add `/v1/predict` and version the API |
| No runbook | Document: how to deploy, how to rollback, how to retrain model |
| No architecture decision records | ADRs for model choice (XGBoost vs RF), deployment choice (Cloud Run vs VM) |

---

## Priority Roadmap

### Phase 1 — Ship It (Week 1-2)
- [ ] Add pytest tests (model + API)
- [ ] Add CI pipeline (lint + test on push)
- [ ] Structured logging
- [ ] Input validation
- [ ] Config from environment variables
- [ ] Structured error responses

### Phase 2 — Harden It (Week 3-4)
- [ ] API key authentication
- [ ] Rate limiting
- [ ] Model versioning in cloud storage
- [ ] Prometheus metrics + Cloud Monitoring alerts
- [ ] Terraform IaC

### Phase 3 — Scale It (Month 2+)
- [ ] Automated retraining pipeline
- [ ] Model drift detection
- [ ] A/B model deployment
- [ ] Custom domain + SSL
- [ ] Load testing

---

## Effort Estimate

| Phase | Effort | Impact |
|-------|--------|--------|
| Phase 1 (Ship) | 3-5 days | Makes it safe to run in production |
| Phase 2 (Harden) | 1-2 weeks | Production-grade reliability |
| Phase 3 (Scale) | 2-4 weeks | Enterprise readiness |

**Total**: ~4-6 weeks of focused work to reach production-grade.
