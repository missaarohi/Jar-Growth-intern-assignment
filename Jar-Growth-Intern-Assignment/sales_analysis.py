"""
Jar - Growth Intern Assignment: Sales Analysis (Question 1)
Author: Aarohi

Covers:
  Part 1 - Category-wise sales, profit, and margin analysis
  Part 2 - Furniture target month-over-month trend + actual vs target
  Part 3 - Regional (state/city) performance analysis
  Charts  - matplotlib visualizations for the report

Note: the Sales_target.xlsx date column uses a custom 'mmm-d' Excel format
where the "day" digit actually encodes the year (e.g. Apr-18 = April 2018),
so dates are reconstructed accordingly (see fix_date()).
"""
import pandas as pd
import numpy as np

orders = pd.read_excel('/mnt/user-data/uploads/List_of_Orders.xlsx')
details = pd.read_excel('/mnt/user-data/uploads/Order_Details.xlsx')
target = pd.read_excel('/mnt/user-data/uploads/Sales_target.xlsx')

orders['Order Date'] = pd.to_datetime(orders['Order Date'])

# fix target dates: month=actual month, year = 2000+day
def fix_date(d):
    yr = 2000 + d.day
    return pd.Timestamp(year=yr, month=d.month, day=1)
target['Month'] = target['Month of Order Date'].apply(fix_date)

merged = pd.merge(orders, details, on='Order ID', how='inner')
print("Merged shape:", merged.shape)
merged.to_csv('merged.csv', index=False)

# PART 1: Sales & Profitability by Category
print("\n=== PART 1: Category-wise Sales & Profitability ===")
cat_summary = merged.groupby('Category').agg(
    Total_Sales=('Amount','sum'),
    Total_Profit=('Profit','sum'),
    Avg_Profit_per_Order=('Profit','mean'),
    Order_Count=('Order ID','count')
).reset_index()
cat_summary['Profit_Margin_%'] = (cat_summary['Total_Profit']/cat_summary['Total_Sales']*100).round(2)
cat_summary['Avg_Profit_per_Order'] = cat_summary['Avg_Profit_per_Order'].round(2)
cat_summary = cat_summary.sort_values('Total_Sales', ascending=False)
print(cat_summary.to_string(index=False))
cat_summary.to_csv('part1_category_summary.csv', index=False)

# Sub-category detail for context
subcat_summary = merged.groupby(['Category','Sub-Category']).agg(
    Total_Sales=('Amount','sum'),
    Total_Profit=('Profit','sum'),
    Order_Count=('Order ID','count')
).reset_index()
subcat_summary['Profit_Margin_%'] = (subcat_summary['Total_Profit']/subcat_summary['Total_Sales']*100).round(2)
subcat_summary = subcat_summary.sort_values(['Category','Total_Sales'], ascending=[True,False])
print("\n--- Sub-category breakdown ---")
print(subcat_summary.to_string(index=False))
subcat_summary.to_csv('part1_subcategory_summary.csv', index=False)

import pandas as pd

target = pd.read_excel('/mnt/user-data/uploads/Sales_target.xlsx')
def fix_date(d):
    yr = 2000 + d.day
    return pd.Timestamp(year=yr, month=d.month, day=1)
target['Month'] = target['Month of Order Date'].apply(fix_date)

furn = target[target['Category']=='Furniture'].sort_values('Month').reset_index(drop=True)
furn['MoM_%_Change'] = furn['Target'].pct_change().mul(100).round(2)
furn_display = furn[['Month','Target','MoM_%_Change']]
furn_display['Month'] = furn_display['Month'].dt.strftime('%b-%Y')
print(furn_display.to_string(index=False))
furn_display.to_csv('part2_furniture_target_trend.csv', index=False)
import pandas as pd

orders = pd.read_excel('/mnt/user-data/uploads/List_of_Orders.xlsx')
details = pd.read_excel('/mnt/user-data/uploads/Order_Details.xlsx')
orders['Order Date'] = pd.to_datetime(orders['Order Date'])
merged = pd.merge(orders, details, on='Order ID', how='inner')
merged['Month'] = merged['Order Date'].values.astype('datetime64[M]')

furn_actual = merged[merged['Category']=='Furniture'].groupby('Month')['Amount'].sum().reset_index()
furn_actual.columns = ['Month','Actual_Sales']

target = pd.read_excel('/mnt/user-data/uploads/Sales_target.xlsx')
def fix_date(d):
    yr = 2000 + d.day
    return pd.Timestamp(year=yr, month=d.month, day=1)
target['Month'] = target['Month of Order Date'].apply(fix_date)
furn_target = target[target['Category']=='Furniture'][['Month','Target']]

comp = pd.merge(furn_target, furn_actual, on='Month', how='left')
comp['Actual_Sales'] = comp['Actual_Sales'].fillna(0)
comp['Achievement_%'] = (comp['Actual_Sales']/comp['Target']*100).round(1)
comp['MonthStr'] = comp['Month'].dt.strftime('%b-%Y')
print(comp[['MonthStr','Target','Actual_Sales','Achievement_%']].to_string(index=False))
comp.to_csv('part2_target_vs_actual.csv', index=False)
import pandas as pd

orders = pd.read_excel('/mnt/user-data/uploads/List_of_Orders.xlsx')
details = pd.read_excel('/mnt/user-data/uploads/Order_Details.xlsx')
merged = pd.merge(orders, details, on='Order ID', how='inner')

# Order count per state (unique orders, not line items)
order_counts = orders.groupby('State')['Order ID'].nunique().reset_index(name='Order_Count')
top5_states = order_counts.sort_values('Order_Count', ascending=False).head(5)['State'].tolist()
print("Top 5 states by order count:", top5_states)

state_summary = merged[merged['State'].isin(top5_states)].groupby('State').agg(
    Order_Count=('Order ID','nunique'),
    Total_Sales=('Amount','sum'),
    Total_Profit=('Profit','sum'),
    Avg_Profit=('Profit','mean')
).reset_index()
state_summary['Avg_Profit'] = state_summary['Avg_Profit'].round(2)
state_summary['Profit_Margin_%'] = (state_summary['Total_Profit']/state_summary['Total_Sales']*100).round(2)
state_summary = state_summary.sort_values('Order_Count', ascending=False)
print(state_summary.to_string(index=False))
state_summary.to_csv('part3_top5_states.csv', index=False)

# also city level for prioritization insight
city_summary = merged.groupby('City').agg(
    Order_Count=('Order ID','nunique'),
    Total_Sales=('Amount','sum'),
    Total_Profit=('Profit','sum')
).reset_index()
city_summary['Profit_Margin_%'] = (city_summary['Total_Profit']/city_summary['Total_Sales']*100).round(2)
city_summary = city_summary.sort_values('Total_Sales', ascending=False)
print("\n--- All cities ---")
print(city_summary.to_string(index=False))
city_summary.to_csv('part3_city_summary.csv', index=False)
import pandas as pd
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import matplotlib.ticker as mticker

plt.rcParams['font.family'] = 'DejaVu Sans'

# Chart 1: Category sales vs profit
cat = pd.read_csv('part1_category_summary.csv')
fig, ax1 = plt.subplots(figsize=(7,4.2))
x = range(len(cat))
ax1.bar(x, cat['Total_Sales'], color='#2E5C8A', width=0.5, label='Total Sales (₹)')
ax1.set_ylabel('Total Sales (₹)', color='#2E5C8A')
ax1.set_xticks(list(x))
ax1.set_xticklabels(cat['Category'])
ax2 = ax1.twinx()
ax2.plot(x, cat['Profit_Margin_%'], color='#D9822B', marker='o', linewidth=2.5, label='Profit Margin (%)')
ax2.set_ylabel('Profit Margin (%)', color='#D9822B')
plt.title('Category-wise Sales vs Profit Margin')
fig.tight_layout()
plt.savefig('chart1_category.png', dpi=150)
plt.close()

# Chart 2: Furniture target vs actual
comp = pd.read_csv('part2_target_vs_actual.csv')
fig, ax = plt.subplots(figsize=(7.5,4.2))
ax.plot(comp['MonthStr'], comp['Target'], marker='o', label='Target', color='#2E5C8A', linewidth=2)
ax.plot(comp['MonthStr'], comp['Actual_Sales'], marker='s', label='Actual Sales', color='#D9822B', linewidth=2)
plt.xticks(rotation=45, ha='right')
ax.set_ylabel('₹ Amount')
ax.set_title('Furniture: Target vs Actual Sales (Apr 2018 - Mar 2019)')
ax.legend()
fig.tight_layout()
plt.savefig('chart2_furniture_target.png', dpi=150)
plt.close()

# Chart 3: Top 5 states sales & profit
st = pd.read_csv('part3_top5_states.csv')
fig, ax1 = plt.subplots(figsize=(7,4.2))
x = range(len(st))
ax1.bar(x, st['Total_Sales'], color='#2E5C8A', width=0.5)
ax1.set_ylabel('Total Sales (₹)', color='#2E5C8A')
ax1.set_xticks(list(x))
ax1.set_xticklabels(st['State'], rotation=15, ha='right')
ax2 = ax1.twinx()
ax2.plot(x, st['Profit_Margin_%'], color='#D9822B', marker='o', linewidth=2.5)
ax2.set_ylabel('Profit Margin (%)', color='#D9822B')
plt.title('Top 5 States: Sales vs Profit Margin')
fig.tight_layout()
plt.savefig('chart3_states.png', dpi=150)
plt.close()

print("Charts saved")
