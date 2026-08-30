import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

# Set style
sns.set_style("whitegrid")
plt.rcParams['figure.figsize'] = (12, 8)

# Load data
df = pd.read_csv(r'D:\sem 7\InternShips\CogniFyz-DataAnalyst Internship\Dataset.csv')

# Task 12: Most common combinations of cuisines
# Clean and standardize cuisine strings
df['Cuisines_Clean'] = df['Cuisines'].fillna('').str.strip()

# Sort cuisines alphabetically within each restaurant to normalize combinations
def sort_cuisines(cuisine_str):
    if not cuisine_str:
        return ''
    cuisines = [c.strip() for c in cuisine_str.split(',')]
    cuisines.sort()
    return ', '.join(cuisines)

df['Cuisine_Combo'] = df['Cuisines_Clean'].apply(sort_cuisines)

# Count combinations (only for restaurants with at least 1 cuisine)
combo_counts = df[df['Cuisine_Combo'] != '']['Cuisine_Combo'].value_counts()

# Top 15 combinations
top_15_combos = combo_counts.head(15)

# Save results
top_15_combos.to_csv(r'D:\sem 7\InternShips\CogniFyz-DataAnalyst Internship\Python-DataProcessing\analysis_results\task_12_cuisine_combinations.csv', header=['Count'])

# Visualization
plt.figure(figsize=(12, 8))
ax = sns.barplot(x=top_15_combos.values, y=top_15_combos.index, palette='viridis', hue=top_15_combos.index, legend=False)
plt.title('Top 15 Most Common Cuisine Combinations', fontsize=14, fontweight='bold')
plt.xlabel('Number of Restaurants', fontsize=12)
plt.ylabel('Cuisine Combination', fontsize=12)
for i, v in enumerate(top_15_combos.values):
    ax.text(v + 20, i, str(v), va='center', fontweight='bold')
plt.tight_layout()
plt.savefig(r'D:\sem 7\InternShips\CogniFyz-DataAnalyst Internship\Python-DataProcessing\analysis_results\task_12_cuisine_combinations.png', dpi=300, bbox_inches='tight')
plt.close()

print("Task 12 Complete: Most common cuisine combinations")
print("Top 15:")
for combo, count in top_15_combos.items():
    print(f"  {combo}: {count}")