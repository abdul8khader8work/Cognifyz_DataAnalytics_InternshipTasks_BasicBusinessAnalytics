import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

# Set style
sns.set_style("whitegrid")
plt.rcParams['figure.figsize'] = (10, 6)

# Load data
df = pd.read_csv(r'D:\sem 7\InternShips\CogniFyz-DataAnalyst Internship\Dataset.csv')

# Task 9: Compare average ratings with vs without online delivery
# Filter out 0 ratings (unrated)
df_rated = df[df['Aggregate rating'] > 0].copy()

# Group by online delivery
rating_by_delivery = df_rated.groupby('Has Online delivery')['Aggregate rating'].agg(['mean', 'count', 'std']).round(3)

# Save results
rating_by_delivery.to_csv(r'D:\sem 7\InternShips\CogniFyz-DataAnalyst Internship\Python-DataProcessing\analysis_results\task_09_rating_by_delivery.csv')

# Visualization
plt.figure(figsize=(10, 6))
ax = sns.barplot(x=rating_by_delivery.index, y=rating_by_delivery['mean'], palette=['#ff6b6b', '#51cf66'], hue=rating_by_delivery.index, legend=False)
plt.title('Average Rating: Restaurants With vs Without Online Delivery', fontsize=14, fontweight='bold')
plt.xlabel('Online Delivery Available', fontsize=12)
plt.ylabel('Average Aggregate Rating', fontsize=12)
plt.ylim(0, 5)
for i, (mean_val, count) in enumerate(zip(rating_by_delivery['mean'], rating_by_delivery['count'])):
    ax.text(i, mean_val + 0.05, f'{mean_val:.2f} (n={count})', ha='center', fontweight='bold')
plt.tight_layout()
plt.savefig(r'D:\sem 7\InternShips\CogniFyz-DataAnalyst Internship\Python-DataProcessing\analysis_results\task_09_rating_by_delivery.png', dpi=300, bbox_inches='tight')
plt.close()

# Box plot for distribution comparison
plt.figure(figsize=(10, 6))
sns.boxplot(data=df_rated, x='Has Online delivery', y='Aggregate rating', palette=['#ff6b6b', '#51cf66'], hue='Has Online delivery', legend=False)
plt.title('Rating Distribution: With vs Without Online Delivery', fontsize=14, fontweight='bold')
plt.xlabel('Online Delivery Available', fontsize=12)
plt.ylabel('Aggregate Rating', fontsize=12)
plt.tight_layout()
plt.savefig(r'D:\sem 7\InternShips\CogniFyz-DataAnalyst Internship\Python-DataProcessing\analysis_results\task_09_rating_by_delivery_box.png', dpi=300, bbox_inches='tight')
plt.close()

print("Task 9 Complete: Rating comparison by online delivery")
print(rating_by_delivery)