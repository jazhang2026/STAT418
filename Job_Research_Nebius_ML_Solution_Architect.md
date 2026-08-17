# Nebius — ML Solution Architect (Early Talent)

> Note: The company is **Nebius** (nebius.com), not "mebius.com". Mebius is a
> separate Japanese IT services company.

---

## Company Background

**Nebius** (Nasdaq: **NBIS**) is a full-stack AI cloud platform company.

| Metric | Detail |
|--------|--------|
| Founded | 2022 (emerged from Yandex restructuring) |
| HQ | Amsterdam, Netherlands |
| R&D Hubs | Europe, UK, North America, Israel |
| Employees | 1,500+ (hundreds of engineers) |
| Public | Nasdaq (NBIS), listed October 2024 |
| Funding | $700M equity (Dec 2024, from Accel + NVIDIA), $1B convertible notes (2025), $4B convertible notes (2026), $775M debt (2026) |
| Revenue | Targeting mid-single-digit billions ARR |
| Key Customers | Microsoft, Meta (investment-grade contracts) |

### What They Build

Nebius builds a **full-stack AI cloud** — from large-scale GPU clusters (NVIDIA
Hopper/Blackwell/Grace Blackwell) through an AI-native cloud platform to tools
for developers:

- **GPU Infrastructure**: Massive GPU clusters for training and inference
- **Token Factory**: Serverless inference and fine-tuning platform for open-source LLMs
- **AI Cloud Platform**: Compute, storage, networking, managed services
- **In-House Hardware**: Proprietary cloud software + custom hardware design

### Why This Matters

Nebius is one of the few companies competing with AWS/Azure/GCP specifically for
AI workloads. They're backed by NVIDIA and Accel, have billions in contracted
revenue from Microsoft and Meta, and are scaling rapidly. Joining as Early Talent
means getting in while the company is in hyper-growth mode.

---

## The Role: ML Solution Architect (Early Talent)

| Detail | Value |
|--------|-------|
| **Type** | Paid 3-month contract |
| **Location** | Remote from USA |
| **Compensation** | $102–$126/hour |
| **Eligibility** | Current student (CS/ML), recent grad, or early career |
| **Start** | Flexible |
| **Path** | Strong performers → full-time SA offer |

### What You'd Do

1. **Build and test LLM-based solutions** using Token Factory's inference
   services (text, vision, audio multimodal models)
2. **Assist senior SAs** with prompt engineering, model selection, benchmarking,
   and inference optimization
3. **Run performance and quality experiments** for proof-of-concept work
4. **Contribute to internal tooling** and automation for the SA team

### Must-Haves

| Requirement | How You Map |
|-------------|-------------|
| Pursuing/completed BSc/MSc/PhD in CS, ML, or related | Your STAT418 shows applied ML |
| Strong Python programming | FastAPI backend, data pipeline, XGBoost model |
| Hands-on generative AI experience (PyTorch, Transformers) | ✅ — You need to build/strengthen this |
| Strong communication skills | Technical writing (README, writeup, methodology) |

### Nice-to-Haves

| Skill | Priority |
|-------|----------|
| vLLM, SGLang, or TensorRT-LLM deployment experience | High |
| Inference optimization (quantization, batching, caching, routing) | High |
| Model architectures and fine-tuning approaches | Medium |
| Open-source ML/AI contributions | Medium |

---

## Interview Process

Nebius' standard process has 4 stages:

| Stage | What It Tests | Prep |
|-------|--------------|------|
| **1. CV Screening** | Background match | Tailor resume to LLM/ML keywords |
| **2. HR Interview** | Motivation, culture fit, communication | Know Nebius' products, be ready to explain why AI cloud |
| **3. Technical Assignment / Interview** | Python coding, ML concepts, LLM knowledge | Implement algorithms from scratch, know bias-variance, overfitting |
| **4. Team Fit / Hiring Manager** | Collaboration style, problem-solving approach | Ask smart questions about Token Factory, team structure |

### Technical Interview Likely Topics

1. **Python coding**: Implement an ML algorithm (logistic regression, k-means)
2. **ML concepts**: Bias-variance tradeoff, overfitting, model evaluation (R², MAE, F1), cross-validation
3. **LLM specifics**: Prompt engineering strategies, model selection criteria, benchmarking methodology
4. **Production ML**: Inference optimization, quantization, batching, A/B testing
5. **System design**: Design an ML inference pipeline — how would you serve a model at scale?

---

## Interview Highlights — What to Emphasize

### 1. Your Model Selection Story (STAT418)

The XGBoost vs. Random Forest comparison is **perfect interview material**:

> "I compared 4 models for predicting Northern Gannet range. Random Forest had
> lower error but negative R² — it was overfitting. XGBoost had slightly higher
> error but was the only model with positive R², meaning it genuinely explained
> variance. This taught me that accuracy alone doesn't make a good model."

This demonstrates exactly what the ML Deep Dive interview tests.

### 2. Full-Stack Thinking

Nebius is a **full-stack AI cloud** company. Your STAT418 project is full-stack:

> "I built the entire pipeline: GBIF data collection → feature engineering →
> XGBoost model → FastAPI endpoint → Streamlit visualization → Docker
> deployment on Google Cloud Run."

Map this to their stack: data → model training → inference → serving → cloud.

### 3. LLM Experience Gap — Bridge It

Your weak spot is LLM-specific experience (vLLM, quantization, prompt engineering).
Before applying:

- **Build a small LLM project**: Fine-tune an open-source model (Llama, Mistral)
  on a task, deploy with vLLM, benchmark latency
- **Read up on inference optimization**: Quantization (INT8/FP16), continuous
  batching, KV-cache optimization, speculative decoding
- **Try Token Factory** if you can get access — hands-on with their platform
  is the strongest signal

### 4. Communication

The role description mentions "willingness to explain technical concepts to
diverse audiences" twice. Your project documentation (multi-level READMEs,
methodology writeup) directly demonstrates this. Bring it up.

---

## How Your STAT418 Project Maps to This Role

| Nebius Need | Your Evidence |
|-------------|---------------|
| Python + ML frameworks | XGBoost, scikit-learn, pandas, numpy in production API |
| Model evaluation rigor | Compared 4 models, selected on R² not just MAE |
| Full-stack deployment | FastAPI → Docker → Google Cloud Run |
| Technical communication | writeup/README.md with clear methodology |
| Performance optimization | Gaussian scoring for efficient 2D surface generation |
| Production thinking | Health/readiness probes, containerization, error handling |

---

## Action Items Before Applying

1. **Build one LLM project** — fine-tune + deploy + benchmark. Even a small one.
2. **Read Nebius' blog + docs** — understand Token Factory, their GPU offerings
3. **Practice system design** — "design an LLM inference service" is likely
4. **Prepare your model selection story** — the XGBoost vs. RF narrative
5. **Check work authorization** — role requires permission to work in the USA
