# Website Traffic Analysis

A data analysis project examining website traffic patterns, user engagement, traffic sources, and conversion behavior.

---

## 📌 Project Overview

This project analyzes ~2,000 web session records (2019–2022) to uncover insights about how users find, engage with, and convert on a website. The analysis covers traffic sources, audience demographics, engagement metrics, and page-level performance, culminating in an interactive multi-page Power BI dashboard.

## 🛠️ Tools Used

- **Python (Pandas)** — data cleaning, transformation, and exploratory analysis (VS Code)
- **Power BI** — interactive dashboard with DAX measures
- **Dataset:** Website Traffic dataset (Kaggle)

---

## 📊 Dashboard Pages

### 1. Overview
KPI summary (Total Sessions, Avg Bounce Rate, Total Conversions, Total New Users), Page Views & Conversions trend over time, and Goal Completions breakdown by Key Action type.

![Overview](dashboard/screenshots/Overview.png)

### 2. Traffic Sources
Breakdown of total users and conversion rates by traffic source (social media, direct, referral, organic search, paid search).

![Traffic Sources](dashboard/screenshots/Traffic_Source.png)

### 3. Audience Insights
User share by device category, total users by country, and conversions by day of week.

![Audience Insights](dashboard/screenshots/Audience_Insights.png)

### 4. Page Performance
Page views and bounce rate distribution across key site pages (/home, /about, /products, /contact, /blog).

![Page Performance](dashboard/screenshots/Page_performance.png)

---

## 🔑 Key Insights

- **Engagement:** ~2,000 sessions analyzed (2019–2022) with an average bounce rate of ~47%, indicating moderate user engagement across all pages.
- **Trend:** Sessions and page views show consistent growth from 2019 to 2022, with total sessions reaching 5M.
- **Goal Completions:** Evenly split across action types (~20% each) — Subscribe, Contact Form, Download, Purchase, and Sign Up — indicating balanced user intent with no single conversion type dominating.
- **Traffic Sources:** Organic Search drives the highest new user volume, followed by Social Media; together accounting for over 60% of all new traffic. Paid Search has the lowest volume, suggesting room to optimize paid campaigns.
- **Audience:** Mobile dominates traffic at ~62% of total users, followed by Desktop (~30%) and Tablet (~8%) — highlighting the need for mobile-first optimization. India and USA lead in user volume, with conversions peaking mid-week.
- **Page Performance:** The /home page receives the highest traffic. The /contact page shows high traffic but also a relatively high bounce rate, suggesting a possible mismatch between visitor expectations and page content. Bounce rates range 45–51% across all pages.

---

## 📁 Repository Structure

```
Website-Traffic-Analysis/
├── data/
│   ├── website_traffic.csv
│   └── cleaned_traffic_data.csv
├── notebooks/
│   └── Cleaned_Traffic_Data_.ipynb
├── dashboard/
│   ├── Amazon webservice traffic model.pbix
│   └── screenshots/
│       ├── Overview.png
│       ├── Traffic_Source.png
│       ├── Audience_Insights.png
│       └── Page_performance.png
├── generate_data.py
├── analysis.py
└── README.md
```

---

## 🚀 How to Use

1. Open `analysis.py` to view the data cleaning and exploratory analysis process.
2. Open `dashboard/Amazon webservice traffic model.pbix` in Power BI Desktop to explore the interactive dashboard.
3. Run `generate_data.py` to regenerate the synthetic dataset.