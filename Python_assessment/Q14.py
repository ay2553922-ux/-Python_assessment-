"""Create a line chart using Matplotlib to display monthly sales data of a company. 
Add title, labels, legend, and grid for better visualization."""

# Importing necessary libraries
import matplotlib.pyplot as plt

# Sample monthly sales data
months = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun']
sales = [10000, 15000, 12000, 18000, 20000, 25000]

# Create line chart
plt.plot(months, sales, marker='o', linestyle='-', color='blue')

# Add title and labels
plt.title('Monthly Sales Data')
plt.xlabel('Months')
plt.ylabel('Sales (in ₹)')

# Add legend
plt.legend(['Sales'])

# Add grid
plt.grid(True)

# Display the chart
plt.show()

#output:
# A line chart will be displayed showing the monthly sales data with the title "Monthly Sales Data",
# x-axis labeled "Months", y-axis labeled "Sales (in ₹)", 
# and a legend indicating the sales data. The chart will also have a grid for better visualization.