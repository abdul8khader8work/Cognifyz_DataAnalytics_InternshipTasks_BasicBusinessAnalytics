import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os
import numpy as np

# Set style
sns.set_style("whitegrid")
plt.rcParams['figure.figsize'] = (12, 10)

# Load data
df = pd.read_csv(r'D:\sem 7\InternShips\CogniFyz-DataAnalyst Internship\Dataset.csv')

# Task 15: Identify patterns/clusters in restaurant locations
# Filter valid coordinates
df_map = df[(df['Longitude'] != 0) & (df['Latitude'] != 0) & 
            df['Longitude'].notna() & df['Latitude'].notna()].copy()

# Focus on Delhi NCR (where 81.7% of data lies)
delhi_lat_min, delhi_lat_max = 28.4, 28.9
delhi_lon_min, delhi_lon_max = 76.8, 77.4
df_delhi = df_map[(df_map['Latitude'] >= delhi_lat_min) & (df_map['Latitude'] <= delhi_lat_max) &
                  (df_map['Longitude'] >= delhi_lon_min) & (df_map['Longitude'] <= delhi_lon_max)].copy()

print(f"Delhi NCR restaurants: {len(df_delhi)}")

# 2D Histogram / Heatmap of density
plt.figure(figsize=(14, 10))
plt.hist2d(df_delhi['Longitude'], df_delhi['Latitude'], bins=80, cmap='hot', cmin=1)
plt.colorbar(label='Restaurant Count')
plt.title('Restaurant Density Heatmap - Delhi NCR', fontsize=16, fontweight='bold')
plt.xlabel('Longitude', fontsize=12)
plt.ylabel('Latitude', fontsize=12)
plt.tight_layout()
plt.savefig(r'D:\sem 7\InternShips\CogniFyz-DataAnalyst Internship\Python-DataProcessing\analysis_results\task_15_density_heatmap.png', dpi=300, bbox_inches='tight')
plt.close()

# KDE plot for smooth density
plt.figure(figsize=(14, 10))
sns.kdeplot(data=df_delhi, x='Longitude', y='Latitude', fill=True, cmap='hot', thresh=0.05, levels=20)
plt.title('Restaurant Density (KDE) - Delhi NCR', fontsize=16, fontweight='bold')
plt.xlabel('Longitude', fontsize=12)
plt.ylabel('Latitude', fontsize=12)
plt.tight_layout()
plt.savefig(r'D:\sem 7\InternShips\CogniFyz-DataAnalyst Internship\Python-DataProcessing\analysis_results\task_15_density_kde.png', dpi=300, bbox_inches='tight')
plt.close()

# Cluster by locality - top localities
locality_counts = df_delhi['Locality'].value_counts()
top_localities = locality_counts.head(20)

plt.figure(figsize=(12, 8))
ax = sns.barplot(x=top_localities.values, y=top_localities.index, palette='viridis', hue=top_localities.index, legend=False)
plt.title('Top 20 Localities by Restaurant Count - Delhi NCR', fontsize=14, fontweight='bold')
plt.xlabel('Number of Restaurants', fontsize=12)
plt.ylabel('Locality', fontsize=12)
for i, v in enumerate(top_localities.values):
    ax.text(v + 5, i, str(v), va='center', fontweight='bold')
plt.tight_layout()
plt.savefig(r'D:\sem 7\InternShips\CogniFyz-DataAnalyst Internship\Python-DataProcessing\analysis_results\task_15_top_localities.png', dpi=300, bbox_inches='tight')
plt.close()

# Average rating by locality (min 20 restaurants)
locality_stats = df_delhi[df_delhi['Aggregate rating'] > 0].groupby('Locality').agg(
    Avg_Rating=('Aggregate rating', 'mean'),
    Count=('Aggregate rating', 'count')
).query('Count >= 20').sort_values('Avg_Rating', ascending=False)

top_rated_localities = locality_stats.head(15)
bottom_rated_localities = locality_stats.tail(15)

# Visualization - Top rated localities
plt.figure(figsize=(10, 8))
ax = sns.barplot(x=top_rated_localities['Avg_Rating'], y=top_rated_localities.index, palette='RdYlGn', hue=top_rated_localities.index, legend=False)
plt.title('Top 15 Localities by Average Rating (Min 20 Restaurants)', fontsize=14, fontweight='bold')
plt.xlabel('Average Rating', fontsize=12)
plt.ylabel('Locality', fontsize=12)
plt.xlim(0, 5)
for i, (rating, count) in enumerate(zip(top_rated_localities['Avg_Rating'], top_rated_localities['Count'])):
    ax.text(rating + 0.02, i, f'{rating:.2f} (n={count})', va='center', fontweight='bold', fontsize=9)
plt.tight_layout()
plt.savefig(r'D:\sem 7\InternShips\CogniFyz-DataAnalyst Internship\Python-DataProcessing\analysis_results\task_15_top_rated_localities.png', dpi=300, bbox_inches='tight')
plt.close()

# Price range by locality
locality_price = df_delhi.groupby('Locality').agg(
    Avg_Price=('Price range', 'mean'),
    Count=('Price range', 'count')
).query('Count >= 20').sort_values('Avg_Price', ascending=False)

plt.figure(figsize=(10, 8))
ax = sns.barplot(x=locality_price.head(15)['Avg_Price'], y=locality_price.head(15).index, palette='Blues_d', hue=locality_price.head(15).index, legend=False)
plt.title('Top 15 Localities by Average Price Range (Min 20 Restaurants)', fontsize=14, fontweight='bold')
plt.xlabel('Average Price Range', fontsize=12)
plt.ylabel('Locality', fontsize=12)
for i, (price, count) in enumerate(zip(locality_price.head(15)['Avg_Price'], locality_price.head(15)['Count'])):
    ax.text(price + 0.01, i, f'{price:.2f} (n={count})', va='center', fontweight='bold', fontsize=9)
plt.tight_layout()
plt.savefig(r'D:\sem 7\InternShips\CogniFyz-DataAnalyst Internship\Python-DataProcessing\analysis_results\task_15_locality_price.png', dpi=300, bbox_inches='tight')
plt.close()

# Save locality stats
locality_stats.to_csv(r'D:\sem 7\InternShips\CogniFyz-DataAnalyst Internship\Python-DataProcessing\analysis_results\task_15_locality_stats.csv')

print("Task 15 Complete: Restaurant clusters identified")
print("\nTop 10 Localities by Count:")
for loc, count in top_localities.head(10).items():
    print(f"  {loc}: {count}")

print("\nTop 10 Localities by Avg Rating (min 20):")
for loc, row in top_rated_localities.head(10).iterrows():
    print(f"  {loc}: {row['Avg_Rating']:.2f} (n={int(row['Count'])})")

print("\nTop 10 Localities by Avg Price (min 20):")
for loc, row in locality_price.head(10).iterrows():
    print(f"  {loc}: {row['Avg_Price']:.2f} (n={int(row['Count'])})")