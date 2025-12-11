"""
Service for delivery delay prediction using trained ML model.
This service handles model loading, feature encoding, and prediction logic.
"""

import pickle
import pandas as pd
from pathlib import Path
from typing import Dict, Any

# Define paths
APP_DIR = Path(__file__).parent.parent
MODEL_PATH = APP_DIR / "data" / "ml_model.pkl"


class DelayPredictionService:
    """
    Service class for making delivery delay predictions.
    
    Handles:
    - Loading the trained ML model
    - Encoding input features
    - Making predictions
    - Determining delay status
    """
    
    def __init__(self):
        """Initialize the service by loading the trained model and encoders."""
        self.model = None
        self.encoders = None
        self.feature_cols = None
        self._load_model()
    
    def _load_model(self):
        """
        Load the trained model and encoders from pickle file.
        
        Raises:
            FileNotFoundError: If model file doesn't exist
            Exception: If model loading fails
        """
        if not MODEL_PATH.exists():
            raise FileNotFoundError(
                f"Model file not found at {MODEL_PATH}. "
                "Please run the training script first: python -m app.scripts.train_model"
            )
        
        try:
            with open(MODEL_PATH, 'rb') as f:
                model_data = pickle.load(f)
            
            self.model = model_data['model']
            self.encoders = model_data['encoders']
            self.feature_cols = model_data['feature_cols']
            
            print(f"Model loaded successfully from {MODEL_PATH}")
        except Exception as e:
            raise Exception(f"Failed to load model: {str(e)}")
    
    def _encode_features(self, features: Dict[str, Any]) -> pd.DataFrame:
        """
        Encode categorical features using the saved encoders.
        
        Args:
            features: Dictionary containing input features
            
        Returns:
            DataFrame with encoded features ready for prediction
        """
        # Create a single-row DataFrame
        df = pd.DataFrame([features])
        
        # Encode categorical columns using saved encoders
        for col in self.encoders:
            if col in df.columns:
                # Transform using the saved encoder
                df[col] = self.encoders[col].transform(df[col])
        
        # Ensure columns are in correct order
        df = df[self.feature_cols]
        
        return df
    
    def _calculate_delay_threshold(self, distance: float) -> float:
        """
        Calculate the delay threshold based on distance.
        
        A delivery is considered delayed if ETA > (distance / 40 * 1.5)
        This represents a reasonable expected time with a 50% buffer.
        
        Args:
            distance: Distance in kilometers
            
        Returns:
            Threshold in hours
        """
        # Base speed of 40 km/h, with 1.5x multiplier for buffer
        base_eta = (distance / 40) * 1.5
        return base_eta
    
    def predict(self, distance_in_km: float, vehicle_type: str, 
                traffic_level: str, weather_condition: str, 
                package_priority: str) -> Dict[str, Any]:
        """
        Make a prediction for delivery delay.
        
        Args:
            distance_in_km: Distance to delivery location
            vehicle_type: Type of vehicle (truck, van, motorcycle, bicycle)
            traffic_level: Traffic condition (low, medium, high, severe)
            weather_condition: Weather condition (clear, rain, snow, storm)
            package_priority: Package priority (low, medium, high, urgent)
            
        Returns:
            Dictionary containing:
            - eta: Predicted ETA in hours
            - delayed: Boolean indicating if delayed
            - delay_status: Human-readable status
            - message: Additional context message
        """
        # Prepare features dictionary
        features = {
            'distance_in_km': distance_in_km,
            'vehicle_type': vehicle_type,
            'traffic_level': traffic_level,
            'weather_condition': weather_condition,
            'package_priority': package_priority
        }
        
        # Encode features
        encoded_features = self._encode_features(features)
        
        # Make prediction
        predicted_eta = self.model.predict(encoded_features)[0]
        
        # Ensure ETA is positive and reasonable
        predicted_eta = max(0.1, predicted_eta)
        
        # Calculate delay threshold
        delay_threshold = self._calculate_delay_threshold(distance_in_km)
        
        # Determine if delayed
        is_delayed = predicted_eta > delay_threshold
        
        # Generate human-readable status
        delay_status = "Likely delayed" if is_delayed else "Not delayed"
        
        # Generate context message
        if is_delayed:
            factors = []
            if traffic_level in ['high', 'severe']:
                factors.append("traffic")
            if weather_condition in ['rain', 'snow', 'storm']:
                factors.append("weather")
            if vehicle_type == 'bicycle':
                factors.append("vehicle type")
            
            if factors:
                message = f"Delivery may take longer than expected due to {', '.join(factors)}."
            else:
                message = "Delivery may take longer than expected."
        else:
            message = "Delivery is on track and should arrive on time."
        
        return {
            "eta": round(predicted_eta, 2),
            "delayed": is_delayed,
            "delay_status": delay_status,
            "message": message
        }


# Global service instance (singleton pattern)
_prediction_service = None


def get_prediction_service() -> DelayPredictionService:
    """
    Get or create the prediction service instance.
    
    Uses singleton pattern to ensure model is only loaded once.
    
    Returns:
        DelayPredictionService instance
    """
    global _prediction_service
    if _prediction_service is None:
        _prediction_service = DelayPredictionService()
    return _prediction_service

