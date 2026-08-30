import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

# Set style
sns.set_style("whitegrid")
plt.rcParams['figure.figsize'] = (10, 6)

# Load data
df = pd.read_csv(r'D:\sem 7\InternShips\CogniFyz-DataAnalyst Internship\Dataset.csv')

# Task 10: Distribution of aggregate ratings, most common rating range
# Filter out 0 ratings
df_rated = df[df['Aggregate rating'] > 0].copy()

# Overall distribution
rating_dist = df_rated['Aggregate rating'].value_counts().sort_index()

# Define rating ranges (bins)
bins = [0, 1.5, 2.5, 3.5, 4.5, 5.0]
labels = ['0-1.5 (Poor)', '1.5-2.5 (Below Avg)', '2.5-3.5 (Average)', '3.5-4.5 (Good)', '4.5-5.0 (Excellent)']
df_rated['Rating_Range'] = pd.cut(df_rated['Aggregate rating'], bins=bins, labels=labels, include_lowest=True)

range_counts = df_rated['Rating_Range'].value_counts().sort_index()
range_pct = (df_rated['Rating_Range'].value_counts(normalize=True) * 100).sort_index()

# Most common range
most_common_range = range_counts.idxmax()
most_common_count = range_counts.max()
most_common_pct = range_pct[most_common_range]

# Save results
range_df = pd.DataFrame({'Count': range_counts, 'Percentage': range_pct})
range_df.to_csv(r'D:\sem 7\InternShips\CogniFyz-DataAnalyst Internship\Python-DataProcessing\analysis_results\task_10_rating_distribution.csv')

# Visualization - Histogram
plt.figure(figsize=(12, 6))
plt.hist(df_rated['Aggregate rating'], bins=20, edgecolor='black', color='steelblue', alpha=0.7)
plt.title('Distribution of Aggregate Ratings', fontsize=14, fontweight='bold')
plt.xlabel('Aggregate Rating', fontsize=12)
plt.ylabel('Number of Restaurants', fontsize=12)
plt.axvline(df_rated['Aggregate rating'].mean(), color='red', linestyle='--', linewidth=2, label=f'Mean: {df_rated["Aggregate rating"].mean():.2f}')
plt.legend()
plt.tight_layout()
plt.savefig(r'D:\sem 7\InternShips\CogniFyz-DataAnalyst Internship\Python-DataProcessing\analysis_results\task_10_rating_histogram.png', dpi=300, bbox_inches='tight')
plt.close()

# Visualization - Rating ranges bar chart
plt.figure(figsize=(10, 6))
ax = sns.barplot(x=range_counts.index.astype(str), y=range_counts.values, palette='RdYlGn', hue=range_counts.index.astype(str), legend=False)
plt.title('Restaurant Count by Rating Range', fontsize=14, fontweight='bold')
plt.xlabel('Rating Range', fontsize=12)
plt.ylabel('Number of Restaurants', fontsize=12)
plt.xticks(rotation=15)
for i, (v, p) in enumerate(zip(range_counts.values, range_pct.values)):
    ax.text(i, v + 50, f'{v} ({p:.1f}%)', ha='center', fontweight='bold')
plt.tight_layout()
plt.savefig(r'D:\sem 7\InternShips\CogniFyz-DataAnalyst Internship\Python-DataProcessing\analysis_results\task_10_rating_ranges.png', dpi=300, bbox_inches='tight')
plt.close()

print("Task 10 Complete: Rating distribution")
print("Rating ranges:")
for idx, row in range_df.iterrows():
    print(f"  {idx}: {int(row['Count'])} ({row['Percentage']:.1f}%)")
print(f"\nMost common range: {most_common_range} ({most_common_count} restaurants, {most_common_pct:.1f}%)")