
import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv('../data/walmart_ecommerce_dataset.csv')

print("Dataset shape:", df.shape)

df = df.drop_duplicates()

price_cols = [c for c in df.columns if 'price' in c.lower()]

if len(price_cols) >= 2:
    list_price = price_cols[0]
    sale_price = price_cols[1]

    df[list_price] = pd.to_numeric(df[list_price], errors='coerce')
    df[sale_price] = pd.to_numeric(df[sale_price], errors='coerce')

    df['discount'] = df[list_price] - df[sale_price]
    print(df[['discount']].describe())

    df['discount'].dropna().hist()
    plt.title("Discount Distribution")
    plt.show()
