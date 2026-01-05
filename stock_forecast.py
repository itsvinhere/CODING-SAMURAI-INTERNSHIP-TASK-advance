import pandas as pd
import matplotlib.pyplot as plt

# Load dataset correctly
data = pd.read_csv("stock_data.csv", header=[0,1], index_col=0)

# Flatten multi-level columns
data.columns = data.columns.get_level_values(0)

# Convert index to datetime
data.index = pd.to_datetime(data.index)

# Select Close price
close_price = data['Close']

print(close_price.head())

plt.figure(figsize=(10, 5))
plt.plot(close_price)
plt.title("Stock Price Trend")
plt.xlabel("Date")
plt.ylabel("Close Price")
plt.grid(True)
plt.show()

# Train-test split (time-based)
train_size = int(len(close_price) * 0.8)

train = close_price[:train_size]
test = close_price[train_size:]

print("Training data size:", len(train))
print("Testing data size:", len(test))


from statsmodels.tsa.arima.model import ARIMA

# Build ARIMA model
model = ARIMA(train, order=(5, 1, 0))

# Train the model
model_fit = model.fit()

# Model summary
print(model_fit.summary())


# Make predictions for test period
predictions = model_fit.forecast(steps=len(test))

# Display first few predicted values
print(predictions.head())

from sklearn.metrics import mean_absolute_error, mean_squared_error
import numpy as np

# Calculate errors
mae = mean_absolute_error(test, predictions)
rmse = np.sqrt(mean_squared_error(test, predictions))

print("Mean Absolute Error (MAE):", mae)
print("Root Mean Squared Error (RMSE):", rmse)


plt.figure(figsize=(10, 5))

# Plot actual prices
plt.plot(test.index, test, label="Actual Price")

# Plot predicted prices
plt.plot(test.index, predictions, label="Predicted Price", color="red")

plt.title("Actual vs Predicted Stock Prices (ARIMA)")
plt.xlabel("Date")
plt.ylabel("Close Price")
plt.legend()
plt.grid(True)
plt.show()


future_forecast = model_fit.forecast(steps=7)
print("Next 7 Days Forecast:")
print(future_forecast)

