"""
Controller for delivery delay prediction endpoints.
Handles HTTP requests and responses for the prediction API.
"""

from fastapi import APIRouter, HTTPException
from app.models.schemas import PredictionRequest, PredictionResponse
from app.services.delay_prediction_service import get_prediction_service

# Create router for delay-related endpoints
router = APIRouter(prefix="/api", tags=["delay-prediction"])


@router.post("/predict", response_model=PredictionResponse)
async def predict_delay(request: PredictionRequest) -> PredictionResponse:
    """
    Predict delivery delay based on route and environmental factors.
    
    This endpoint:
    1. Validates the input request using Pydantic
    2. Calls the prediction service to get ETA and delay status
    3. Returns a structured response
    
    Args:
        request: PredictionRequest containing:
            - distance_in_km: Distance in kilometers
            - vehicle_type: Type of vehicle
            - traffic_level: Traffic condition
            - weather_condition: Weather condition
            - package_priority: Package priority
    
    Returns:
        PredictionResponse containing:
            - eta: Predicted ETA in hours
            - delayed: Boolean indicating delay
            - delay_status: Human-readable status
            - message: Additional context
    
    Raises:
        HTTPException: If prediction fails (500) or service unavailable (503)
    """
    try:
        # Get the prediction service instance
        service = get_prediction_service()
        
        # Call the service to make prediction
        result = service.predict(
            distance_in_km=request.distance_in_km,
            vehicle_type=request.vehicle_type,
            traffic_level=request.traffic_level,
            weather_condition=request.weather_condition,
            package_priority=request.package_priority
        )
        
        # Return the response using the Pydantic model
        return PredictionResponse(**result)
        
    except FileNotFoundError as e:
        # Model file not found - service unavailable
        raise HTTPException(
            status_code=503,
            detail=f"Prediction service unavailable: {str(e)}"
        )
    except Exception as e:
        # Any other error - internal server error
        raise HTTPException(
            status_code=500,
            detail=f"Prediction failed: {str(e)}"
        )


@router.get("/health")
async def health_check():
    """
    Health check endpoint to verify the prediction service is available.
    
    Returns:
        Dictionary with status information
    """
    try:
        service = get_prediction_service()
        return {
            "status": "healthy",
            "service": "delay-prediction",
            "model_loaded": service.model is not None
        }
    except Exception as e:
        return {
            "status": "unhealthy",
            "service": "delay-prediction",
            "error": str(e)
        }

