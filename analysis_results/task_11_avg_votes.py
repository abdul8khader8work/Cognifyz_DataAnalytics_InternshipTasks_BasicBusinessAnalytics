import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

# Set style
sns.set_style("whitegrid")
plt.rcParams['figure.figsize'] = (10, 6)

# Load data
df = pd.read_csv(r'D:\sem 7\InternShips\CogniFyz-DataAnalyst Internship\Dataset.csv')

# Task 11: Average number of votes received by restaurants
# Overall average votes
avg_votes = df['Votes'].mean()
median_votes = df['Votes'].median()
total_votes = df['Votes'].sum()

# By rating status (rated vs unrated)
df_rated = df[df['Aggregate rating'] > 0]
df_unrated = df[df['Aggregate rating'] == 0]

avg_votes_rated = df_rated['Votes'].mean()
avg_votes_unrated = df_unrated['Votes'].mean()

# Save results
result = pd.DataFrame({
    'Metric': ['Overall Mean', 'Overall Median', 'Total Votes', 'Rated Mean', 'Unrated Mean'],
    'Value': [avg_votes, median_votes, total_votes, avg_votes_rated, avg_votes_unrated]
})
result.to_csv(r'D:\sem 7\InternShips\CogniFyz-DataAnalyst Internship\Python-DataProcessing\analysis_results\task_11_avg_votes.csv', index=False)

# Visualization - Vote distribution (log scale due to skew)
plt.figure(figsize=(12, 5))

plt.subplot(1, 2, 1)
plt.hist(df['Votes'], bins=50, edgecolor='black', color='steelblue', alpha=0.7)
plt.title('Distribution of Votes (Linear Scale)', fontsize=12, fontweight='bold')
plt.xlabel('Number of Votes', fontsize=10)
plt.ylabel('Frequency', fontsize=10)

plt.subplot(1, 2, 2)
plt.hist(df['Votes'], bins=50, edgecolor='black', color='steelblue', alpha=0.7)
plt.yscale('log')
plt.title('Distribution of Votes (Log Scale)', fontsize=12, fontweight='bold')
plt.xlabel('Number of Votes', fontsize=10)
plt.ylabel('Frequency (Log)', fontsize=10)

plt.tight_layout()
plt.savefig(r'D:\sem 7\InternShips\CogniFyz-DataAnalyst Internship\Python-DataProcessing\analysis_results\task_11_votes_distribution.png', dpi=300, bbox_inches='tight')
plt.close()

# Box plot by rating
plt.figure(figsize=(10, 6))
df_rated_copy = df_rated.copy()
df_rated_copy['Rating_Range'] = pd.cut(df_rated_copy['Aggregate rating'], 
                                        bins=[0, 1.5, 2.5, 3.5, 4.5, 5.0],
                                        labels=['Poor', 'Below Avg', 'Average', 'Good', 'Excellent'])
sns.boxplot(data=df_rated_copy, x='Rating_Range', y='Votes', palette='RdYlGn', hue='Rating_Range', legend=False)
plt.title('Votes Distribution by Rating Range', fontsize=14, fontweight='bold')
plt.xlabel('Rating Range', fontsize=12)
plt.ylabel('Number of Votes (Log Scale)', fontsize=12)
plt.yscale('log')
plt.tight_layout()
plt.savefig(r'D:\sem 7\InternShips\CogniFyz-DataAnalyst Internship\Python-DataProcessing\analysis_results\task_11_votes_by_rating.png', dpi=300, bbox_inches='tight')
plt.close()

print("Task 11 Complete: Average votes")
print(f"Overall Mean: {avg_votes:.1f}")
print(f"Overall Median: {median_votes:.1f}")
print(f"Total Votes: {total_votes:,}")
print(f"Rated Restaurants Mean Votes: {avg_votes_rated:.1f}")
print(f"Unrated Restaurants Mean Votes: {avg_votes_unrated:.1f}")