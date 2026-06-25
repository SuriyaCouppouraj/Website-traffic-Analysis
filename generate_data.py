import pandas as pd
import numpy as np
import random
from datetime import datetime, timedelta

np.random.seed(42)

# Settings
n = 2000
start_date = datetime(2019, 1, 1)

pages = ['/home', '/contact', '/about', '/products', '/blog', '/pricing', '/login', '/signup']
sources = ['Organic Search', 'Social Media', 'Direct', 'Referral', 'Email', 'Paid Search']
devices = ['Mobile', 'Desktop', 'Tablet']
countries = ['India', 'USA', 'UK', 'Germany', 'Australia', 'Canada', 'France']

data = {
    'date': [start_date + timedelta(days=random.randint(0, 1460)) for _ in range(n)],
    'page': random.choices(pages, weights=[30,20,10,15,10,5,5,5], k=n),
    'traffic_source': random.choices(sources, weights=[35,25,15,10,8,7], k=n),
    'device': random.choices(devices, weights=[63,30,7], k=n),
    'country': random.choices(countries, weights=[30,25,15,10,8,7,5], k=n),
    'sessions': np.random.randint(100, 5000, n),
    'page_views': np.random.randint(200, 10000, n),
    'bounce_rate': np.round(np.random.uniform(5, 90, n), 2),
    'avg_session_duration': np.round(np.random.uniform(0.5, 10.0, n), 2),
    'new_users': np.random.randint(50, 3000, n),
    'conversions': np.random.randint(0, 500, n),
}

df = pd.DataFrame(data)
df.to_csv('website_traffic.csv', index=False)
print("✅ Dataset created! Shape:", df.shape)
print(df.head())