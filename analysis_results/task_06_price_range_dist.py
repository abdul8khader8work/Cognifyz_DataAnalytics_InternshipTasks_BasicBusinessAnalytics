import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

# Set style
sns.set_style("whitegrid")
plt.rcParams['figure.figsize'] = (10, 6)

# Load data
df = pd.read_csv(r'D:\sem 7\InternShips\CogniFyz-DataAnalyst Internship\Dataset.csv')

# Task 6: Distribution of price ranges
price_range_counts = df['Price range'].value_counts().sort_index()

# Save results
price_range_counts.to_csv(r'D:\sem 7\InternShips\CogniFyz-DataAnalyst Internship\Python-DataProcessing\analysis_results\task_06_price_range_dist.csv', header=['Count'])

# Visualization - Bar chart
plt.figure(figsize=(10, 6))
ax = sns.barplot(x=price_range_counts.index.astype(str), y=price_range_counts.values, palette='Blues_d', hue=price_range_counts.index.astype(str), legend=False)
plt.title('Distribution of Price Ranges Among Restaurants', fontsize=14, fontweight='bold')
plt.xlabel('Price Range (1=Low, 4=High)', fontsize=12)
plt.ylabel('Number of Restaurants', fontsize=12)
for i, v in enumerate(price_range_counts.values):
    ax.text(i, v + 50, str(v), ha='center', fontweight='bold')
plt.tight_layout()
plt.savefig(r'D:\sem 7\InternShips\CogniFyz-DataAnalyst Internship\Python-DataProcessing\analysis_results\task_06_price_range_dist.png', dpi=300, bbox_inches='tight')
plt.close()

# Also create histogram
plt.figure(figsize=(10, 6))
plt.hist(df['Price range'], bins=4, range=(0.5, 4.5), edgecolor='black', color='steelblue', alpha=0.7)
plt.title('Histogram of Price Ranges', fontsize=14, fontweight='bold')
plt.xlabel('Price Range', fontsize=12)
plt.ylabel('Frequency', fontsize=12)
plt.xticks([1, 2, 3, 4])
plt.tight_layout()
plt.savefig(r'D:\sem 7\InternShips\CogniFyz-DataAnalyst Internship\Python-DataProcessing\analysis_results\task_06_price_range_hist.png', dpi=300, bbox_inches='tight')
plt.close()

print("Task 6 Complete: Price range distribution")
print(price_range_counts)