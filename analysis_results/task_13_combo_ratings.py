import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

# Set style
sns.set_style("whitegrid")
plt.rcParams['figure.figsize'] = (12, 8)

# Load data
df = pd.read_csv(r'D:\sem 7\InternShips\CogniFyz-DataAnalyst Internship\Dataset.csv')

# Task 13: Cuisine combinations with higher ratings
# Filter rated restaurants
df_rated = df[df['Aggregate rating'] > 0].copy()

# Clean and standardize cuisine strings
df_rated['Cuisines_Clean'] = df_rated['Cuisines'].fillna('').str.strip()

def sort_cuisines(cuisine_str):
    if not cuisine_str:
        return ''
    cuisines = [c.strip() for c in cuisine_str.split(',')]
    cuisines.sort()
    return ', '.join(cuisines)

df_rated['Cuisine_Combo'] = df_rated['Cuisines_Clean'].apply(sort_cuisines)

# Calculate average rating and count per combination
combo_stats = df_rated[df_rated['Cuisine_Combo'] != ''].groupby('Cuisine_Combo')['Aggregate rating'].agg(['mean', 'count', 'std']).round(3)
combo_stats.columns = ['Avg_Rating', 'Count', 'Std_Rating']

# Filter for combinations with minimum sample size (e.g., >= 10 restaurants)
min_count = 10
reliable_combos = combo_stats[combo_stats['Count'] >= min_count].sort_values('Avg_Rating', ascending=False)

# Save all reliable combinations
reliable_combos.to_csv(r'D:\sem 7\InternShips\CogniFyz-DataAnalyst Internship\Python-DataProcessing\analysis_results\task_13_combo_ratings.csv')

# Top 15 and bottom 15
top_15 = reliable_combos.head(15)
bottom_15 = reliable_combos.tail(15)

# Visualization - Top 15
plt.figure(figsize=(12, 8))
ax = sns.barplot(x=top_15['Avg_Rating'], y=top_15.index, palette='RdYlGn', hue=top_15.index, legend=False)
plt.title(f'Top 15 Cuisine Combinations by Average Rating (Min {min_count} Restaurants)', fontsize=14, fontweight='bold')
plt.xlabel('Average Aggregate Rating', fontsize=12)
plt.ylabel('Cuisine Combination', fontsize=12)
plt.xlim(0, 5)
for i, (rating, count) in enumerate(zip(top_15['Avg_Rating'], top_15['Count'])):
    ax.text(rating + 0.02, i, f'{rating:.2f} (n={count})', va='center', fontweight='bold', fontsize=9)
plt.tight_layout()
plt.savefig(r'D:\sem 7\InternShips\CogniFyz-DataAnalyst Internship\Python-DataProcessing\analysis_results\task_13_top_combo_ratings.png', dpi=300, bbox_inches='tight')
plt.close()

# Visualization - Bottom 15
plt.figure(figsize=(12, 8))
ax = sns.barplot(x=bottom_15['Avg_Rating'], y=bottom_15.index, palette='RdYlGn_r', hue=bottom_15.index, legend=False)
plt.title(f'Bottom 15 Cuisine Combinations by Average Rating (Min {min_count} Restaurants)', fontsize=14, fontweight='bold')
plt.xlabel('Average Aggregate Rating', fontsize=12)
plt.ylabel('Cuisine Combination', fontsize=12)
plt.xlim(0, 5)
for i, (rating, count) in enumerate(zip(bottom_15['Avg_Rating'], bottom_15['Count'])):
    ax.text(rating + 0.02, i, f'{rating:.2f} (n={count})', va='center', fontweight='bold', fontsize=9)
plt.tight_layout()
plt.savefig(r'D:\sem 7\InternShips\CogniFyz-DataAnalyst Internship\Python-DataProcessing\analysis_results\task_13_bottom_combo_ratings.png', dpi=300, bbox_inches='tight')
plt.close()

print("Task 13 Complete: Cuisine combinations with higher ratings")
print(f"Total combinations with >={min_count} restaurants: {len(reliable_combos)}")
print("\nTop 15:")
for combo, row in top_15.iterrows():
    print(f"  {combo}: {row['Avg_Rating']:.2f} (n={int(row['Count'])})")
print("\nBottom 15:")
for combo, row in bottom_15.iterrows():
    print(f"  {combo}: {row['Avg_Rating']:.2f} (n={int(row['Count'])})")