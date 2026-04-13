# Predictive Maintenance for Mechanical Equipment

An ML-powered web application that predicts **sensor data failure** and **Remaining Useful Life (RUL)** of mechanical equipment using sensor readings, built with Streamlit and Random Forest.

## 🎯 Project Overview

This project addresses a critical industrial challenge — predicting equipment failure before it happens. By analyzing real-time sensor readings, the model forecasts whether a machine is likely to fail and estimates how much useful life remains.

## 🚀 Features

- **Failure Prediction** — Binary classification of equipment failure risk
- **RUL Prediction** — Remaining Useful Life estimation from sensor data
- **Real-time Input** — Interactive sensor reading inputs via Streamlit UI
- **Pre-trained Model** — Random Forest model saved as `.pkl` for instant inference

## 🛠️ Tech Stack

| Tool | Purpose |
|------|---------|
| Python | Core programming language |
| Streamlit | Web application interface |
| Scikit-learn | Random Forest model training |
| NumPy & Pandas | Data processing |
| Jupyter Notebook | Model development & EDA |

## 📁 Project Structure
PredictiveMaintenanceforME/
├── app.py                                # Streamlit web app
├── Predictive_Maintenance.ipynb          # Model development notebook
├── random_forest_model.pkl               # Trained Random Forest model
├── Cross-sectional Maintenance Data.csv  # Dataset
└── .ipynb_checkpoints/                   # Notebook checkpoints
## ⚙️ How to Run

```bash
pip install streamlit numpy pandas scikit-learn
streamlit run app.py
```

## 📊 Model Details

- **Algorithm:** Random Forest Classifier/Regressor
- **Input:** 3 normalized sensor readings (0.0 – 1.0)
- **Output:** Failure prediction + Remaining Useful Life (RUL)
- **Data:** Cross-sectional maintenance sensor dataset

## 👩‍💻 Author

**Saumyata Tiwari**
Data Scientist | AI Product Manager
[LinkedIn](https://linktr.ee/saumyatatiwari380) | [GitHub](https://github.com/Saumyata-Tiwari)