#1. I think filling missing values is the most ambiguous because using the mean might change the accuracy of the data. Before making that decision with real data, I would want to know why the values are missing and whether the average is a good representation of the other values. 
#2. Yes, but I could make some of my comments more detailed. Instead of only explaining what I did, I should explain why I did it. For example, I removed rows with missing order IDs because they are essential for identifying and tracking individual orders. 
#3. The most surprising thing I noticed was that the dataset contained negative revenue values and an unusually high quantity of 9,999. I initially expected the sales data to be more consistent, but I learned that some unusual values can have legitimate explanations while others are errors that need to be corrected. 

# Exercise 1
import pandas as pd

df = pd.read_csv('data/messy_sales.csv')

print(df.info())
print(df.isnull().sum())

# Exercise 2
df.columns = df.columns.str.lower().str.replace(' ', '_')

print(df.columns.tolist())

# Exercise 3
print(df.shape)

numeric_cols = df.select_dtypes(include='number').columns

for col in numeric_cols:
  df[col] = df[col].fillna(df[col].mean())

df = df.dropna(subset=['order_id', 'order_date'])

print(df.shape)
print(df.isnull().sum())

# Exercise 4
df['order_date'] = pd.to_datetime(df['order_date'], errors='coerce')

print(df['order_date'].isna().sum())

df['unit_price'] = df['unit_price'].str.replace(r'[$,]', '', regex=True).astype(float)

df['quantity_sold'] = df['quantity_sold'].astype(int)

df['revenue'] = (df['unit_price'] * df['quantity_sold']).round(2)

print(df.dtypes)

# Exercise 5
print(df.duplicated().sum())

df = df.drop_duplicates()

print(df.shape)

# Exercise 6
print(df.describe())

df = df[df['quanity_sold'] != 9999]

print(df.shape)

# Exercise 7
df.to_csv('data/clean_sales.csv', index=False)

df = pd.read_csv('data/clean_sales.csv')

print(df.info())

df = pd.read_csv('data/clean_sales.csv', parse_dates=['order_date'])

print(df.info())
