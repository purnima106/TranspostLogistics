"""
Pydantic schemas for request/response validation.
These schemas ensure type safety and automatic validation for API endpoints.
"""

from pydantic import BaseModel, Field
from typing import Literal


class PredictionRequest(BaseModel):
    """
    Request schema for delivery delay prediction endpoint.
    
    All fields are required and validated before processing.
    """
    # Distance in kilometers (must be positive)
    distance_in_km: float = Field(..., gt=0, description="Distance to delivery location in kilometers")
    
    # Vehicle type - must be one of the allowed values
    vehicle_type: Literal["truck", "van", "motorcycle", "bicycle"] = Field(
        ..., 
        description="Type of vehicle used for delivery"
    )
    
    # Traffic level - must be one of the allowed values
    traffic_level: Literal["low", "medium", "high", "severe"] = Field(
        ..., 
        description="Current traffic conditions"
    )
    
    # Weather condition - must be one of the allowed values
    weather_condition: Literal["clear", "rain", "snow", "storm"] = Field(
        ..., 
        description="Current weather conditions"
    )
    
    # Package priority - must be one of the allowed values
    package_priority: Literal["low", "medium", "high", "urgent"] = Field(
        ..., 
        description="Priority level of the package"
    )
    
    class Config:
        # Example values for API documentation
        schema_extra = {
            "example": {
                "distance_in_km": 150.5,
                "vehicle_type": "truck",
                "traffic_level": "medium",
                "weather_condition": "rain",
                "package_priority": "high"
            }
        }


class PredictionResponse(BaseModel):
    """
    Response schema for delivery delay prediction endpoint.
    
    Contains the predicted ETA and delay status.
    """
    # Predicted ETA in hours (rounded to 2 decimal places)
    eta: float = Field(..., description="Predicted Estimated Time of Arrival in hours")
    
    # Whether the delivery is likely to be delayed
    delayed: bool = Field(..., description="True if delivery is likely delayed, False otherwise")
    
    # Human-readable delay status message
    delay_status: str = Field(..., description="Human-readable delay status: 'Likely delayed' or 'Not delayed'")
    
    # Additional information about the prediction
    message: str = Field(..., description="Additional context about the prediction")
    
    class Config:
        schema_extra = {
            "example": {
                "eta": 3.45,
                "delayed": True,
                "delay_status": "Likely delayed",
                "message": "Delivery may take longer than expected due to weather and traffic conditions."
            }
        }

