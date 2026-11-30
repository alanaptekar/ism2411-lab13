import pandas as pd
df = pd.read_csv('retail_sales.csv')

print(df.head())
print(df.shape)
print(df.columns.tolist())
print(df.dtypes)

# --- Exercise 1 ---

south = df[df['region'] == 'South']

print(len(south))
print(south.head())

# --- Exercise 2 ---

print(df.sort_values('revenue', ascending=False).head(5))

# --- Exercise 3 ---

big_south = df[(df['region'] == 'South') & (df['revenue'] > 1000)]
print(len(big_south))
print(big_south.head())

# --- Exercise 4 ---

df['per_unit'] = df['revenue'] / df['quantity']
print(df.head())

# --- Exercise 5 ---

print(df['region'].unique())
print(df['region'].value_counts())

# --- Exercise 6 ---