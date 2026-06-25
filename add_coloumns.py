import pandas as pd
import numpy as np

np.random.seed(42)
df = pd.read_csv('website_traffic.csv')

# Unique page views = slightly less than total page views (70-90% of total)
df['unique_page_views'] = (df['page_views'] * np.random.uniform(0.70, 0.90, size=len(df))).round().astype(int)

df.to_csv('cleaned_traffic_data.csv', index=False)
print(df[['page_views','unique_page_views']].head())
