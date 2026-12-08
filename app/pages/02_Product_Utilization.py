
import sys
from pathlib import Path
import pandas as pd
import streamlit as st
from textwrap import dedent
import altair as alt
# --------------------------------------------------
# 1. PROJECT PATH
# --------------------------------------------------

PROJECT_ROOT = Path(__file__).resolve().parents[2]

if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))


# --------------------------------------------------
# 2. IMPORTS
# --------------------------------------------------

from app.components.sidebar import render_sidebar

from src.data.preprocessing import load_and_validate_data
from src.features.feature_engineering import create_customer_features

from src.analysis.product_analysis import (
    calculate_product_distribution,
    calculate_product_churn_summary,
    calculate_single_vs_multi_product_summary,
    calculate_product_depth_index,
    calculate_product_engagement_summary,
    calculate_churn_contribution_by_product
)


# --------------------------------------------------
# 3. PAGE CONFIGURATION
# --------------------------------------------------

st.set_page_config(
    page_title="Product Utilization",
    page_icon="📦",
    layout="wide"
)


# --------------------------------------------------
# 4. PAGE STYLING
# --------------------------------------------------

st.markdown("""
<style>

/* MAIN APPLICATION */

.stApp {
    background: linear-gradient(135deg, #11121B, #151626);
    color: #F5F3FF;
}

.block-container {
    max-width: 1450px;
    padding-top: 2rem;
    padding-bottom: 3rem;
}

/* KPI CARDS */

.kpi-card {
    background: linear-gradient(145deg, #25263B, #1B1C2B);
    border: 1px solid #3B3C55;
    border-radius: 16px;
    padding: 22px 20px;
    min-height: 135px;
    box-shadow: 0 4px 12px rgba(0, 0, 0, 0.18);
}

.kpi-label {
    color: #A5A5BA;
    font-size: 13px;
    font-weight: 600;
    margin-bottom: 12px;
}

.kpi-value {
    color: #F5F3FF;
    font-size: 29px;
    font-weight: 800;
}

.kpi-accent {
    width: 38px;
    height: 4px;
    border-radius: 5px;
    background: #8B5CF6;
    margin-top: 12px;
}

/* SECTION HEADINGS */

.section-title {
    font-size: 22px;
    font-weight: 800;
    color: #F5F3FF;
    margin-top: 30px;
    margin-bottom: 15px;
}

/* INSIGHT CARDS */

.insight-card {
    background: #202132;
    border: 1px solid #34354B;
    border-left: 4px solid #8B5CF6;
    border-radius: 10px;
    padding: 16px;
    margin-bottom: 12px;
    color: #E5E7EB;
    line-height: 1.6;
}

/* CUSTOM TABLE */

.custom-table {
    width: 100%;
    border-collapse: collapse;
    background: #1B1C2B;
    border: 1px solid #454660;
    border-radius: 10px;
    overflow: hidden;
    margin-bottom: 20px;
}

.custom-table th {
    background: #30314A;
    color: #C4B5FD;
    font-size: 13px;
    font-weight: 700;
    text-align: left;
    padding: 15px;
    border: 1px solid #454660;
}

.custom-table td {
    color: #E5E7EB;
    font-size: 14px;
    padding: 14px 15px;
    border: 1px solid #454660;
}

.custom-table tr:nth-child(even) {
    background: #25263A;
}

.custom-table tr:nth-child(odd) {
    background: #1B1C2B;
}

.custom-table tr:hover {
    background: #343550;
}
.chart-card {
    background-color: #202132;
    border: 1px solid #34354B;
    border-radius: 14px;
    padding: 20px;
    margin-top: 12px;
    margin-bottom: 24px;
}
</style>
""", unsafe_allow_html=True)


# --------------------------------------------------
# 5. SHARED SIDEBAR
# --------------------------------------------------

render_sidebar()


# --------------------------------------------------
# 6. LOAD CUSTOMER DATA
# --------------------------------------------------

@st.cache_data
def load_customer_data():

    data_path = (
        PROJECT_ROOT
        / "data"
        / "processed"
        / "European_Bank_cleaned.csv"
    )

    df = load_and_validate_data(data_path)

    df = create_customer_features(df)

    return df


df = load_customer_data()


# --------------------------------------------------
# 7. DATA VALIDATION
# --------------------------------------------------

required_columns = [
    "CustomerId",
    "NumOfProducts",
    "Exited",
    "EngagementStatus"
]

missing_columns = [
    column
    for column in required_columns
    if column not in df.columns
]

if missing_columns:
    st.error(
        f"Missing required columns: {missing_columns}"
    )
    st.stop()

if df.empty:
    st.error("The customer dataset is empty.")
    st.stop()


# --------------------------------------------------
# 8. PRODUCT ANALYSIS
# --------------------------------------------------

product_distribution = calculate_product_distribution(df)

product_churn = calculate_product_churn_summary(df)

single_multi_summary = (
    calculate_single_vs_multi_product_summary(df)
)

average_products = calculate_product_depth_index(df)

product_engagement = calculate_product_engagement_summary(df)

churn_contribution = calculate_churn_contribution_by_product(df)


# --------------------------------------------------
# 9. CALCULATE KEY METRICS
# --------------------------------------------------

total_customers = len(df)

total_churned = int(df["Exited"].sum())

overall_churn_rate = (
    total_churned / total_customers * 100
)

single_product_data = single_multi_summary[
    single_multi_summary["ProductGroup"] == "Single Product"
]

multi_product_data = single_multi_summary[
    single_multi_summary["ProductGroup"] == "Multi Product"
]

single_product_churn = (
    float(single_product_data["ChurnRate"].iloc[0])
    if not single_product_data.empty
    else 0.0
)

multi_product_churn = (
    float(multi_product_data["ChurnRate"].iloc[0])
    if not multi_product_data.empty
    else 0.0
)

single_product_customers = (
    int(single_product_data["TotalCustomers"].iloc[0])
    if not single_product_data.empty
    else 0
)

multi_product_customers = (
    int(multi_product_data["TotalCustomers"].iloc[0])
    if not multi_product_data.empty
    else 0
)


# --------------------------------------------------
# 10. PAGE HEADER
# --------------------------------------------------

st.title("📦 Product Utilization Analysis")

st.markdown(
    """
    <div style="background-color: #202132; padding: 18px 20px;
                border-radius: 12px; margin-bottom: 20px;">
        <p style="color: #A5A5BA; font-size: 15px; margin: 0;">
            Understand customer product holdings.
            Analyse product depth and retention patterns.
            Identify opportunities to strengthen customer relationships.
        </p>
        <p style="color: #6EE7B7; font-size: 11px; font-weight: 800;
                  letter-spacing: 1.3px; margin-top: 12px; margin-bottom: 0;">
            ● PRODUCT PORTFOLIO ANALYSIS
        </p>
    </div>
    """,
    unsafe_allow_html=True
)

# --------------------------------------------------
# 11. PRODUCT PERFORMANCE KPI CARDS
# --------------------------------------------------

st.markdown(
    '<div class="section-title">Product Portfolio Performance</div>',
    unsafe_allow_html=True
)

kpi_data = [
    {
        "label": "TOTAL CUSTOMERS",
        "value": f"{total_customers:,}"
    },
    {
        "label": "AVERAGE PRODUCTS PER CUSTOMER",
        "value": f"{average_products:.2f}"
    },
    {
        "label": "SINGLE PRODUCT CHURN",
        "value": f"{single_product_churn:.2f}%"
    },
    {
        "label": "MULTI PRODUCT CHURN",
        "value": f"{multi_product_churn:.2f}%"
    }
]

columns = st.columns(4)

for column, item in zip(columns, kpi_data):

    with column:

        st.markdown(
    f'<div class="kpi-card">'
    f'<div class="kpi-label">{item["label"]}</div>'
    f'<div class="kpi-value">{item["value"]}</div>'
    f'<div class="kpi-accent"></div>'
    f'</div>',
    unsafe_allow_html=True
)


# --------------------------------------------------
# 12. PRODUCT DISTRIBUTION
# --------------------------------------------------

st.markdown(
    '<div class="section-title">Customer Distribution by Product Count</div>',
    unsafe_allow_html=True
)

st.markdown(
    """
    <p style="color:#A5A5BA; font-size:14px;">
        This analysis shows how customers are distributed
        according to the number of banking products they hold.
    </p>
    """,
    unsafe_allow_html=True
)

distribution_display = product_distribution[
    [
        "NumOfProducts",
        "TotalCustomers",
        "CustomerPercentage"
    ]
].copy()

distribution_display.columns = [
    "Number of Products",
    "Total Customers",
    "Customer Share (%)"
]

distribution_display["Customer Share (%)"] = (
    distribution_display["Customer Share (%)"].map(
        lambda value: f"{value:.2f}%"
    )
)

st.markdown(
    distribution_display.to_html(
        index=False,
        classes="custom-table",
        border=0
    ),
    unsafe_allow_html=True
)


# --------------------------------------------------
# 13. PRODUCT COUNT VS CHURN
# --------------------------------------------------

st.markdown(
    '<div class="section-title">Product Count vs Customer Churn</div>',
    unsafe_allow_html=True
)

st.markdown(
    """
    <p style="color:#A5A5BA; font-size:14px;">
        Compare customer churn and retention rates
        across different product-count groups.
    </p>
    """,
    unsafe_allow_html=True
)

# Prepare data for stacked bar chart
churn_chart = product_churn[
    [
        "NumOfProducts",
        "TotalCustomers",
        "ChurnRate",
        "RetentionRate"]
].copy()

churn_chart["Product Group"] = (
    churn_chart["NumOfProducts"].astype(str) + " Products"
)

churn_chart = churn_chart.rename(columns={
    "ChurnRate": "Churn Rate (%)",
    "RetentionRate": "Retention Rate (%)"
})

churn_chart_long = churn_chart.melt(
    id_vars=["Product Group", "TotalCustomers"],
    value_vars=["Churn Rate (%)", "Retention Rate (%)"],
    var_name="Customer Status",
    value_name="Percentage"
)

chart = (
    alt.Chart(churn_chart_long)
    .mark_bar()
    .encode(
        x=alt.X(
            "Product Group:N",
            title="Number of Products"
        ),
        y=alt.Y(
            "Percentage:Q",
            title="Percentage (%)",
            scale=alt.Scale(domain=[0, 100]),
            stack="zero"
        ),
        color=alt.Color(
            "Customer Status:N",
            scale=alt.Scale(
                domain=["Churn Rate (%)", "Retention Rate (%)"],
                range=["#EC4899", "#3B82F6"]
            ),
            legend=alt.Legend(title=None)
        ),
        tooltip=[
            alt.Tooltip("Product Group:N"),
            alt.Tooltip("Customer Status:N"),
            alt.Tooltip("Percentage:Q", format=".2f"),
            alt.Tooltip("TotalCustomers:Q", title="Total Customers")
        ]
    )
    .properties(
        height=350,
        background="transparent"
    )
    .configure_view(
        strokeOpacity=0
    )
    .configure_axis(
        labelColor="#A5A5BA",
        titleColor="#A5A5BA",
        gridColor="#34354B"
    )
    .configure_legend(
        labelColor="#A5A5BA"
    )
)

st.markdown('<div class="chart-card">', unsafe_allow_html=True)

st.altair_chart(
    chart,
    use_container_width=True
)

st.markdown('</div>', unsafe_allow_html=True)

# Display customer counts
sample_sizes = " | ".join(
    f"{int(row.NumOfProducts)} product(s): "
    f"{int(row.TotalCustomers):,} customers"
    for row in product_churn.itertuples()
)

st.caption("Customer counts: " + sample_sizes)


# --------------------------------------------------
# 14. SINGLE PRODUCT VS MULTI PRODUCT
# --------------------------------------------------

st.markdown(
    '<div class="section-title">Single Product vs Multi Product Customers</div>',
    unsafe_allow_html=True
)

st.markdown(
    """
    <p style="color:#A5A5BA; font-size:14px;">
        Compare customers holding exactly one product
        with customers holding more than one product.
    </p>
    """,
    unsafe_allow_html=True
)

# Prepare comparison chart data
comparison_chart = single_multi_summary[
    [
        "ProductGroup",
        "TotalCustomers",
        "ChurnRate",
        "RetentionRate"
    ]
].copy()

comparison_chart = comparison_chart.rename(columns={
    "ProductGroup": "Customer Group",
    "ChurnRate": "Churn Rate (%)",
    "RetentionRate": "Retention Rate (%)"
})

# Convert data into long format
comparison_chart_long = comparison_chart.melt(
    id_vars=["Customer Group", "TotalCustomers"],
    value_vars=["Churn Rate (%)", "Retention Rate (%)"],
    var_name="Customer Status",
    value_name="Percentage"
)

# Create grouped horizontal bar chart
comparison_chart_visual = (
    alt.Chart(comparison_chart_long)
    .mark_bar(
        cornerRadiusEnd=5,
        height=22
    )
    .encode(
        x=alt.X(
            "Percentage:Q",
            title="Percentage (%)",
            scale=alt.Scale(domain=[0, 100])
        ),
        y=alt.Y(
            "Customer Group:N",
            title=None,
            sort=["Single Product", "Multi Product"]
        ),
        yOffset=alt.YOffset("Customer Status:N"),
        color=alt.Color(
            "Customer Status:N",
            scale=alt.Scale(
                domain=["Churn Rate (%)", "Retention Rate (%)"],
                range=["#DB2777", "#2563EB"]
            ),
            legend=alt.Legend(title=None)
        ),
        tooltip=[
            "Customer Group:N",
            "Customer Status:N",
            alt.Tooltip("Percentage:Q", format=".2f"),
            alt.Tooltip(
                "TotalCustomers:Q",
                title="Total Customers"
            )
        ]
    )
    .properties(
        height=180,
        background="transparent"
    )
    .configure_view(strokeOpacity=0)
    .configure_axis(
        labelColor="#A5A5BA",
        titleColor="#A5A5BA",
        gridColor="#34354B"
    )
    .configure_legend(labelColor="#A5A5BA")
)

st.markdown('<div class="chart-card">', unsafe_allow_html=True)

st.altair_chart(
    comparison_chart_visual,
    use_container_width=True
)

st.markdown('</div>', unsafe_allow_html=True)

# Display customer counts
comparison_sample_sizes = " | ".join(
    f"{row.ProductGroup}: {int(row.TotalCustomers):,} customers"
    for row in single_multi_summary.itertuples()
)

st.caption("Customer counts: " + comparison_sample_sizes)

# --------------------------------------------------
# 15. PRODUCT COUNT VS ENGAGEMENT
# --------------------------------------------------

st.markdown(
    '<div class="section-title">Product Count vs Customer Engagement</div>',
    unsafe_allow_html=True
)

st.markdown(
    """
    <p style="color:#A5A5BA; font-size:14px;">
        Examine how active and inactive customer groups
        perform across different product counts.
    </p>
    """,
    unsafe_allow_html=True
)

engagement_display = product_engagement[
    [
        "NumOfProducts",
        "EngagementStatus",
        "TotalCustomers",
        "ChurnedCustomers",
        "ChurnRate",
        "RetentionRate"
    ]
].copy()

engagement_display.columns = [
    "Number of Products",
    "Engagement Status",
    "Total Customers",
    "Churned Customers",
    "Churn Rate (%)",
    "Retention Rate (%)"
]

engagement_display["Churn Rate (%)"] = (
    engagement_display["Churn Rate (%)"].map(
        lambda value: f"{value:.2f}%"
    )
)

engagement_display["Retention Rate (%)"] = (
    engagement_display["Retention Rate (%)"].map(
        lambda value: f"{value:.2f}%"
    )
)

st.markdown(
    engagement_display.to_html(
        index=False,
        classes="custom-table",
        border=0
    ),
    unsafe_allow_html=True
)


# --------------------------------------------------
# 16. CHURN CONTRIBUTION BY PRODUCT COUNT
# --------------------------------------------------

st.markdown(
    '<div class="section-title">Contribution to Total Customer Churn</div>',
    unsafe_allow_html=True
)

st.markdown(
    """
    <p style="color:#A5A5BA; font-size:14px;">
        Identify how much each product-count group contributes
        to the bank's total number of churned customers.
    </p>
    """,
    unsafe_allow_html=True
)

contribution_display = churn_contribution[
    [
        "NumOfProducts",
        "TotalCustomers",
        "ChurnedCustomers",
        "ChurnContribution"
    ]
].copy()

contribution_display.columns = [
    "Number of Products",
    "Total Customers",
    "Churned Customers",
    "Contribution to Total Churn (%)"
]

contribution_display["Contribution to Total Churn (%)"] = (
    contribution_display[
        "Contribution to Total Churn (%)"
    ].map(
        lambda value: f"{value:.2f}%"
    )
)

st.markdown(
    contribution_display.to_html(
        index=False,
        classes="custom-table",
        border=0
    ),
    unsafe_allow_html=True
)


# --------------------------------------------------
# 17. KEY BUSINESS INSIGHTS
# --------------------------------------------------

st.markdown(
    '<div class="section-title">Key Business Insights</div>',
    unsafe_allow_html=True
)

highest_churn_group = product_churn.loc[
    product_churn["ChurnRate"].idxmax()
]

lowest_churn_group = product_churn.loc[
    product_churn["ChurnRate"].idxmin()
]

highest_contribution_group = churn_contribution.loc[
    churn_contribution["ChurnContribution"].idxmax()
]

churn_gap = abs(
    single_product_churn - multi_product_churn
)

insights = [
    (
        "Product portfolio distribution",
        f"The bank has {product_distribution.shape[0]} different "
        "product-count groups in the dataset. "
        "Customer distribution varies across these groups."
    ),
    (
        "Highest churn group",
        f"Customers holding {int(highest_churn_group['NumOfProducts'])} "
        f"products have the highest observed churn rate of "
        f"{highest_churn_group['ChurnRate']:.2f}%, "
        f"based on {int(highest_churn_group['TotalCustomers']):,} customers."
    ),
    (
        "Lowest churn group",
        f"Customers holding {int(lowest_churn_group['NumOfProducts'])} "
        f"products have the lowest observed churn rate of "
        f"{lowest_churn_group['ChurnRate']:.2f}%."
    ),
    (
        "Single vs multi-product comparison",
        f"The difference in churn rates between single-product "
        f"and multi-product customers is {churn_gap:.2f} "
        "percentage points."
    ),
    (
        "Largest churn contribution",
        f"Customers holding "
        f"{int(highest_contribution_group['NumOfProducts'])} products "
        f"contribute {highest_contribution_group['ChurnContribution']:.2f}% "
        "of all churned customers."
    )
]

for heading, description in insights:

    st.markdown(
        f'<div class="insight-card">'
        f'<div style="color:#C4B5FD; font-size:14px; '
        f'font-weight:800; margin-bottom:6px;">'
        f'{heading}'
        f'</div>'
        f'<div style="font-size:14px;">'
        f'{description}'
        f'</div>'
        f'</div>',
        unsafe_allow_html=True
    )


# --------------------------------------------------
# 18. RETENTION RECOMMENDATIONS
# --------------------------------------------------

st.markdown(
    '<div class="section-title">Retention Strategy Recommendations</div>',
    unsafe_allow_html=True
)

recommendations = [
    (
        "Investigate high-churn product groups",
        "Study the customer experience, pricing, service quality, "
        "and needs of customers in groups with high observed churn."
    ),
    (
        "Understand single-product customers",
        "Identify whether single-product customers have unmet needs "
        "and whether relevant additional services could improve "
        "their relationship with the bank."
    ),
    (
        "Strengthen customer engagement",
        "Monitor inactive customers and introduce suitable "
        "engagement activities to understand and address their needs."
    ),
    (
        "Review product suitability",
        "Recommend additional banking products only when they "
        "provide genuine value to the customer."
    ),
    (
        "Monitor churn contribution",
        "Prioritise investigation of groups that contribute a large "
        "share of total churn, not just groups with high churn rates."
    )
]

for heading, description in recommendations:

    st.markdown(
        f'<div class="insight-card">'
        f'<div style="color:#6EE7B7; font-size:14px; '
        f'font-weight:800; margin-bottom:6px;">'
        f'{heading}'
        f'</div>'
        f'<div style="font-size:14px;">'
        f'{description}'
        f'</div>'
        f'</div>',
        unsafe_allow_html=True
    )


# --------------------------------------------------
# 19. IMPORTANT DATA LIMITATIONS
# --------------------------------------------------

st.markdown(
    '<div class="section-title">Important Data Limitations</div>',
    unsafe_allow_html=True
)

with st.expander("Read Data Limitations"):

    st.markdown("""
    - NumOfProducts represents the number of products held by a customer.
      It does not identify the actual product names or types.

    - Product holdings do not necessarily represent actual product usage.

    - The analysis describes historical customer records,
      not future customer behaviour.

    - Observed relationships between product count and churn
      do not prove that product count causes customer churn.

    - The single-product and multi-product comparison is descriptive,
      not proof that owning more products improves retention.

    - Very small product-count groups can have unstable churn rates.

    - This page does not predict future customer churn.
    """)


# --------------------------------------------------
# 20. PAGE FOOTER
# --------------------------------------------------

st.markdown(
    """
    <div style="
        border-top:1px solid #34354B;
        margin-top:40px;
        padding:20px 5px;
        text-align:center;
        color:#9292A8;
        font-size:11px;
    ">
        PRODUCT UTILIZATION ANALYSIS |
        CUSTOMER ANALYTICS & RETENTION STRATEGY
    </div>
    """,
    unsafe_allow_html=True
)
