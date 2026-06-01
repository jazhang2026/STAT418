# Backend — FastAPI Model API

Serves XGBoost model predictions via a REST API.

## Endpoint
`POST /predict`

**Request:**
```json
{ "year": 2024, "month": 7 }
```

**Response:**
```json
{
  "lat_range": [...],
  "lon_range": [...],
  "score_grid": [[...]]
}
```

## Run Locally
```bash
uvicorn main:app --reload --port 8000
```

## Docker
```bash
podman build -t gannet-api .
podman run -p 8000:8000 gannet-api
```