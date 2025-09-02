import streamlit as st
import requests

st.title("🌦️ Weather Prediction App")
st.write("Enter weather conditions and get predicted Temperature (°C)")

# Input fields
dew_point = st.number_input("Dew Point Temp (°C)", value=0.0)
humidity = st.number_input("Relative Humidity (%)", value=50.0)
wind_speed = st.number_input("Wind Speed (km/h)", value=10.0)
visibility = st.number_input("Visibility (km)", value=10.0)
pressure = st.number_input("Pressure (kPa)", value=101.0)

if st.button("Predict Temperature"):
    # Send request to FastAPI backend
    payload = {
        "Dew_Point_Temp_C": dew_point,
        "Rel_Hum_percent": humidity,
        "Wind_Speed_kmh": wind_speed,
        "Visibility_km": visibility,
        "Press_kPa": pressure
    }
    response = requests.post("http://127.0.0.1:8000/predict", json=payload)
    result = response.json()
    
    st.success(f"🌡️ Predicted Temperature: {result['predicted_temperature']:.2f} °C")
