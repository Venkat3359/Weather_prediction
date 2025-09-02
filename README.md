# 🌦️ Weather Prediction Project

This is an end-to-end Machine Learning project that predicts **Temperature (°C)** based on weather conditions such as dew point, humidity, wind speed, visibility, and pressure.  

The project includes:
- **Data Science Notebook (`analysis.ipynb`)** → model training & saving (`weather_model.pkl`)
- **Backend (`app.py`)** → FastAPI server for predictions
- **Frontend (`streamlit_app.py`)** → simple UI for user inputs
- **requirements.txt** → dependencies list

---

## 📂 Project Structure

```
Weather-project/
│── data/
│   └── weather_dataset.csv
│── model/
│   └── weather_model.pkl
│── analysis.ipynb
│── app.py               # FastAPI backend
│── streamlit_app.py     # Streamlit frontend
│── requirements.txt
│── README.md
```

---

## ⚙️ Setup Instructions

### 1. Clone Project & Install Dependencies
```bash
cd Weather-project
pip install -r requirements.txt
```

---

### 2. Train the Model (if not already trained)
Open `analysis.ipynb` in Jupyter Notebook and run all cells.  
This will create `weather_model.pkl`.

---

### 3. Start Backend (FastAPI)
Run this command inside project folder:
```bash
uvicorn app:app --reload
```

You should see:
```
Uvicorn running on http://127.0.0.1:8000
```

Test backend by visiting in browser:  
👉 http://127.0.0.1:8000/docs

---

### 4. Start Frontend (Streamlit)
Open a **new terminal** and run:
```bash
streamlit run streamlit_app.py
```

This will open Streamlit UI in your browser.  
Enter values for Dew Point, Humidity, Wind Speed, Visibility, and Pressure → click **Predict** → get predicted **Temperature (°C)**.

---

## 🔗 API Example

**Request (POST → `/predict`):**
```json
{
  "Dew_Point_Temp_C": -3.9,
  "Rel_Hum_percent": 86,
  "Wind_Speed_kmh": 4,
  "Visibility_km": 8.0,
  "Press_kPa": 101.24
}
```

**Response:**
```json
{
  "predicted_temperature": -1.8
}
```

---

## 🛠️ Requirements

Install all dependencies:
```
fastapi
uvicorn
scikit-learn
joblib
pandas
numpy
matplotlib
seaborn
streamlit
requests
```

---

## 🚀 How it Works
1. **Data Science** → Train model in `analysis.ipynb`  
2. **Backend (FastAPI)** → Loads `weather_model.pkl` and serves predictions at `/predict`  
3. **Frontend (Streamlit)** → Sends inputs to FastAPI → Displays predicted temperature  

---

## 🎯 Future Improvements
- Add database (SQLite/PostgreSQL) for storing predictions
- Deploy on cloud (Heroku, Render, or Railway)
- Enhance model using more ML algorithms
