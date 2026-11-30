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

df_subset = df[['region', 'product', 'revenue']]

print(df_subset.shape)

# --- Exercise 7 ---

df.to_csv('data/explored.csv', index=False)

# --- Exercise 8 ---

""" # 1. Boolean filters are row filters that maintain your data in ordinance"""
""" # 2. The difference is one brings out just values while the other makes a table of values.
Distinction matters when you want to do further analysis on the data. """
""" # 3. The most compelling reason I would give is that it will allow you to automate your data
and do the work much quicker than by Excel."""