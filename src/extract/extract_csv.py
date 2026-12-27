import pandas as pd

file_path = "data/raw/olist_orders_dataset.csv"
df = pd.read_csv(file_path)
print(df.head())