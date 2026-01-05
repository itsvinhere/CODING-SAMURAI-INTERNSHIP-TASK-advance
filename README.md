# Time Series Forecasting for Stock Prices (ARIMA)

## 📈 Project Description
This project implements time series forecasting on historical stock prices using the ARIMA model. 
The goal is to predict future stock prices based on past closing price trends.

---

## 🛠 Tools & Technologies
- Python
- Pandas, NumPy
- Matplotlib
- Statsmodels
- Scikit-learn

---

## 📁 Dataset
Historical stock price data downloaded using Yahoo Finance.
Only the **Close price** is used for forecasting.

---

## 🔍 Methodology
1. Data collection and preprocessing
2. Time series visualization
3. Train-test split (time-based)
4. ARIMA model training
5. Forecasting on test data
6. Model evaluation using MAE and RMSE
7. Actual vs Predicted visualization

---

## 📊 Model Used
- ARIMA (5, 1, 0)

---

## 📈 Evaluation Metrics
- Mean Absolute Error (MAE)
- Root Mean Squared Error (RMSE)

---

## ▶️ How to Run
```bash
pip install pandas numpy matplotlib statsmodels scikit-learn yfinance
python stock_forecast.py
