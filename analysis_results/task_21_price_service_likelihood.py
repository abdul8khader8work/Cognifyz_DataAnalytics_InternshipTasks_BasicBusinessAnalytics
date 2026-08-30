import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os
from scipy.stats import chi2_contingency

# Set style
sns.set_style("whitegrid")
plt.rcParams['figure.figsize'] = (12, 8)

# Load data
df = pd.read_csv(r'D:\sem 7\InternShips\CogniFyz-DataAnalyst Internship\Dataset.csv')

# Task 21: Are higher-priced restaurants more likely to offer these services?
# Clean service columns
df['Has Online delivery'] = df['Has Online delivery'].str.strip().str.lower()
df['Has Table booking'] = df['Has Table booking'].str.strip().str.lower()

# Binary indicators
df['Delivery_Yes'] = (df['Has Online delivery'] == 'yes').astype(int)
df['Booking_Yes'] = (df['Has Table booking'] == 'yes').astype(int)

# Correlation analysis
corr_delivery = df['Price range'].corr(df['Delivery_Yes'])
corr_booking = df['Price range'].corr(df['Booking_Yes'])

# Logistic regression-like analysis: probability of service by price range
delivery_by_price = df.groupby('Price range')['Delivery_Yes'].mean() * 100
booking_by_price = df.groupby('Price range')['Booking_Yes'].mean() * 100

# Also check with average cost for two
cost_delivery = df.groupby('Has Online delivery')['Average Cost for two'].mean()
cost_booking = df.groupby('Has Table booking')['Average Cost for two'].mean()

# Save results
results = pd.DataFrame({
    'Price_Range': delivery_by_price.index,
    'Delivery_Pct': delivery_by_price.values,
    'Booking_Pct': booking_by_price.values
})
results.to_csv(r'D:\sem 7\InternShips\CogniFyz-DataAnalyst Internship\Python-DataProcessing\analysis_results\task_21_price_service_likelihood.csv', index=False)

# Visualization
fig, axes = plt.subplots(2, 2, figsize=(14, 10))

# Line plot - Delivery
axes[0,0].plot(delivery_by_price.index, delivery_by_price.values, 'o-', color='steelblue', linewidth=2, markersize=10)
axes[0,0].set_title('Online Delivery Likelihood by Price Range', fontweight='bold', fontsize=12)
axes[0,0].set_xlabel('Price Range')
axes[0,0].set_ylabel('Probability (%)')
axes[0,0].set_xticks([1, 2, 3, 4])
axes[0,0].grid(True, alpha=0.3)
for x, y in zip(delivery_by_price.index, delivery_by_price.values):
    axes[0,0].annotate(f'{y:.1f}%', (x, y), textcoords="offset points", xytext=(0,10), ha='center', fontweight='bold')

# Line plot - Booking
axes[0,1].plot(booking_by_price.index, booking_by_price.values, 'o-', color='coral', linewidth=2, markersize=10)
axes[0,1].set_title('Table Booking Likelihood by Price Range', fontweight='bold', fontsize=12)
axes[0,1].set_xlabel('Price Range')
axes[0,1].set_ylabel('Probability (%)')
axes[0,1].set_xticks([1, 2, 3, 4])
axes[0,1].grid(True, alpha=0.3)
for x, y in zip(booking_by_price.index, booking_by_price.values):
    axes[0,1].annotate(f'{y:.1f}%', (x, y), textcoords="offset points", xytext=(0,10), ha='center', fontweight='bold')

# Box plot - Average cost by delivery
df_del_yes = df[df['Delivery_Yes'] == 1]['Average Cost for two']
df_del_no = df[df['Delivery_Yes'] == 0]['Average Cost for two']
axes[1,0].boxplot([df_del_no, df_del_yes], labels=['No Delivery', 'Delivery'], patch_artist=True,
                  boxprops=dict(facecolor='lightcoral'), medianprops=dict(color='red'))
axes[1,0].set_title('Average Cost for Two: Delivery vs No Delivery', fontweight='bold', fontsize=12)
axes[1,0].set_ylabel('Average Cost for Two')

# Box plot - Average cost by booking
df_book_yes = df[df['Booking_Yes'] == 1]['Average Cost for two']
df_book_no = df[df['Booking_Yes'] == 0]['Average Cost for two']
axes[1,1].boxplot([df_book_no, df_book_yes], labels=['No Booking', 'Booking'], patch_artist=True,
                  boxprops=dict(facecolor='lightblue'), medianprops=dict(color='blue'))
axes[1,1].set_title('Average Cost for Two: Booking vs No Booking', fontweight='bold', fontsize=12)
axes[1,1].set_ylabel('Average Cost for Two')

plt.tight_layout()
plt.savefig(r'D:\sem 7\InternShips\CogniFyz-DataAnalyst Internship\Python-DataProcessing\analysis_results\task_21_price_service_likelihood.png', dpi=300, bbox_inches='tight')
plt.close()

# Statistical summary
print("Task 21 Complete: Higher-priced restaurants and service likelihood")
print(f"\nCorrelation (Price Range, Online Delivery): {corr_delivery:.4f}")
print(f"Correlation (Price Range, Table Booking): {corr_booking:.4f}")
print(f"\nOnline Delivery % by Price Range:")
for pr, pct in delivery_by_price.items():
    print(f"  Range {pr}: {pct:.1f}%")
print(f"\nTable Booking % by Price Range:")
for pr, pct in booking_by_price.items():
    print(f"  Range {pr}: {pct:.1f}%")
print(f"\nAvg Cost for Two - Delivery: Yes={cost_delivery.get('yes', cost_delivery.get('Yes', 0)):.0f}, No={cost_delivery.get('no', cost_delivery.get('No', 0)):.0f}")
print(f"Avg Cost for Two - Booking: Yes={cost_booking.get('yes', cost_booking.get('Yes', 0)):.0f}, No={cost_booking.get('no', cost_booking.get('No', 0)):.0f}")

# Monotonicity check
delivery_monotonic = all(delivery_by_price.diff().dropna() > 0)
booking_monotonic = all(booking_by_price.diff().dropna() > 0)
print(f"\nDelivery probability monotonic increasing with price? {delivery_monotonic}")
print(f"Booking probability monotonic increasing with price? {booking_monotonic}")