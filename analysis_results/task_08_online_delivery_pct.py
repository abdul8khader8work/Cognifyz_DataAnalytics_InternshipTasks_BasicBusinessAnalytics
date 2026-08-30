import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

# Set style
sns.set_style("whitegrid")
plt.rcParams['figure.figsize'] = (8, 6)

# Load data
df = pd.read_csv(r'D:\sem 7\InternShips\CogniFyz-DataAnalyst Internship\Dataset.csv')

# Task 8: Percentage of restaurants offering online delivery
delivery_counts = df['Has Online delivery'].value_counts()
delivery_pct = (df['Has Online delivery'].value_counts(normalize=True) * 100)

# Save results
delivery_pct.to_csv(r'D:\sem 7\InternShips\CogniFyz-DataAnalyst Internship\Python-DataProcessing\analysis_results\task_08_online_delivery_pct.csv', header=['Percentage'])

# Visualization
plt.figure(figsize=(8, 6))
ax = sns.barplot(x=delivery_pct.index, y=delivery_pct.values, palette=['#ff6b6b', '#51cf66'], hue=delivery_pct.index, legend=False)
plt.title('Percentage of Restaurants Offering Online Delivery', fontsize=14, fontweight='bold')
plt.xlabel('Online Delivery Available', fontsize=12)
plt.ylabel('Percentage of Restaurants (%)', fontsize=12)
for i, v in enumerate(delivery_pct.values):
    ax.text(i, v + 1, f'{v:.1f}%', ha='center', fontweight='bold')
plt.tight_layout()
plt.savefig(r'D:\sem 7\InternShips\CogniFyz-DataAnalyst Internship\Python-DataProcessing\analysis_results\task_08_online_delivery_pct.png', dpi=300, bbox_inches='tight')
plt.close()

print("Task 8 Complete: Online delivery percentage")
print(delivery_pct)