import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

# Set style
sns.set_style("whitegrid")
plt.rcParams['figure.figsize'] = (12, 6)

# Load data
df = pd.read_csv(r'D:\sem 7\InternShips\CogniFyz-DataAnalyst Internship\Dataset.csv')

# Task 3: City with highest number of restaurants
city_counts = df['City'].value_counts()
top_city = city_counts.index[0]
top_city_count = city_counts.iloc[0]

# Save top 10 cities for reference
city_counts.head(10).to_csv(r'D:\sem 7\InternShips\CogniFyz-DataAnalyst Internship\Python-DataProcessing\analysis_results\task_03_top_cities.csv', header=['Count'])

# Visualization - Top 10 cities
plt.figure(figsize=(12, 6))
top_10 = city_counts.head(10)
ax = sns.barplot(x=top_10.values, y=top_10.index, palette='viridis', hue=top_10.index, legend=False)
plt.title('Top 10 Cities by Number of Restaurants', fontsize=14, fontweight='bold')
plt.xlabel('Number of Restaurants', fontsize=12)
plt.ylabel('City', fontsize=12)
for i, v in enumerate(top_10.values):
    ax.text(v + 20, i, str(v), va='center', fontweight='bold')
plt.tight_layout()
plt.savefig(r'D:\sem 7\InternShips\CogniFyz-DataAnalyst Internship\Python-DataProcessing\analysis_results\task_03_top_cities.png', dpi=300, bbox_inches='tight')
plt.close()

print("Task 3 Complete: City with highest number of restaurants")
print(f"Top city: {top_city} ({top_city_count} restaurants)")
print("\nTop 10 cities:")
print(city_counts.head(10))