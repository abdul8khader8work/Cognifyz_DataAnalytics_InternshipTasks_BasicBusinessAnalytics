import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

# Set style
sns.set_style("whitegrid")
plt.rcParams['figure.figsize'] = (12, 8)

# Load data
df = pd.read_csv(r'D:\sem 7\InternShips\CogniFyz-DataAnalyst Internship\Dataset.csv')

# Task 16: Identify restaurant chains
# A chain = same restaurant name appears in multiple locations (different Restaurant IDs)
name_counts = df.groupby('Restaurant Name').agg(
    Count=('Restaurant ID', 'nunique'),
    Cities=('City', lambda x: ', '.join(x.unique()[:5])),
    Countries=('Country Code', lambda x: ', '.join(map(str, x.unique())))
).sort_values('Count', ascending=False)

# Filter for names appearing more than once
chains = name_counts[name_counts['Count'] > 1].copy()

# Also check for potential chains with slight name variations (fuzzy matching not done here, just exact)
# Save results
chains.to_csv(r'D:\sem 7\InternShips\CogniFyz-DataAnalyst Internship\Python-DataProcessing\analysis_results\task_16_restaurant_chains.csv')

# Top 20 chains
top_20_chains = chains.head(20)

# Visualization
plt.figure(figsize=(12, 8))
ax = sns.barplot(x=top_20_chains['Count'], y=top_20_chains.index, palette='viridis', hue=top_20_chains.index, legend=False)
plt.title('Top 20 Restaurant Chains by Outlet Count', fontsize=14, fontweight='bold')
plt.xlabel('Number of Outlets', fontsize=12)
plt.ylabel('Restaurant Name', fontsize=12)
for i, v in enumerate(top_20_chains['Count']):
    ax.text(v + 0.2, i, str(v), va='center', fontweight='bold')
plt.tight_layout()
plt.savefig(r'D:\sem 7\InternShips\CogniFyz-DataAnalyst Internship\Python-DataProcessing\analysis_results\task_16_restaurant_chains.png', dpi=300, bbox_inches='tight')
plt.close()

print("Task 16 Complete: Restaurant chains identified")
print(f"Total potential chains (exact name match, >1 outlet): {len(chains)}")
print(f"Total outlets in chains: {chains['Count'].sum()}")
print("\nTop 20 Chains:")
for name, row in top_20_chains.iterrows():
    print(f"  {name}: {int(row['Count'])} outlets | Cities: {row['Cities']}")