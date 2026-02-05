# 📈 PSX Automated Trader

A proprietary alpha-generation engine for the Pakistan Stock Exchange. This project integrates a full ML pipeline—from data ingestion to predictive modeling and automated notification.

## 🚀 Core Features
* **Predictive Engine:** LightGBM model optimized for short-term swing patterns (1-7 days).
* **Automated Pipeline:** End-to-end flow from historical data ingestion to signal generation.
* **Interactive Dashboard:** Streamlit-powered interface for real-time model inference and technical visualization.
* **Feedback Loop:** Automated post-trade analysis to refine model accuracy over time.

## 🛠️ Technical Stack
* **ML Framework:** LightGBM, Scikit-learn.
* **Data Processing:** Pandas, NumPy (Feature engineering on 5+ years of PSX data).
* **Frontend:** Streamlit.
* **Notifications:** WhatsApp API Integration for real-time signal delivery.

## 🧠 Model Strategy
The model utilizes a leaf-wise growth strategy to capture volatility in the PSX. Feature engineering focused on momentum indicators and volume-weighted price action to maximize the model's precision in "Buy" signal conviction.
