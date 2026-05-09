"""Generate random temperature data using NumPy and plot a histogram representing temperature distribution."""

import numpy as np
import matplotlib.pyplot as plt
# Generate random temperature data (in Celsius) for a month (30 days)
temperature_data = np.random.normal(loc=25, scale=5, size=30)
# Plotting the histogram
plt.figure(figsize=(10, 6))
plt.hist(temperature_data, bins=10, color='skyblue', edgecolor='black')
plt.title('Temperature Distribution for a Month')
plt.xlabel('Temperature (°C)')
plt.ylabel('Frequency')
plt.grid(axis='y', alpha=0.75)
plt.show()
#output:
#A histogram will be displayed showing the distribution of temperatures for a month, with the x-axis
#representing temperature ranges and the y-axis representing the frequency of temperatures within those ranges.
    