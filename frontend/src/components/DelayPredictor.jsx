import { useState } from 'react';
import './DelayPredictor.css';

/**
 * DelayPredictor Component
 * 
 * This component provides a form for users to input delivery parameters
 * and displays AI-predicted delivery delays.
 * 
 * Features:
 * - Form with validation
 * - API integration with backend
 * - Results display with ETA and delay status
 */
const DelayPredictor = () => {
  // State management for form inputs
  const [formData, setFormData] = useState({
    distance_in_km: '',
    vehicle_type: 'truck',
    traffic_level: 'medium',
    weather_condition: 'clear',
    package_priority: 'medium'
  });

  // State for prediction results
  const [prediction, setPrediction] = useState(null);
  
  // State for loading and error handling
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState(null);

  /**
   * Handle input field changes
   * Updates the formData state when user types or selects options
   */
  const handleChange = (e) => {
    const { name, value } = e.target;
    setFormData(prev => ({
      ...prev,
      [name]: name === 'distance_in_km' ? parseFloat(value) || '' : value
    }));
    // Clear previous results when form changes
    setPrediction(null);
    setError(null);
  };

  /**
   * Handle form submission
   * Sends POST request to backend prediction API
   */
  const handleSubmit = async (e) => {
    e.preventDefault();
    setLoading(true);
    setError(null);
    setPrediction(null);

    try {
      // Validate distance input
      if (!formData.distance_in_km || formData.distance_in_km <= 0) {
        throw new Error('Please enter a valid distance greater than 0');
      }

      // Make POST request to prediction endpoint
      const response = await fetch('http://localhost:8000/api/predict', {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
        },
        body: JSON.stringify(formData)
      });

      // Check if response is OK
      if (!response.ok) {
        const errorData = await response.json();
        throw new Error(errorData.detail || 'Failed to get prediction');
      }

      // Parse and set prediction results
      const data = await response.json();
      setPrediction(data);
      
    } catch (err) {
      // Handle errors (network, validation, etc.)
      setError(err.message || 'An error occurred while predicting delay');
      console.error('Prediction error:', err);
    } finally {
      setLoading(false);
    }
  };

  /**
   * Render the component
   */
  return (
    <div className="delay-predictor">
      <div className="predictor-header">
        <h2>Delivery Delay Prediction</h2>
        <p>Enter delivery details to predict ETA and delay probability</p>
      </div>

      {/* Prediction Form */}
      <form onSubmit={handleSubmit} className="prediction-form">
        {/* Distance Input */}
        <div className="form-group">
          <label htmlFor="distance_in_km">
            Distance (km) <span className="required">*</span>
          </label>
          <input
            type="number"
            id="distance_in_km"
            name="distance_in_km"
            value={formData.distance_in_km}
            onChange={handleChange}
            min="0.1"
            step="0.1"
            required
            placeholder="e.g., 150.5"
          />
        </div>

        {/* Vehicle Type Dropdown */}
        <div className="form-group">
          <label htmlFor="vehicle_type">Vehicle Type</label>
          <select
            id="vehicle_type"
            name="vehicle_type"
            value={formData.vehicle_type}
            onChange={handleChange}
            required
          >
            <option value="truck">Truck</option>
            <option value="van">Van</option>
            <option value="motorcycle">Motorcycle</option>
            <option value="bicycle">Bicycle</option>
          </select>
        </div>

        {/* Traffic Level Dropdown */}
        <div className="form-group">
          <label htmlFor="traffic_level">Traffic Level</label>
          <select
            id="traffic_level"
            name="traffic_level"
            value={formData.traffic_level}
            onChange={handleChange}
            required
          >
            <option value="low">Low</option>
            <option value="medium">Medium</option>
            <option value="high">High</option>
            <option value="severe">Severe</option>
          </select>
        </div>

        {/* Weather Condition Dropdown */}
        <div className="form-group">
          <label htmlFor="weather_condition">Weather Condition</label>
          <select
            id="weather_condition"
            name="weather_condition"
            value={formData.weather_condition}
            onChange={handleChange}
            required
          >
            <option value="clear">Clear</option>
            <option value="rain">Rain</option>
            <option value="snow">Snow</option>
            <option value="storm">Storm</option>
          </select>
        </div>

        {/* Package Priority Dropdown */}
        <div className="form-group">
          <label htmlFor="package_priority">Package Priority</label>
          <select
            id="package_priority"
            name="package_priority"
            value={formData.package_priority}
            onChange={handleChange}
            required
          >
            <option value="low">Low</option>
            <option value="medium">Medium</option>
            <option value="high">High</option>
            <option value="urgent">Urgent</option>
          </select>
        </div>

        {/* Submit Button */}
        <button 
          type="submit" 
          className="submit-button"
          disabled={loading}
        >
          {loading ? 'Predicting...' : 'Predict Delay'}
        </button>
      </form>

      {/* Error Display */}
      {error && (
        <div className="error-message">
          <strong>Error:</strong> {error}
        </div>
      )}

      {/* Prediction Results Display */}
      {prediction && (
        <div className="prediction-results">
          <h3>Prediction Results</h3>
          
          {/* ETA Display */}
          <div className="result-item">
            <span className="result-label">Estimated Time of Arrival:</span>
            <span className="result-value eta">{prediction.eta} hours</span>
          </div>

          {/* Delay Status Display */}
          <div className="result-item">
            <span className="result-label">Delay Status:</span>
            <span className={`result-value status ${prediction.delayed ? 'delayed' : 'on-time'}`}>
              {prediction.delay_status}
            </span>
          </div>

          {/* Additional Message */}
          <div className="result-message">
            <p>{prediction.message}</p>
          </div>
        </div>
      )}
    </div>
  );
};

export default DelayPredictor;

