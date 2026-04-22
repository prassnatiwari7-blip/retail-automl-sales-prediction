# AutoML Retail Sales Prediction Platform

An MCA final-year project built with Flask, Pandas, Scikit-learn, Bootstrap, SQLite, and ReportLab.

## Features

- Upload retail CSV datasets
- Preview dataset columns and rows
- Select the sales target column
- Automatic preprocessing for numeric and categorical columns
- Train and compare multiple regression models
- Select and persist the best model automatically
- Dynamic prediction form based on uploaded dataset columns
- Model comparison graph
- PDF report generation
- SQLite experiment history

## Setup

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
python app.py
```

Open `http://127.0.0.1:5000`.

## Production Run

Create a `.env` file from `.env.example`, then set a strong `SECRET_KEY`.

```powershell
Copy-Item .env.example .env
```

Run with Waitress:

```powershell
waitress-serve --listen=0.0.0.0:8000 wsgi:app
```

Open `http://127.0.0.1:8000`.

If `waitress-serve` is not on PATH, use:

```powershell
python -m waitress --listen=0.0.0.0:8000 wsgi:app
```

For platforms that use a `PORT` environment variable, the included `Procfile` starts the app with:

```text
waitress-serve --host=0.0.0.0 --port=$PORT wsgi:app
```

Docker:

```powershell
docker build -t retail-automl .
docker run -p 8000:8000 --env-file .env retail-automl
```

## Demo Dataset

Use `samples/retail_sales_sample.csv` to test the platform quickly.

Target column: `Sales`

## Suggested Viva Explanation

This project uses an AutoML-style workflow for retail sales prediction. After CSV upload, the system detects numeric and categorical features, applies preprocessing using Scikit-learn pipelines, trains multiple regression algorithms, evaluates them using R2, MAE, RMSE, and MAPE, selects the best model, stores experiment metadata in SQLite, and provides a prediction interface plus PDF report.

## Project Structure

```text
app.py
wsgi.py
config.py
Procfile
app/
  __init__.py
  database.py
  routes.py
  services/
    automl.py
    reporting.py
  templates/
  static/
data/uploads/
instance/
models/
samples/
```
