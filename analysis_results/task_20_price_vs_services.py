import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

# Set style
sns.set_style("whitegrid")
plt.rcParams['figure.figsize'] = (14, 10)

# Load data
df = pd.read_csv(r'D:\sem 7\InternShips\CogniFyz-DataAnalyst Internship\Dataset.csv')

# Task 20: Relationship between price range and online delivery / table booking
# Clean service columns
df['Has Online delivery'] = df['Has Online delivery'].str.strip().str.lower()
df['Has Table booking'] = df['Has Table booking'].str.strip().str.lower()

# Cross-tabulation: Price range vs Online Delivery
delivery_by_price = pd.crosstab(df['Price range'], df['Has Online delivery'], normalize='index') * 100
booking_by_price = pd.crosstab(df['Price range'], df['Has Table booking'], normalize='index') * 100

# Count tables
delivery_counts = pd.crosstab(df['Price range'], df['Has Online delivery'])
booking_counts = pd.crosstab(df['Price range'], df['Has Table booking'])

# Save results
delivery_by_price.to_csv(r'D:\sem 7\InternShips\CogniFyz-DataAnalyst Internship\Python-DataProcessing\analysis_results\task_20_delivery_by_price.csv')
booking_by_price.to_csv(r'D:\sem 7\InternShips\CogniFyz-DataAnalyst Internship\Python-DataProcessing\analysis_results\task_20_booking_by_price.csv')

# Visualization - Online Delivery by Price Range
fig, axes = plt.subplots(2, 2, figsize=(14, 10))

# Stacked bar - Delivery
delivery_by_price.plot(kind='bar', stacked=True, ax=axes[0,0], color=['#ff6b6b', '#51cf66'])
axes[0,0].set_title('Online Delivery Availability by Price Range', fontweight='bold', fontsize=12)
axes[0,0].set_xlabel('Price Range')
axes[0,0].set_ylabel('Percentage (%)')
axes[0,0].legend(title='Online Delivery', labels=['No', 'Yes'])
axes[0,0].tick_params(axis='x', rotation=0)

# Stacked bar - Table Booking
booking_by_price.plot(kind='bar', stacked=True, ax=axes[0,1], color=['#ff6b6b', '#51cf66'])
axes[0,1].set_title('Table Booking Availability by Price Range', fontweight='bold', fontsize=12)
axes[0,1].set_xlabel('Price Range')
axes[0,1].set_ylabel('Percentage (%)')
axes[0,1].legend(title='Table Booking', labels=['No', 'Yes'])
axes[0,1].tick_params(axis='x', rotation=0)

# Grouped bar - Delivery
delivery_pct_yes = delivery_by_price['yes'] if 'yes' in delivery_by_price.columns else delivery_by_price['Yes']
delivery_pct_yes.plot(kind='bar', ax=axes[1,0], color='steelblue', edgecolor='black')
axes[1,0].set_title('% Offering Online Delivery by Price Range', fontweight='bold', fontsize=12)
axes[1,0].set_xlabel('Price Range')
axes[1,0].set_ylabel('Percentage (%)')
axes[1,0].tick_params(axis='x', rotation=0)
for i, v in enumerate(delivery_pct_yes):
    axes[1,0].text(i, v + 1, f'{v:.1f}%', ha='center', fontweight='bold')

# Grouped bar - Table Booking
booking_pct_yes = booking_by_price['yes'] if 'yes' in booking_by_price.columns else booking_by_price['Yes']
booking_pct_yes.plot(kind='bar', ax=axes[1,1], color='coral', edgecolor='black')
axes[1,1].set_title('% Offering Table Booking by Price Range', fontweight='bold', fontsize=12)
axes[1,1].set_xlabel('Price Range')
axes[1,1].set_ylabel('Percentage (%)')
axes[1,1].tick_params(axis='x', rotation=0)
for i, v in enumerate(booking_pct_yes):
    axes[1,1].text(i, v + 1, f'{v:.1f}%', ha='center', fontweight='bold')

plt.tight_layout()
plt.savefig(r'D:\sem 7\InternShips\CogniFyz-DataAnalyst Internship\Python-DataProcessing\analysis_results\task_20_price_vs_services.png', dpi=300, bbox_inches='tight')
plt.close()

# Statistical test - Chi-square for independence
from scipy.stats import chi2_contingency

chi2_del, p_del, dof_del, exp_del = chi2_contingency(delivery_counts)
chi2_book, p_book, dof_book, exp_book = chi2_contingency(booking_counts)

print("Task 20 Complete: Price range vs Services")
print("\nOnline Delivery by Price Range (%):")
print(delivery_by_price.round(1))
print("\nTable Booking by Price Range (%):")
print(booking_by_price.round(1))
print(f"\nChi-square (Delivery): chi2={chi2_del:.1f}, p={p_del:.2e}")
print(f"Chi-square (Booking): chi2={chi2_book:.1f}, p={p_book:.2e}")

# Print key insights
print("\n--- KEY INSIGHTS ---")
for pr in sorted(df['Price range'].unique()):
    d_yes = delivery_pct_yes.get(pr, 0)
    b_yes = booking_pct_yes.get(pr, 0)
    print(f"Price Range {pr}: Online Delivery={d_yes:.1f}%, Table Booking={b_yes:.1f}%")