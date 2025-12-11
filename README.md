# Logistics AI Application

AI-powered logistics application for route optimization and delivery delay prediction.

## Project Structure

```
project_root/
├── backend/          # FastAPI backend
└── frontend/         # React frontend with Vite
```

## Features

- **Delivery Delay Prediction**: AI-based prediction of delivery delays based on distance, vehicle type, traffic, weather, and priority

## Setup Instructions

### Backend Setup

1. Navigate to backend directory:
   ```bash
   cd backend/app
   ```

2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

3. Train the ML model:
   ```bash
   python -m scripts.train_model
   ```

4. Start the FastAPI server:
   ```bash
   uvicorn main:app --reload --port 8000
   ```

The API will be available at `http://localhost:8000`
API documentation: `http://localhost:8000/docs`

### Frontend Setup

1. Navigate to frontend directory:
   ```bash
   cd frontend
   ```

2. Install dependencies:
   ```bash
   npm install
   ```

3. Start the development server:
   ```bash
   npm run dev
   ```

The frontend will be available at `http://localhost:5173`

## API Endpoints

- `POST /api/predict` - Predict delivery delay
- `GET /api/health` - Health check for prediction service
- `GET /health` - Application health check

## Usage

1. Start both backend and frontend servers
2. Open the frontend in your browser
3. Fill in the delivery parameters (distance, vehicle type, traffic, weather, priority)
4. Click "Predict Delay" to get ETA and delay prediction

