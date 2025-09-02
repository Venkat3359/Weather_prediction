from fastapi import FastAPI
from pydantic import BaseModel
import joblib
import numpy as np

# Load model
model = joblib.load("C:\\Users\\bharath\\Desktop\\Weather-project\\model\\weather_model.pkl")

# Initialize app
app = FastAPI(title="Weather Prediction API")

# Input schema
class WeatherInput(BaseModel):
    Dew_Point_Temp_C: float
    Rel_Hum_percent: float
    Wind_Speed_kmh: float
    Visibility_km: float
    Press_kPa: float

# Routes
@app.get("/")
def home():
    return {"message": "Weather Prediction API is running!"}

@app.post("/predict")
def predict(data: WeatherInput):
    # Convert input into numpy array
    features = np.array([[data.Dew_Point_Temp_C, data.Rel_Hum_percent, 
                          data.Wind_Speed_kmh, data.Visibility_km, 
                          data.Press_kPa]])
    
    # Make prediction
    prediction = model.predict(features)[0]
    
    return {"predicted_temperature": prediction}
