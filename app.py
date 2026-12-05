import streamlit as st
import pandas as pd
import plotly.express as px

# --- Page Config ---
st.set_page_config(
    page_title="Customer Shopping Trends | Riddhima Sinha",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)

st.markdown("""
    <style>
    html, body, .stApp, .stMarkdown, .stMetric, h1, h2, h3, h4, p {
        font-family: -apple-system, BlinkMacSystemFont, "SF Pro Display", "SF Pro Text", "Helvetica Neue", Arial, sans-serif;
        -webkit-font-smoothing: antialiased;
    }
    /* Keep Streamlit's Material Symbols icons intact */
    [data-testid="stExpander"] summary span[data-testid="stIconMaterial"],
    span[data-testid="stIconMaterial"] {
        font-family: "Material Symbols Rounded", "Material Icons" !important;
    }
    .block-container {
        padding-top: 2.2rem;
        padding-bottom: 3rem;
        max-width: 1200px;
    }
    .mac-card {
        background-color: #f5f5f7;
        border: 1px solid #e5e5ea;
        border-radius: 14px;
        padding: 22px 26px;
        margin-bottom: 18px;
    }
    .mac-hero {
        background: linear-gradient(135deg, #f5f5f7 0%, #ffffff 100%);
        border: 1px solid #d2d2d7;
        border-radius: 18px;
        padding: 32px 36px;
        margin-bottom: 24px;
    }
    .mac-hero h1 {
        font-size: 2.2rem;
        font-weight: 700;
        letter-spacing: -0.02em;
        color: #1d1d1f;
        margin-bottom: 8px;
    }
    .mac-hero p {
        font-size: 1.05rem;
        color: #515154;
        line-height: 1.6;
        margin-bottom: 0;
    }
    .bq-title {
        font-size: 1.05rem;
        font-weight: 600;
        color: #1d1d1f;
        margin-bottom: 6px;
    }
    .bq-answer {
        font-size: 0.96rem;
        color: #3a3a3c;
        line-height: 1.55;
    }
    .mac-footer {
        background-color: #f5f5f7;
        border-top: 1px solid #d2d2d7;
        border-radius: 14px;
        padding: 24px 28px;
        margin-top: 32px;
        text-align: center;
        color: #1d1d1f;
    }
    .mac-footer a {
        color: #0066cc;
        text-decoration: none;
        font-weight: 500;
    }
    .mac-footer a:hover {
        text-decoration: underline;
    }
    </style>
""", unsafe_allow_html=True)

@st.cache_data
def load_data():
    return pd.read_csv("shopping_trends_enriched.csv")

df = load_data()

st.sidebar.markdown("### Navigation")
st.sidebar.markdown("""
- [1. Introduction](#1-introduction-project-overview)
- [2. Business Questions](#2-core-business-questions-key-findings)
- [3. Exploratory Data Analysis](#3-interactive-exploratory-data-analysis)
- [4. Author & Contact](#4-about-the-author)
""")

st.sidebar.divider()
st.sidebar.markdown("### Filter EDA Charts")
season_filter = st.sidebar.multiselect("Season", options=df["Season"].unique(), default=df["Season"].unique())
gender_filter = st.sidebar.multiselect("Gender", options=df["Gender"].unique(), default=df["Gender"].unique())
sub_filter = st.sidebar.multiselect("Subscription Status", options=df["Subscription Status"].unique(), default=df["Subscription Status"].unique())

filtered_df = df[
    (df["Season"].isin(season_filter)) &
    (df["Gender"].isin(gender_filter)) &
    (df["Subscription Status"].isin(sub_filter))
]


st.markdown('<div id="1-introduction-project-overview"></div>', unsafe_allow_html=True)
st.markdown("""
<div class="mac-hero">
    <h1>Customer Shopping Trends & Sales Analysis</h1>
    <p>
       A retail analytics case study which examines <strong>3,900 customer transactions</strong> across product categories, 
        seasonal cycles, promotional mechanics, and demographic cohorts to explain the actionable revenue and retention opportunities.
    </p>
</div>
""", unsafe_allow_html=True)

col1, col2, col3, col4 = st.columns(4)
col1.metric("Total Dataset Revenue", f"${df['Purchase Amount (USD)'].sum():,.0f}")
col2.metric("Total Transactions", f"{len(df):,}")
col3.metric("Average Order Value", f"${df['Purchase Amount (USD)'].mean():.2f}")
col4.metric("Avg Customer Rating", f"{df['Review Rating'].mean():.2f} / 5.0")

st.divider()


st.markdown('<div id="2-core-business-questions-key-findings"></div>', unsafe_allow_html=True)
st.subheader(" Dataset Case Study")
st.caption("Strategic insights derived from the full 3,900-order dataset.")

q_col1, q_col2 = st.columns(2)

with q_col1:
    st.markdown("""
    <div class="mac-card">
        <div class="bq-title">Q1. Which product categories and seasons drive peak revenue?</div>
        <div class="bq-answer">
            <strong>Answer:</strong> <strong>Clothing</strong> leads all categories with <strong>$104,264</strong> (44.7% of total revenue across 1,737 orders), 
            followed by <strong>Accessories ($74,200)</strong>, <strong>Footwear ($36,093)</strong>, and <strong>Outerwear ($18,524)</strong>. 
            Seasonally, <strong>Fall</strong> generates the highest revenue (<strong>$60,018</strong>) and highest Average Order Value (<strong>$61.56</strong>), 
            outperforming Summer ($55,777) by 7.6%.<br><br>
            <strong>Action:</strong> Combine high-margin Accessories with Clothing at checkout and launch targeted Summer stock promotions.
        </div>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("""
    <div class="mac-card">
        <div class="bq-title">Q3. Do subscribed customers spend more per order?</div>
        <div class="bq-answer">
            <strong>Answer:</strong> Only <strong>27% (1,053)</strong> of shoppers are subscribed. While subscribers average slightly more historical orders 
            (<strong>26.1 vs. 25.1</strong> previous purchases), their current Average Order Value is virtually identical to non-subscribers 
            (<strong>$59.49 vs. $59.87</strong>).<br><br>
            <strong>Action:</strong> Introduce tiered loyalty perks such as free express shipping , seasonal drops and early discount purchases to increase subscriber basket size.
        </div>
    </div>
    """, unsafe_allow_html=True)

with q_col2:
    st.markdown("""
    <div class="mac-card">
        <div class="bq-title">Q2. Do discounts and promo codes increase transaction value?</div>
        <div class="bq-answer">
            <strong>Answer:</strong> Every discounted transaction (43% of orders) also used a promo code. However, discounted orders average 
            <strong>$59.28</strong> compared to <strong>$60.13</strong> for full-price orders—proving that blanket discounts erode margin without lifting basket size.<br><br>
            <strong>Action:</strong> Replace sitewide promo codes with minimum-spend thresholds (e.g., <em>"Save $10 on orders over $75"</em>).
        </div>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("""
    <div class="mac-card">
        <div class="bq-title">Q4. Which customer demographics represent the core revenue base?</div>
        <div class="bq-answer">
            <strong>Answer:</strong> <strong>Male shoppers</strong> account for <strong>68% of total revenue ($157,890)</strong> versus Female shoppers at <strong>$75,191</strong>. 
            By age cohort, <strong>Ages 41–60 (Gen X)</strong> contribute the largest revenue share (<strong>$89,445</strong>), whereas 
            <strong>Ages 18–25 (Gen Z)</strong> record the highest Average Order Value (<strong>$60.65</strong>).<br><br>
            <strong>Action:</strong> Prioritize retention for the 41–60 core cohort while expanding female-targeted product assortments.
        </div>
    </div>
    """, unsafe_allow_html=True)

st.divider()


st.markdown('<div id="3-interactive-exploratory-data-analysis"></div>', unsafe_allow_html=True)
st.subheader(" Interactive Exploratory Data Analysis (EDA)")
st.caption("Use the left sidebar to dynamically filter the charts below by Season, Gender, and Subscription Status.")

# Dynamic Filtered KPIs
f1, f2, f3, f4 = st.columns(4)
f1.metric("Filtered Revenue", f"${filtered_df['Purchase Amount (USD)'].sum():,.0f}")
f2.metric("Filtered Orders", f"{len(filtered_df):,}")
f3.metric("Filtered AOV", f"${filtered_df['Purchase Amount (USD)'].mean():.2f}" if len(filtered_df) > 0 else "$0.00")
f4.metric("Filtered Rating", f"{filtered_df['Review Rating'].mean():.2f} / 5.0" if len(filtered_df) > 0 else "N/A")

c1, c2 = st.columns(2)
mac_colors = ["#0071e3", "#34c759", "#ff9500", "#5856d6", "#ff2d55", "#5ac8fa"]

with c1:
    cat_rev = filtered_df.groupby("Category")["Purchase Amount (USD)"].sum().reset_index().sort_values("Purchase Amount (USD)", ascending=False)
    fig_cat = px.bar(cat_rev, x="Category", y="Purchase Amount (USD)", color="Category", color_discrete_sequence=mac_colors,
                     title="Total Revenue by Product Category", text_auto="$.2s")
    fig_cat.update_layout(showlegend=False, plot_bgcolor="rgba(0,0,0,0)", font=dict(family="-apple-system, BlinkMacSystemFont, Helvetica Neue"))
    st.plotly_chart(fig_cat, use_container_width=True)

with c2:
    season_rev = filtered_df.groupby("Season")["Purchase Amount (USD)"].sum().reset_index()
    fig_season = px.bar(season_rev, x="Season", y="Purchase Amount (USD)", color="Season", color_discrete_sequence=mac_colors,
                        title="Seasonal Revenue Performance", text_auto="$.2s")
    fig_season.update_layout(showlegend=False, plot_bgcolor="rgba(0,0,0,0)", font=dict(family="-apple-system, BlinkMacSystemFont, Helvetica Neue"))
    st.plotly_chart(fig_season, use_container_width=True)

c3, c4 = st.columns(2)

with c3:
    age_rev = filtered_df.groupby(["Age_Group", "Gender"])["Purchase Amount (USD)"].sum().reset_index()
    fig_age = px.bar(age_rev, x="Age_Group", y="Purchase Amount (USD)", color="Gender", barmode="group",
                     color_discrete_sequence=["#ff3b30", "#0071e3"], title="Revenue by Age Cohort & Gender")
    fig_age.update_layout(plot_bgcolor="rgba(0,0,0,0)", font=dict(family="-apple-system, BlinkMacSystemFont, Helvetica Neue"))
    st.plotly_chart(fig_age, use_container_width=True)

with c4:
    top_items = filtered_df.groupby("Item Purchased")["Purchase Amount (USD)"].sum().nlargest(10).reset_index().sort_values("Purchase Amount (USD)")
    fig_items = px.bar(top_items, x="Purchase Amount (USD)", y="Item Purchased", orientation="h",
                       color_discrete_sequence=["#0071e3"], title="Top 10 Revenue-Generating Items", text_auto="$.2s")
    fig_items.update_layout(plot_bgcolor="rgba(0,0,0,0)", font=dict(family="-apple-system, BlinkMacSystemFont, Helvetica Neue"))
    st.plotly_chart(fig_items, use_container_width=True)

with st.expander("View Filtered Dataset Sample"):
    st.dataframe(filtered_df.head(50), use_container_width=True)


st.markdown('<div id="4-about-the-author"></div>', unsafe_allow_html=True)
st.markdown("""
<div class="mac-footer">
    <h4 style="margin-bottom: 6px; font-weight: 600;">Created by Riddhima Sinha</h4>
    <p style="margin-bottom: 10px; color: #515154; font-size: 0.95rem;">
        Data Analytics & Business Intelligence Portfolio Project
    </p>
    <p style="margin-bottom: 0; font-size: 0.95rem;">
        <a href="https://github.com/riddhimasinha" target="_blank">GitHub Repository</a> &nbsp;|&nbsp;
        <a href="mailto:riddhima0811@gmail.com">riddhima0811@gmail.com</a> &nbsp;|&nbsp;
        <span>+91 7070567006</span>
    </p>
</div>
""", unsafe_allow_html=True)