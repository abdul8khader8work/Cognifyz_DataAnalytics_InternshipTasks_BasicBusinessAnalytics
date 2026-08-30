import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

# Set style
sns.set_style("whitegrid")
plt.rcParams['figure.figsize'] = (10, 6)

# Load data
df = pd.read_csv(r'D:\sem 7\InternShips\CogniFyz-DataAnalyst Internship\Dataset.csv')

# Task 7: Percentage of restaurants in each price range
price_range_pct = (df['Price range'].value_counts(normalize=True) * 100).sort_index()

# Save results
price_range_pct.to_csv(r'D:\sem 7\InternShips\CogniFyz-DataAnalyst Internship\Python-DataProcessing\analysis_results\task_07_price_range_pct.csv', header=['Percentage'])

# Visualization
plt.figure(figsize=(10, 6))
ax = sns.barplot(x=price_range_pct.index.astype(str), y=price_range_pct.values, palette='Blues_d', hue=price_range_pct.index.astype(str), legend=False)
plt.title('Percentage of Restaurants by Price Range', fontsize=14, fontweight='bold')
plt.xlabel('Price Range (1=Low, 4=High)', fontsize=12)
plt.ylabel('Percentage of Restaurants (%)', fontsize=12)
for i, v in enumerate(price_range_pct.values):
    ax.text(i, v + 0.5, f'{v:.1f}%', ha='center', fontweight='bold')
plt.tight_layout()
plt.savefig(r'D:\sem 7\InternShips\CogniFyz-DataAnalyst Internship\Python-DataProcessing\analysis_results\task_07_price_range_pct.png', dpi=300, bbox_inches='tight')
plt.close()

print("Task 7 Complete: Percentage by price range")
for idx, val in price_range_pct.items():
    print(f"  Price Range {idx}: {val:.1f}%")