import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

# Set style
sns.set_style("whitegrid")
plt.rcParams['figure.figsize'] = (10, 6)

# Load data
df = pd.read_csv(r'D:\sem 7\InternShips\CogniFyz-DataAnalyst Internship\Dataset.csv')

# Task 2: Percentage of restaurants serving each top cuisine
# Split and explode cuisines
cuisines_split = df['Cuisines'].dropna().str.split(', ')
cuisines_exploded = cuisines_split.explode()

# Count frequencies
cuisine_counts = cuisines_exploded.value_counts()
top_3_cuisines = cuisine_counts.head(3).index.tolist()

# Total unique restaurants (denominator)
total_restaurants = df['Restaurant ID'].nunique()

# Calculate percentage for each top cuisine
pct_data = {}
for cuisine in top_3_cuisines:
    # Count unique restaurants serving this cuisine
    mask = df['Cuisines'].dropna().str.contains(cuisine, regex=False)
    count = mask.sum()
    pct_data[cuisine] = (count / total_restaurants) * 100

pct_series = pd.Series(pct_data, name='Percentage').sort_values(ascending=False)

# Save results
pct_series.to_csv(r'D:\sem 7\InternShips\CogniFyz-DataAnalyst Internship\Python-DataProcessing\analysis_results\task_02_top_cuisines_pct.csv', header=['Percentage'])

# Visualization
plt.figure(figsize=(10, 6))
ax = sns.barplot(x=pct_series.values, y=pct_series.index, palette='viridis', hue=pct_series.index, legend=False)
plt.title('Percentage of Restaurants Serving Top 3 Cuisines', fontsize=14, fontweight='bold')
plt.xlabel('Percentage of Total Restaurants (%)', fontsize=12)
plt.ylabel('Cuisine', fontsize=12)
for i, v in enumerate(pct_series.values):
    ax.text(v + 0.5, i, f'{v:.1f}%', va='center', fontweight='bold')
plt.tight_layout()
plt.savefig(r'D:\sem 7\InternShips\CogniFyz-DataAnalyst Internship\Python-DataProcessing\analysis_results\task_02_top_cuisines_pct.png', dpi=300, bbox_inches='tight')
plt.close()

print("Task 2 Complete: Percentage of restaurants for top cuisines")
print(pct_series)