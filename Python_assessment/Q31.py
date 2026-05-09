"""Plot a pie chart showing market share of different smartphone brands 
and highlight the brand with maximum market share."""

import matplotlib.pyplot as plt
# Data for smartphone brands and their market share
brands = ['Brand A', 'Brand B', 'Brand C', 'Brand D', 'Brand E']
market_share = [30, 25, 20, 15, 10]
# Identify the brand with maximum market share
max_index = market_share.index(max(market_share))
# Plotting the pie chart
plt.figure(figsize=(8, 8))
plt.pie(market_share, labels=brands, autopct='%1.1f%%', startangle=140, explode=[0.1 if i == max_index else 0 for i in range(len(brands))])
plt.title('Market Share of Smartphone Brands')
plt.axis('equal')  # Equal aspect ratio ensures that pie chart is circular
plt.show()

#output:
#A pie chart will be displayed showing the market share of different smartphone brands, with the brand having the maximum market share highlighted (exploded) for emphasis.     
