import pandas as pd
import matplotlib.pyplot as plt
from sklearn.linear_model import LinearRegression
import numpy as np

# Simulated past UV index data (hours and values)
hours = np.array(range(0, 24)).reshape(-1, 1)  # 0 to 23 hours
uv_values = np.array([1, 1, 0.5, 0.2, 0.1, 0.5, 1.5, 3, 5, 7, 8, 9,
                      10, 9, 8, 6, 5, 4, 3, 2, 1, 1, 0.5, 0.2])  # example data

# Train a simple linear regression model
model = LinearRegression()
model.fit(hours, uv_values)

# Predict for next few hours
future_hours = np.array(range(24, 30)).reshape(-1, 1)
predicted_uv = model.predict(future_hours)

# Plotting
plt.plot(hours, uv_values, label='Past UV Index', marker='o')
plt.plot(future_hours, predicted_uv, label='Predicted UV Index', linestyle='--', marker='x')
plt.xlabel('Hour')
plt.ylabel('UV Index')
plt.title('UV Index Analysis and Prediction')
plt.legend()
plt.grid(True)
plt.tight_layout()
plt.savefig("static/uv_prediction.png")
