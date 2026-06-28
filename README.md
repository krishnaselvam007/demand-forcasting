# Demand Forecasting Project

This project converts your notebook workflow into a reusable Python project with:
- a training script (`train.py`)
- a FastAPI service (`main.py`)
- modular code in `src/`

## Project Structure

```
demand-forcasting/
├── data/
├── notebooks/
├── src/
├── models/
├── README.md
├── requirements.txt
├── main.py
└── train.py
```

## Setup

```bash
pip install -r requirements.txt
```

## Train Model

```bash
python train.py
```

This saves:
- `models/forecast_model.joblib`
- `data/demand_forecasting.csv` (cached dataset)

## Run API

```bash
uvicorn main:app --reload
```

## Sample API Calls

Health check:

```bash
curl http://127.0.0.1:8000/health
```

Forecast for next 3 months from month 7 for item 10:

```bash
curl -X POST http://127.0.0.1:8000/forecast \
  -H "Content-Type: application/json" \
  -d '{"item":10,"start_month":7,"periods":3}'
```

PowerShell (recommended on Windows):

```powershell
Invoke-RestMethod `
  -Method Post `
  -Uri "http://127.0.0.1:8000/forecast" `
  -ContentType "application/json" `
  -Body '{"item":10,"start_month":7,"periods":3}'
```

## One-Command API Test (PowerShell)

With API already running, execute:

```powershell
.\scripts\test_api.ps1
```

Custom example:

```powershell
.\scripts\test_api.ps1 -Item 25 -StartMonth 10 -Periods 3 -BaseUrl "http://127.0.0.1:8000"
```

## Notes

- Features used: `item`, `month`, `quarter`
- Target: aggregated `sales` at item-month level (all stores combined)
- Baseline model: `RandomForestRegressor`

