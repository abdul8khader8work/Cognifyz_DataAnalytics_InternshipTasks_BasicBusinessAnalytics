import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

# Set style
sns.set_style("whitegrid")
plt.rcParams['figure.figsize'] = (12, 8)

# Load data
df = pd.read_csv(r'D:\sem 7\InternShips\CogniFyz-DataAnalyst Internship\Dataset.csv')

# Task 4: Average rating for restaurants in each city
# Filter out 0 ratings (unrated)
df_rated = df[df['Aggregate rating'] > 0].copy()

# Calculate average rating by city
avg_rating_by_city = df_rated.groupby('City')['Aggregate rating'].mean().sort_values(ascending=False)

# Also get count for sample size context
city_counts = df_rated.groupby('City')['Aggregate rating'].count()

# Combine into a DataFrame
city_stats = pd.DataFrame({
    'Average_Rating': avg_rating_by_city,
    'Restaurant_Count': city_counts
}).sort_values('Average_Rating', ascending=False)

# Save results
city_stats.to_csv(r'D:\sem 7\InternShips\CogniFyz-DataAnalyst Internship\Python-DataProcessing\analysis_results\task_04_avg_rating_by_city.csv')

# Visualization - Top 15 cities by average rating (min 10 restaurants for reliability)
min_count = 10
reliable_cities = city_stats[city_stats['Restaurant_Count'] >= min_count].head(15)

plt.figure(figsize=(12, 8))
ax = sns.barplot(x=reliable_cities['Average_Rating'], y=reliable_cities.index, palette='RdYlGn', hue=reliable_cities.index, legend=False)
plt.title(f'Average Rating by City (Min {min_count} Restaurants) - Top 15', fontsize=14, fontweight='bold')
plt.xlabel('Average Aggregate Rating', fontsize=12)
plt.ylabel('City', fontsize=12)
plt.xlim(0, 5)
for i, (rating, count) in enumerate(zip(reliable_cities['Average_Rating'], reliable_cities['Restaurant_Count'])):
    ax.text(rating + 0.02, i, f'{rating:.2f} (n={count})', va='center', fontweight='bold', fontsize=9)
plt.tight_layout()
plt.savefig(r'D:\sem 7\InternShips\CogniFyz-DataAnalyst Internship\Python-DataProcessing\analysis_results\task_04_avg_rating_by_city.png', dpi=300, bbox_inches='tight')
plt.close()

print("Task 4 Complete: Average rating by city")
print("Top 15 cities by average rating (min 10 restaurants):")
for idx, row in reliable_cities.iterrows():
    print(f"  {idx}: {row['Average_Rating']:.2f} (n={int(row['Restaurant_Count'])})")