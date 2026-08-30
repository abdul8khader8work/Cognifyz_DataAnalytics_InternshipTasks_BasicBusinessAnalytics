import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

# Set style
sns.set_style("whitegrid")
plt.rcParams['figure.figsize'] = (10, 6)

# Load data
df = pd.read_csv(r'D:\sem 7\InternShips\CogniFyz-DataAnalyst Internship\Dataset.csv')

# Task 1: Top 3 most common cuisines
# Split comma-separated cuisines and explode
cuisines_split = df['Cuisines'].dropna().str.split(', ')
cuisines_exploded = cuisines_split.explode()

# Count frequencies
cuisine_counts = cuisines_exploded.value_counts()
top_3_cuisines = cuisine_counts.head(3)

# Save results
top_3_cuisines.to_csv(r'D:\sem 7\InternShips\CogniFyz-DataAnalyst Internship\Python-DataProcessing\analysis_results\task_01_top_cuisines.csv', header=['Count'])

# Visualization
plt.figure(figsize=(10, 6))
ax = sns.barplot(x=top_3_cuisines.values, y=top_3_cuisines.index, palette='viridis')
plt.title('Top 3 Most Common Cuisines', fontsize=14, fontweight='bold')
plt.xlabel('Number of Restaurants', fontsize=12)
plt.ylabel('Cuisine', fontsize=12)
# Add data labels
for i, v in enumerate(top_3_cuisines.values):
    ax.text(v + 50, i, str(v), va='center', fontweight='bold')
plt.tight_layout()
plt.savefig(r'D:\sem 7\InternShips\CogniFyz-DataAnalyst Internship\Python-DataProcessing\analysis_results\task_01_top_cuisines.png', dpi=300, bbox_inches='tight')
plt.close()

print("Task 1 Complete: Top 3 Cuisines")
print(top_3_cuisines)