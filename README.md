# Customer Shopping Trends & Sales Analysis

An end-to-end retail data analytics and business intelligence project analyzing **3,900 customer transactions** (**$233,081** total revenue) to uncover product category drivers, seasonal demand shifts, discount elasticity, and demographic purchasing behavior.

[![Open in Streamlit](https://static.streamlit.io/badges/streamlit_badge_black_white.svg)](https://customer-shopping-trends-analysis-buxwbgemdksvkv8khytzka.streamlit.app/)

---

## Live Demo & Project Links

* **Live Interactive Dashboard:** [Launch Streamlit Web App](https://customer-shopping-trends-analysis-buxwbgemdksvkv8khytzka.streamlit.app/)
* **GitHub Repository:** [riddz11/customer-shopping-trends-analysis](https://github.com/riddz11/customer-shopping-trends-analysis)

![EDA Summary Charts](eda_summary_charts.png)

---

## Executive Summary & Key Findings

| Business Dimension | Key Metrics & Findings | Strategic Recommendation |
| :--- | :--- | :--- |
| **Product Categories** | **Clothing** leads with **$104,264** (44.7% of revenue; 1,737 orders), followed by **Accessories** (**$74,200**), **Footwear** (**$36,093**), and **Outerwear** (**$18,524**). | Bundle high-margin Accessories with Clothing at checkout to lift average basket value. |
| **Seasonal Performance** | **Fall** generates peak revenue (**$60,018**) and highest Average Order Value (**$61.56**), outperforming **Summer** (**$55,777**) by 7.6%. | Allocate peak inventory ahead of Fall and introduce Summer capsule promotions to close the seasonal gap. |
| **Discount & Promo Impact** | Discounted orders (43% of volume) average **$59.28** vs. **$60.13** for full-price orders—blanket discounts do not increase order size. | Replace sitewide promo codes with minimum-spend thresholds (e.g., *Save $10 on orders over $75*). |
| **Subscription Value** | **27% (1,053)** of customers are subscribed, averaging slightly higher historical orders (**26.1 vs. 25.1**) but flat current spend (**$59.49 vs. $59.87**). | Add tiered loyalty perks (free Express shipping or early access drops) to increase subscriber AOV. |
| **Customer Demographics** | **Male shoppers** drive **68% of revenue ($157,890)** vs. Female shoppers (**$75,191**). **Ages 41–60** generate the highest total revenue (**$89,445**), while **Ages 18–25** lead in AOV (**$60.65**). | Prioritize retention campaigns for the 41–60 core segment while expanding female-targeted assortments. |

---

## Dashboard Features

* **Executive Overview & KPIs:** Headline metrics tracking Total Revenue ($233,081), Total Transactions (3,900), Average Order Value ($59.76), and Average Customer Rating (3.75 / 5.0).
* **Business Questions & Recommendations:** Structured Q&A cards translating exploratory data findings into actionable retail strategies.
* **Dynamic Multi-Dimensional Filtering:** Interactive sidebar filters for **Season**, **Gender**, and **Subscription Status** that update all Plotly charts and sample data tables in real time.

---

## Project Structure

```text
customer-shopping-trends-analysis/
├── shopping_trends_updated.csv   # Raw cleaned dataset (3,900 rows, 18 columns)
├── shopping_trends_enriched.csv  # Feature-engineered dataset (Age_Group, Spending_Tier)
├── analysis.ipynb                # Exploratory Data Analysis (EDA) & statistical breakdown
├── app.py                        # Interactive macOS-styled Streamlit dashboard
├── eda_summary_charts.png        # 4-panel executive summary visualization
├── requirements.txt              # Python dependencies
└── README.md                     # Project documentation