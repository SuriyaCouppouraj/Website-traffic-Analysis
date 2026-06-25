import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load data
df = pd.read_csv('website_traffic.csv')

# Convert date column to datetime
df['date'] = pd.to_datetime(df['date'])

# Basic info
print("Shape:", df.shape)
print("\nMissing values:\n", df.isnull().sum())
print("\nData types:\n", df.dtypes)

# ===== KEY INSIGHTS =====

# 1. Device breakdown (% of sessions)
device_traffic = df.groupby('device')['sessions'].sum()
device_pct = (device_traffic / device_traffic.sum() * 100).round(1)
print("\n📱 Traffic by Device (%):\n", device_pct)

# 2. Top traffic sources for new users
source_new_users = df.groupby('traffic_source')['new_users'].sum().sort_values(ascending=False)
print("\n🌐 New Users by Traffic Source:\n", source_new_users)

# 3. Page performance (views + bounce rate)
page_perf = df.groupby('page').agg(
    total_views=('page_views', 'sum'),
    avg_bounce_rate=('bounce_rate', 'mean')
).sort_values('total_views', ascending=False)
print("\n📄 Page Performance:\n", page_perf)

# 4. Yearly trend
df['year'] = df['date'].dt.year
yearly_sessions = df.groupby('year')['sessions'].sum()
print("\n📅 Sessions by Year:\n", yearly_sessions)

# ===== CHARTS =====
sns.set_style("whitegrid")

fig, axes = plt.subplots(2, 2, figsize=(14, 10))

# Chart 1: Device pie
axes[0,0].pie(device_pct, labels=device_pct.index, autopct='%1.1f%%', colors=['#FF9900','#232F3E','#37475A'])
axes[0,0].set_title('Traffic by Device')

# Chart 2: Traffic source bar
source_new_users.plot(kind='bar', ax=axes[0,1], color='#FF9900')
axes[0,1].set_title('New Users by Traffic Source')
axes[0,1].tick_params(axis='x', rotation=45)

# Chart 3: Page views bar
page_perf['total_views'].plot(kind='barh', ax=axes[1,0], color='#232F3E')
axes[1,0].set_title('Page Views by Page')

# Chart 4: Yearly trend line
yearly_sessions.plot(kind='line', marker='o', ax=axes[1,1], color='#FF9900')
axes[1,1].set_title('Sessions Trend by Year')

plt.tight_layout()
plt.savefig('dashboard_charts.png', dpi=150)
plt.show()

print("\n✅ Analysis complete! Charts saved as dashboard_charts.png")