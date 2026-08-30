import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

# Set style
sns.set_style("whitegrid")
plt.rcParams['figure.figsize'] = (12, 8)

# Load data
df = pd.read_csv(r'D:\sem 7\InternShips\CogniFyz-DataAnalyst Internship\Dataset.csv')

# Task 17: Analyze ratings and popularity of restaurant chains
# Identify chains (same name, multiple outlets)
chain_names = df.groupby('Restaurant Name')['Restaurant ID'].nunique()
chain_names = chain_names[chain_names > 1].index.tolist()

df_chains = df[df['Restaurant Name'].isin(chain_names)].copy()
df_non_chains = df[~df['Restaurant Name'].isin(chain_names)].copy()

# Filter rated
df_chains_rated = df_chains[df_chains['Aggregate rating'] > 0]
df_non_chains_rated = df_non_chains[df_non_chains['Aggregate rating'] > 0]

# Overall chain vs non-chain comparison
chain_avg_rating = df_chains_rated['Aggregate rating'].mean()
non_chain_avg_rating = df_non_chains_rated['Aggregate rating'].mean()
chain_avg_votes = df_chains_rated['Votes'].mean()
non_chain_avg_votes = df_non_chains_rated['Votes'].mean()

# Per-chain stats (min 5 outlets for reliability)
min_outlets = 5
chain_stats = df_chains_rated.groupby('Restaurant Name').agg(
    Outlets=('Restaurant ID', 'nunique'),
    Avg_Rating=('Aggregate rating', 'mean'),
    Avg_Votes=('Votes', 'mean'),
    Total_Votes=('Votes', 'sum'),
    Std_Rating=('Aggregate rating', 'std')
).query(f'Outlets >= {min_outlets}').sort_values('Avg_Rating', ascending=False)

# Save results
chain_stats.to_csv(r'D:\sem 7\InternShips\CogniFyz-DataAnalyst Internship\Python-DataProcessing\analysis_results\task_17_chain_ratings.csv')

# Top 15 and bottom 15 chains by rating
top_chains = chain_stats.head(15)
bottom_chains = chain_stats.tail(15)

# Visualization - Top chains by rating
plt.figure(figsize=(12, 8))
ax = sns.barplot(x=top_chains['Avg_Rating'], y=top_chains.index, palette='RdYlGn', hue=top_chains.index, legend=False)
plt.title(f'Top 15 Chains by Average Rating (Min {min_outlets} Outlets)', fontsize=14, fontweight='bold')
plt.xlabel('Average Rating', fontsize=12)
plt.ylabel('Chain Name', fontsize=12)
plt.xlim(0, 5)
for i, (rating, outlets, votes) in enumerate(zip(top_chains['Avg_Rating'], top_chains['Outlets'], top_chains['Avg_Votes'])):
    ax.text(rating + 0.02, i, f'{rating:.2f} (n={int(outlets)}, avg votes={votes:.0f})', va='center', fontweight='bold', fontsize=8)
plt.tight_layout()
plt.savefig(r'D:\sem 7\InternShips\CogniFyz-DataAnalyst Internship\Python-DataProcessing\analysis_results\task_17_top_chain_ratings.png', dpi=300, bbox_inches='tight')
plt.close()

# Visualization - Bottom chains by rating
plt.figure(figsize=(12, 8))
ax = sns.barplot(x=bottom_chains['Avg_Rating'], y=bottom_chains.index, palette='RdYlGn_r', hue=bottom_chains.index, legend=False)
plt.title(f'Bottom 15 Chains by Average Rating (Min {min_outlets} Outlets)', fontsize=14, fontweight='bold')
plt.xlabel('Average Rating', fontsize=12)
plt.ylabel('Chain Name', fontsize=12)
plt.xlim(0, 5)
for i, (rating, outlets, votes) in enumerate(zip(bottom_chains['Avg_Rating'], bottom_chains['Outlets'], bottom_chains['Avg_Votes'])):
    ax.text(rating + 0.02, i, f'{rating:.2f} (n={int(outlets)}, avg votes={votes:.0f})', va='center', fontweight='bold', fontsize=8)
plt.tight_layout()
plt.savefig(r'D:\sem 7\InternShips\CogniFyz-DataAnalyst Internship\Python-DataProcessing\analysis_results\task_17_bottom_chain_ratings.png', dpi=300, bbox_inches='tight')
plt.close()

# Chain vs non-chain comparison plot
plt.figure(figsize=(10, 6))
comparison_data = pd.DataFrame({
    'Type': ['Chains', 'Non-Chains'],
    'Avg_Rating': [chain_avg_rating, non_chain_avg_rating],
    'Avg_Votes': [chain_avg_votes, non_chain_avg_votes],
    'Count': [len(df_chains_rated), len(df_non_chains_rated)]
})

fig, axes = plt.subplots(1, 2, figsize=(14, 6))
sns.barplot(data=comparison_data, x='Type', y='Avg_Rating', palette=['#4ecdc4', '#ff6b6b'], ax=axes[0])
axes[0].set_title('Average Rating: Chains vs Non-Chains', fontweight='bold')
axes[0].set_ylabel('Average Rating')
axes[0].set_ylim(0, 5)
for i, (val, cnt) in enumerate(zip(comparison_data['Avg_Rating'], comparison_data['Count'])):
    axes[0].text(i, val + 0.05, f'{val:.2f} (n={cnt})', ha='center', fontweight='bold')

sns.barplot(data=comparison_data, x='Type', y='Avg_Votes', palette=['#4ecdc4', '#ff6b6b'], ax=axes[1])
axes[1].set_title('Average Votes: Chains vs Non-Chains', fontweight='bold')
axes[1].set_ylabel('Average Votes')
for i, (val, cnt) in enumerate(zip(comparison_data['Avg_Votes'], comparison_data['Count'])):
    axes[1].text(i, val + 5, f'{val:.0f} (n={cnt})', ha='center', fontweight='bold')

plt.tight_layout()
plt.savefig(r'D:\sem 7\InternShips\CogniFyz-DataAnalyst Internship\Python-DataProcessing\analysis_results\task_17_chain_vs_nonchain.png', dpi=300, bbox_inches='tight')
plt.close()

print("Task 17 Complete: Chain ratings analysis")
print(f"Chains (rated): {len(df_chains_rated)} restaurants, Avg Rating: {chain_avg_rating:.3f}, Avg Votes: {chain_avg_votes:.1f}")
print(f"Non-Chains (rated): {len(df_non_chains_rated)} restaurants, Avg Rating: {non_chain_avg_rating:.3f}, Avg Votes: {non_chain_avg_votes:.1f}")
print(f"\nTotal chains with >={min_outlets} outlets: {len(chain_stats)}")
print("\nTop 10 Chains by Rating:")
for name, row in top_chains.head(10).iterrows():
    print(f"  {name}: {row['Avg_Rating']:.2f} (outlets={int(row['Outlets'])}, avg votes={row['Avg_Votes']:.0f})")
print("\nBottom 10 Chains by Rating:")
for name, row in bottom_chains.head(10).iterrows():
    print(f"  {name}: {row['Avg_Rating']:.2f} (outlets={int(row['Outlets'])}, avg votes={row['Avg_Votes']:.0f})")