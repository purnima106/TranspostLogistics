"""
Training script for delivery delay prediction model.
This script generates synthetic training data and trains a RandomForestRegressor model.
"""

import pandas as pd
import numpy as np
from sklearn.ensemble import RandomForestRegressor
from sklearn.preprocessing import LabelEncoder
import pickle
import os
from pathlib import Path

# Define paths
# Get the app directory (parent of scripts)
APP_DIR = Path(__file__).parent.parent
MODEL_PATH = APP_DIR / "data" / "ml_model.pkl"
DATA_PATH = APP_DIR / "data" / "synthetic_training_data.csv"


def generate_dummy_dataset(n_samples=200):
    """
    Generate synthetic training data for delivery delay prediction.
    
    Features:
    - distance_in_km: Distance to delivery location (10-500 km)
    - vehicle_type: Type of vehicle (truck, van, motorcycle, bicycle)
    - traffic_level: Traffic condition (low, medium, high, severe)
    - weather_condition: Weather condition (clear, rain, snow, storm)
    - package_priority: Priority level (low, medium, high, urgent)
    
    Returns:
        DataFrame with features and calculated ETA
    """
    np.random.seed(42)  # For reproducibility
    
    # Generate random features
    data = {
        'distance_in_km': np.random.uniform(10, 500, n_samples).round(2),
        'vehicle_type': np.random.choice(['truck', 'van', 'motorcycle', 'bicycle'], n_samples),
        'traffic_level': np.random.choice(['low', 'medium', 'high', 'severe'], n_samples),
        'weather_condition': np.random.choice(['clear', 'rain', 'snow', 'storm'], n_samples),
        'package_priority': np.random.choice(['low', 'medium', 'high', 'urgent'], n_samples),
    }
    
    df = pd.DataFrame(data)
    
    # Calculate base ETA based on distance and average speed
    # Base speed varies by vehicle type
    vehicle_speeds = {
        'truck': 50,
        'van': 55,
        'motorcycle': 60,
        'bicycle': 20
    }
    
    # Apply traffic multipliers
    traffic_multipliers = {
        'low': 1.0,
        'medium': 1.3,
        'high': 1.7,
        'severe': 2.5
    }
    
    # Apply weather multipliers
    weather_multipliers = {
        'clear': 1.0,
        'rain': 1.2,
        'snow': 1.5,
        'storm': 1.8
    }
    
    # Apply priority multipliers (higher priority = faster delivery)
    priority_multipliers = {
        'low': 1.0,
        'medium': 0.9,
        'high': 0.75,
        'urgent': 0.6
    }
    
    # Calculate ETA in hours
    base_time = df['distance_in_km'] / df['vehicle_type'].map(vehicle_speeds)
    traffic_factor = df['traffic_level'].map(traffic_multipliers)
    weather_factor = df['weather_condition'].map(weather_multipliers)
    priority_factor = df['package_priority'].map(priority_multipliers)
    
    # Add some randomness for realism
    noise = np.random.normal(1.0, 0.15, n_samples)
    
    df['eta_hours'] = base_time * traffic_factor * weather_factor * priority_factor * noise
    
    # Ensure ETA is positive
    df['eta_hours'] = df['eta_hours'].clip(lower=0.1)
    
    return df


def encode_features(df):
    """
    Encode categorical features to numerical values for model training.
    
    Uses LabelEncoder for each categorical column to convert strings to integers.
    
    Returns:
        Tuple of (encoded DataFrame, encoders dictionary for later use)
    """
    df_encoded = df.copy()
    encoders = {}
    
    categorical_cols = ['vehicle_type', 'traffic_level', 'weather_condition', 'package_priority']
    
    for col in categorical_cols:
        le = LabelEncoder()
        df_encoded[col] = le.fit_transform(df[col])
        encoders[col] = le
    
    return df_encoded, encoders


def train_model():
    """
    Main function to generate data, train the model, and save it.
    
    Steps:
    1. Generate synthetic training data
    2. Encode categorical features
    3. Train RandomForestRegressor
    4. Save model and encoders to pickle file
    """
    print("Generating synthetic training data...")
    df = generate_dummy_dataset(n_samples=200)
    
    # Save the raw data for reference
    os.makedirs(DATA_PATH.parent, exist_ok=True)
    df.to_csv(DATA_PATH, index=False)
    print(f"Training data saved to {DATA_PATH}")
    
    # Encode features
    print("Encoding categorical features...")
    df_encoded, encoders = encode_features(df)
    
    # Prepare features and target
    feature_cols = ['distance_in_km', 'vehicle_type', 'traffic_level', 
                   'weather_condition', 'package_priority']
    X = df_encoded[feature_cols]
    y = df_encoded['eta_hours']
    
    # Train the model
    print("Training RandomForestRegressor...")
    model = RandomForestRegressor(
        n_estimators=100,
        max_depth=10,
        random_state=42,
        n_jobs=-1
    )
    model.fit(X, y)
    
    print(f"Model trained. R² score: {model.score(X, y):.4f}")
    
    # Save model and encoders together
    model_data = {
        'model': model,
        'encoders': encoders,
        'feature_cols': feature_cols
    }
    
    with open(MODEL_PATH, 'wb') as f:
        pickle.dump(model_data, f)
    
    print(f"Model saved to {MODEL_PATH}")
    print("Training completed successfully!")


if __name__ == "__main__":
    train_model()

