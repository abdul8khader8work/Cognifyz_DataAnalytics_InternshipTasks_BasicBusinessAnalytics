import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

# Set style
sns.set_style("whitegrid")
plt.rcParams['figure.figsize'] = (10, 6)

# Load data
df = pd.read_csv(r'D:\sem 7\InternShips\CogniFyz-DataAnalyst Internship\Dataset.csv')

# Task 5: City with highest average rating
# Filter out 0 ratings (unrated)
df_rated = df[df['Aggregate rating'] > 0].copy()

# Calculate average rating by city with counts
avg_rating_by_city = df_rated.groupby('City')['Aggregate rating'].mean()
city_counts = df_rated.groupby('City')['Aggregate rating'].count()

city_stats = pd.DataFrame({
    'Average_Rating': avg_rating_by_city,
    'Restaurant_Count': city_counts
}).sort_values('Average_Rating', ascending=False)

# Overall highest (any sample size)
top_city_overall = city_stats.index[0]
top_rating_overall = city_stats.iloc[0]['Average_Rating']
top_count_overall = int(city_stats.iloc[0]['Restaurant_Count'])

# Highest with minimum sample size (min 30 restaurants for reliability)
min_count = 30
reliable = city_stats[city_stats['Restaurant_Count'] >= min_count]
top_city_reliable = reliable.index[0]
top_rating_reliable = reliable.iloc[0]['Average_Rating']
top_count_reliable = int(reliable.iloc[0]['Restaurant_Count'])

# Save results
result_df = pd.DataFrame({
    'Metric': ['Highest Overall', f'Highest (Min {min_count} Restaurants)'],
    'City': [top_city_overall, top_city_reliable],
    'Average_Rating': [top_rating_overall, top_rating_reliable],
    'Restaurant_Count': [top_count_overall, top_count_reliable]
})
result_df.to_csv(r'D:\sem 7\InternShips\CogniFyz-DataAnalyst Internship\Python-DataProcessing\analysis_results\task_05_highest_avg_rating_city.csv', index=False)

# Visualization - Top 10 reliable cities
plt.figure(figsize=(10, 6))
top_10_reliable = reliable.head(10)
ax = sns.barplot(x=top_10_reliable['Average_Rating'], y=top_10_reliable.index, palette='RdYlGn', hue=top_10_reliable.index, legend=False)
plt.title(f'Cities with Highest Average Rating (Min {min_count} Restaurants)', fontsize=14, fontweight='bold')
plt.xlabel('Average Aggregate Rating', fontsize=12)
plt.ylabel('City', fontsize=12)
plt.xlim(0, 5)
for i, (rating, count) in enumerate(zip(top_10_reliable['Average_Rating'], top_10_reliable['Restaurant_Count'])):
    ax.text(rating + 0.02, i, f'{rating:.2f} (n={count})', va='center', fontweight='bold', fontsize=9)
plt.tight_layout()
plt.savefig(r'D:\sem 7\InternShips\CogniFyz-DataAnalyst Internship\Python-DataProcessing\analysis_results\task_05_highest_avg_rating_city.png', dpi=300, bbox_inches='tight')
plt.close()

print("Task 5 Complete: City with highest average rating")
print(f"Highest overall: {top_city_overall} ({top_rating_overall:.2f}, n={top_count_overall})")
print(f"Highest (min {min_count} restaurants): {top_city_reliable} ({top_rating_reliable:.2f}, n={top_count_reliable})")