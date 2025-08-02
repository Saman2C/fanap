import pandas as pd

# Load the CSV file (replace 'sales.csv' with your actual file path)
df = pd.read_csv('sales.csv')

# Ensure the 'Date' column is in datetime format
df['Date'] = pd.to_datetime(df['Date'])

# Total sales
total_sales = df['Amount'].sum()

# Average sales
average_sales = df['Amount'].mean()

# Date with highest total sales
sales_per_day = df.groupby('Date')['Amount'].sum()
best_day = sales_per_day.idxmax()
best_day_amount = sales_per_day.max()

# Print results
print(f"Total Sales: {total_sales}")
print(f"Average Sales: {average_sales}")
print(f"Best Day: {best_day} with Sales: {best_day_amount}")
