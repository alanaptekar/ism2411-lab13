import pandas as pd
df = pd.read_csv('retail_sales.csv')

print(df.head())
print(df.shape)
print(df.columns.tolist())
print(df.dtypes)

south = df[df['region'] == 'South']

print(len(south))
print(south.head())