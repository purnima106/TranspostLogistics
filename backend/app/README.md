# Backend - Logistics AI Application

FastAPI backend for the logistics application with MVC architecture.

## Architecture

- **Controllers**: HTTP request handlers (`controllers/`)
- **Services**: Business logic and ML model operations (`services/`)
- **Models**: Data models and Pydantic schemas (`models/`)
- **Core**: Configuration and utilities (`core/`)

## Setup

1. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

2. Train the ML model (required before starting the server):
   ```bash
   python -m scripts.train_model
   ```

3. Start the server:
   ```bash
   uvicorn main:app --reload --port 8000
   ```

## Endpoints

- `POST /api/predict` - Predict delivery delay
- `GET /api/health` - Prediction service health check

API documentation available at `/docs` when server is running.

