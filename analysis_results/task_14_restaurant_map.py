import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

# Set style
sns.set_style("whitegrid")
plt.rcParams['figure.figsize'] = (12, 10)

# Load data
df = pd.read_csv(r'D:\sem 7\InternShips\CogniFyz-DataAnalyst Internship\Dataset.csv')

# Task 14: Plot restaurant locations on a map
# Check coordinate ranges
print("Longitude range:", df['Longitude'].min(), "to", df['Longitude'].max())
print("Latitude range:", df['Latitude'].min(), "to", df['Latitude'].max())

# Filter out invalid coordinates (0,0 or null)
df_map = df[(df['Longitude'] != 0) & (df['Latitude'] != 0) & 
            df['Longitude'].notna() & df['Latitude'].notna()].copy()

print(f"Restaurants with valid coordinates: {len(df_map)}")

# Color by rating (only rated)
df_rated = df_map[df_map['Aggregate rating'] > 0].copy()

# Scatter plot - all restaurants
plt.figure(figsize=(14, 10))
scatter = plt.scatter(df_map['Longitude'], df_map['Latitude'], 
                      c='steelblue', alpha=0.5, s=5, edgecolors='none')
plt.title('Restaurant Locations (All)', fontsize=16, fontweight='bold')
plt.xlabel('Longitude', fontsize=12)
plt.ylabel('Latitude', fontsize=12)
plt.grid(True, alpha=0.3)
plt.tight_layout()
plt.savefig(r'D:\sem 7\InternShips\CogniFyz-DataAnalyst Internship\Python-DataProcessing\analysis_results\task_14_restaurant_map_all.png', dpi=300, bbox_inches='tight')
plt.close()

# Scatter plot - colored by rating
plt.figure(figsize=(14, 10))
scatter = plt.scatter(df_rated['Longitude'], df_rated['Latitude'], 
                      c=df_rated['Aggregate rating'], cmap='RdYlGn', 
                      alpha=0.6, s=10, edgecolors='none', vmin=1, vmax=5)
plt.colorbar(scatter, label='Aggregate Rating')
plt.title('Restaurant Locations Colored by Rating', fontsize=16, fontweight='bold')
plt.xlabel('Longitude', fontsize=12)
plt.ylabel('Latitude', fontsize=12)
plt.grid(True, alpha=0.3)
plt.tight_layout()
plt.savefig(r'D:\sem 7\InternShips\CogniFyz-DataAnalyst Internship\Python-DataProcessing\analysis_results\task_14_restaurant_map_rating.png', dpi=300, bbox_inches='tight')
plt.close()

# Scatter plot - colored by price range
plt.figure(figsize=(14, 10))
scatter = plt.scatter(df_map['Longitude'], df_map['Latitude'], 
                      c=df_map['Price range'], cmap='viridis', 
                      alpha=0.6, s=10, edgecolors='none')
plt.colorbar(scatter, label='Price Range')
plt.title('Restaurant Locations Colored by Price Range', fontsize=16, fontweight='bold')
plt.xlabel('Longitude', fontsize=12)
plt.ylabel('Latitude', fontsize=12)
plt.grid(True, alpha=0.3)
plt.tight_layout()
plt.savefig(r'D:\sem 7\InternShips\CogniFyz-DataAnalyst Internship\Python-DataProcessing\analysis_results\task_14_restaurant_map_price.png', dpi=300, bbox_inches='tight')
plt.close()

# Zoom into Delhi NCR area (most data)
delhi_lat_min, delhi_lat_max = 28.4, 28.9
delhi_lon_min, delhi_lon_max = 76.8, 77.4
df_delhi = df_map[(df_map['Latitude'] >= delhi_lat_min) & (df_map['Latitude'] <= delhi_lat_max) &
                  (df_map['Longitude'] >= delhi_lon_min) & (df_map['Longitude'] <= delhi_lon_max)]

plt.figure(figsize=(14, 10))
scatter = plt.scatter(df_delhi['Longitude'], df_delhi['Latitude'], 
                      c=df_delhi['Aggregate rating'], cmap='RdYlGn', 
                      alpha=0.7, s=15, edgecolors='none', vmin=1, vmax=5)
plt.colorbar(scatter, label='Aggregate Rating')
plt.title('Restaurant Locations - Delhi NCR (Zoomed)', fontsize=16, fontweight='bold')
plt.xlabel('Longitude', fontsize=12)
plt.ylabel('Latitude', fontsize=12)
plt.grid(True, alpha=0.3)
plt.tight_layout()
plt.savefig(r'D:\sem 7\InternShips\CogniFyz-DataAnalyst Internship\Python-DataProcessing\analysis_results\task_14_restaurant_map_delhi.png', dpi=300, bbox_inches='tight')
plt.close()

# Save coordinate data
df_map[['Restaurant ID', 'Restaurant Name', 'City', 'Longitude', 'Latitude', 'Aggregate rating', 'Price range']].to_csv(
    r'D:\sem 7\InternShips\CogniFyz-DataAnalyst Internship\Python-DataProcessing\analysis_results\task_14_restaurant_coordinates.csv', index=False)

print("Task 14 Complete: Restaurant location maps saved")
print(f"Valid coordinates: {len(df_map)} restaurants")
print(f"Rated with coordinates: {len(df_rated)} restaurants")
print(f"Delhi NCR zoom: {len(df_delhi)} restaurants")