
import sys
from pathlib import Path

import altair as alt
import pandas as pd
import streamlit as st

# ==========================================
# 1. PROJECT CONFIGURATION
# ==========================================

PROJECT_ROOT = Path(__file__).resolve().parents[2]

if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from src.data.preprocessing import load_and_validate_data
from src.features.feature_engineering import create_customer_features
from app.components.sidebar import render_sidebar

st.set_page_config(
    page_title="Customer Risk Analysis",
    page_icon="⚠️",
    layout="wide"
)


# ==========================================
# 2. LOAD CUSTOMER DATA
# ==========================================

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

required_columns = [
    "CustomerId",
    "Age",
    "Geography",
    "NumOfProducts",
    "IsActiveMember",
    "Exited"
]

missing_columns = [
    column for column in required_columns
    if column not in df.columns
]

if missing_columns:
    st.error(
        f"Missing required columns: {', '.join(missing_columns)}"
    )
    st.stop()


# ==========================================
# 3. SHARED SIDEBAR
# ==========================================

render_sidebar()



# ==========================================
# 4. PAGE HEADER
# ==========================================


# ==========================================
# 4. PAGE HEADER
# ==========================================

st.title("⚠️ Customer Risk Analysis")

st.markdown(
    '<div style="'
    'background:linear-gradient(135deg,#171825,#25213D);'
    'padding:20px 25px;'
    'border-radius:12px;'
    'border:1px solid #34354B;'
    'margin-bottom:25px;'
    '">'
    '<div style="'
    'color:#A5A5BA;'
    'font-size:14px;'
    '">'
    'Identify customer segments with elevated historical churn, '
    'understand risk patterns, and support better retention decisions.'
    '</div>'
    '</div>',
    unsafe_allow_html=True
)


# ==========================================
# 5. PREPARE RISK ANALYSIS DATA
# ==========================================

total_customers = len(df)

total_churned = int(df["Exited"].sum())

overall_churn_rate = (
    total_churned / total_customers * 100
    if total_customers > 0 else 0
)

# Inactive customers
inactive_df = df[df["IsActiveMember"] == 0]

inactive_count = len(inactive_df)

inactive_churn_rate = (
    inactive_df["Exited"].mean() * 100
    if inactive_count > 0 else 0
)

# Active customers
active_df = df[df["IsActiveMember"] == 1]

active_count = len(active_df)

active_churn_rate = (
    active_df["Exited"].mean() * 100
    if active_count > 0 else 0
)

# Customers with 3 or more products
high_product_df = df[df["NumOfProducts"] >= 3]

high_product_count = len(high_product_df)

high_product_churn_rate = (
    high_product_df["Exited"].mean() * 100
    if high_product_count > 0 else 0
)


# ==========================================
# 6. CUSTOMER RISK SNAPSHOT
# ==========================================

st.markdown("## Customer Risk Snapshot")

st.caption(
    "Overview of customer churn and groups showing elevated historical risk."
)

kpi_cards = [
    {
        "label": "TOTAL CUSTOMERS",
        "value": f"{total_customers:,}",
        "description": "Customers in dataset",
        "color": "#A78BFA"
    },
    {
        "label": "OVERALL CHURN RATE",
        "value": f"{overall_churn_rate:.2f}%",
        "description": f"{total_churned:,} customers left",
        "color": "#F472B6"
    },
    {
        "label": "INACTIVE CUSTOMER CHURN",
        "value": f"{inactive_churn_rate:.2f}%",
        "description": f"{inactive_count:,} inactive customers",
        "color": "#F59E0B"
    },
    {
        "label": "3+ PRODUCT CUSTOMER CHURN",
        "value": f"{high_product_churn_rate:.2f}%",
        "description": f"{high_product_count:,} customers in this group",
        "color": "#38BDF8"
    }
]

kpi_columns = st.columns(4)

for column, item in zip(kpi_columns, kpi_cards):

    with column:
        st.markdown(
            f'<div style="'
            f'background:linear-gradient(145deg,#202133,#191A2A);'
            f'border:1px solid #34354B;'
            f'border-radius:12px;'
            f'padding:22px 18px;'
            f'min-height:145px;'
            f'">'
            f'<div style="'
            f'color:#A5A5BA;'
            f'font-size:11px;'
            f'font-weight:800;'
            f'letter-spacing:1px;'
            f'margin-bottom:15px;'
            f'">{item["label"]}</div>'
            f'<div style="'
            f'color:#F5F3FF;'
            f'font-size:29px;'
            f'font-weight:800;'
            f'margin-bottom:10px;'
            f'">{item["value"]}</div>'
            f'<div style="'
            f'background:{item["color"]};'
            f'width:42px;'
            f'height:3px;'
            f'border-radius:5px;'
            f'margin-bottom:10px;'
            f'"></div>'
            f'<div style="'
            f'color:#9292A8;'
            f'font-size:12px;'
            f'">{item["description"]}</div>'
            f'</div>',
            unsafe_allow_html=True
        )

st.markdown("")
st.divider()



# ==========================================
# 7. AGE-BASED CHURN ANALYSIS
# ==========================================

st.markdown("## Age-Based Risk Analysis")

age_df = df.copy()

age_bins = [0, 30, 40, 50, 60, float("inf")]

age_labels = [
    "Under 30",
    "30–39",
    "40–49",
    "50–59",
    "60+"
]

age_df["AgeGroup"] = pd.cut(
    age_df["Age"],
    bins=age_bins,
    labels=age_labels,
    right=False
)

age_summary = (
    age_df.groupby("AgeGroup", observed=False)
    .agg(
        TotalCustomers=("CustomerId", "count"),
        ChurnedCustomers=("Exited", "sum")
    )
    .reset_index()
)

age_summary["ChurnRate"] = (
    age_summary["ChurnedCustomers"]
    / age_summary["TotalCustomers"].replace(0, pd.NA)
    * 100
).fillna(0)

age_chart = (
    alt.Chart(age_summary)
    .mark_bar(
        cornerRadiusEnd=5,
        color="#DB2777"
    )
    .encode(
        x=alt.X(
            "AgeGroup:N",
            title="Customer Age Group",
            sort=age_labels
        ),
        y=alt.Y(
            "ChurnRate:Q",
            title="Churn Rate (%)"
        ),
        tooltip=[
            alt.Tooltip("AgeGroup:N", title="Age Group"),
            alt.Tooltip(
                "TotalCustomers:Q",
                title="Customers",
                format=","
            ),
            alt.Tooltip(
                "ChurnedCustomers:Q",
                title="Churned",
                format=","
            ),
            alt.Tooltip(
                "ChurnRate:Q",
                title="Churn Rate",
                format=".2f"
            )
        ]
    )
    .properties(
        height=320,
        background="transparent"
    )
    .configure_view(strokeOpacity=0)
    .configure_axis(
        labelColor="#A5A5BA",
        titleColor="#A5A5BA",
        gridColor="#34354B"
    )
)

with st.container(border=True):
    st.altair_chart(
        age_chart,
        use_container_width=True
    )

st.caption(
    "Age groups help identify which customer generations "
    "show higher historical churn."
)


# ==========================================
# 8. GEOGRAPHICAL CHURN ANALYSIS
# ==========================================

st.markdown("## Geographical Risk Analysis")

geo_summary = (
    df.groupby("Geography")
    .agg(
        TotalCustomers=("CustomerId", "count"),
        ChurnedCustomers=("Exited", "sum")
    )
    .reset_index()
)

geo_summary["ChurnRate"] = (
    geo_summary["ChurnedCustomers"]
    / geo_summary["TotalCustomers"].replace(0, pd.NA)
    * 100
).fillna(0)

geo_chart = (
    alt.Chart(geo_summary)
    .mark_bar(
        cornerRadiusEnd=5,
        color="#7C3AED"
    )
    .encode(
        y=alt.Y(
            "Geography:N",
            title=None,
            sort="-x"
        ),
        x=alt.X(
            "ChurnRate:Q",
            title="Churn Rate (%)"
        ),
        tooltip=[
            alt.Tooltip("Geography:N"),
            alt.Tooltip(
                "TotalCustomers:Q",
                title="Customers",
                format=","
            ),
            alt.Tooltip(
                "ChurnedCustomers:Q",
                title="Churned",
                format=","
            ),
            alt.Tooltip(
                "ChurnRate:Q",
                title="Churn Rate",
                format=".2f"
            )
        ]
    )
    .properties(
        height=250,
        background="transparent"
    )
    .configure_view(strokeOpacity=0)
    .configure_axis(
        labelColor="#A5A5BA",
        titleColor="#A5A5BA",
        gridColor="#34354B"
    )
)

with st.container(border=True):
    st.altair_chart(
        geo_chart,
        use_container_width=True
    )


# ==========================================
# 9. PRODUCT-BASED RISK ANALYSIS
# ==========================================

st.markdown("## Product-Based Risk Analysis")

product_summary = (
    df.groupby("NumOfProducts")
    .agg(
        TotalCustomers=("CustomerId", "count"),
        ChurnedCustomers=("Exited", "sum")
    )
    .reset_index()
    .sort_values("NumOfProducts")
)

product_summary["ChurnRate"] = (
    product_summary["ChurnedCustomers"]
    / product_summary["TotalCustomers"].replace(0, pd.NA)
    * 100
).fillna(0)

product_summary["ProductGroup"] = (
    product_summary["NumOfProducts"].astype(str)
    + " Products"
)

product_chart = (
    alt.Chart(product_summary)
    .mark_bar(
        cornerRadiusEnd=5,
        color="#F59E0B"
    )
    .encode(
        x=alt.X(
            "ProductGroup:N",
            title="Number of Products",
            sort="ascending"
        ),
        y=alt.Y(
            "ChurnRate:Q",
            title="Churn Rate (%)"
        ),
        tooltip=[
            alt.Tooltip("ProductGroup:N"),
            alt.Tooltip(
                "TotalCustomers:Q",
                title="Customers",
                format=","
            ),
            alt.Tooltip(
                "ChurnedCustomers:Q",
                title="Churned",
                format=","
            ),
            alt.Tooltip(
                "ChurnRate:Q",
                title="Churn Rate",
                format=".2f"
            )
        ]
    )
    .properties(
        height=300,
        background="transparent"
    )
    .configure_view(strokeOpacity=0)
    .configure_axis(
        labelColor="#A5A5BA",
        titleColor="#A5A5BA",
        gridColor="#34354B"
    )
)

with st.container(border=True):
    st.altair_chart(
        product_chart,
        use_container_width=True
    )

st.caption(
    "Product groups with very small customer counts should be "
    "interpreted carefully, even when their churn rate is high."
)


# ==========================================
# 10. CUSTOMER ENGAGEMENT RISK
# ==========================================

st.markdown("## Engagement-Based Risk Analysis")

engagement_summary = (
    df.groupby("IsActiveMember")
    .agg(
        TotalCustomers=("CustomerId", "count"),
        ChurnedCustomers=("Exited", "sum")
    )
    .reset_index()
)

engagement_summary["EngagementStatus"] = (
    engagement_summary["IsActiveMember"]
    .map({
        0: "Inactive",
        1: "Active"
    })
)

engagement_summary["ChurnRate"] = (
    engagement_summary["ChurnedCustomers"]
    / engagement_summary["TotalCustomers"].replace(0, pd.NA)
    * 100
).fillna(0)

engagement_chart = (
    alt.Chart(engagement_summary)
    .mark_bar(
        cornerRadiusEnd=5
    )
    .encode(
        x=alt.X(
            "EngagementStatus:N",
            title="Engagement Status",
            sort=["Active", "Inactive"]
        ),
        y=alt.Y(
            "ChurnRate:Q",
            title="Churn Rate (%)"
        ),
        color=alt.Color(
            "EngagementStatus:N",
            scale=alt.Scale(
                domain=["Active", "Inactive"],
                range=["#2563EB", "#DB2777"]
            ),
            legend=None
        ),
        tooltip=[
            alt.Tooltip("EngagementStatus:N"),
            alt.Tooltip(
                "TotalCustomers:Q",
                title="Customers",
                format=","
            ),
            alt.Tooltip(
                "ChurnedCustomers:Q",
                title="Churned",
                format=","
            ),
            alt.Tooltip(
                "ChurnRate:Q",
                title="Churn Rate",
                format=".2f"
            )
        ]
    )
    .properties(
        height=300,
        background="transparent"
    )
    .configure_view(strokeOpacity=0)
    .configure_axis(
        labelColor="#A5A5BA",
        titleColor="#A5A5BA",
        gridColor="#34354B"
    )
)

with st.container(border=True):
    st.altair_chart(
        engagement_chart,
        use_container_width=True
    )




# ==========================================
# 11. HIGH-RISK CUSTOMER SEGMENTS
# ==========================================

st.markdown("## High-Risk Customer Segments")

st.caption(
    "Segments are ranked by observed historical churn rate. "
    "Customer counts are included for context."
)

risk_segments = []

segment_definitions = [
    ("AgeGroup", "Age Group", age_df),
    ("Geography", "Geography", df),
    ("NumOfProducts", "Number of Products", df),
    ("EngagementStatus", "Engagement Status", df)
]

engagement_df = df.copy()
engagement_df["EngagementStatus"] = (
    engagement_df["IsActiveMember"]
    .map({0: "Inactive", 1: "Active"})
)

segment_definitions[-1] = (
    "EngagementStatus",
    "Engagement Status",
    engagement_df
)

for column, label, segment_data in segment_definitions:

    grouped = (
        segment_data.groupby(column, observed=False)
        .agg(
            TotalCustomers=("CustomerId", "count"),
            ChurnedCustomers=("Exited", "sum")
        )
        .reset_index()
    )

    grouped["ChurnRate"] = (
        grouped["ChurnedCustomers"]
        / grouped["TotalCustomers"].replace(0, pd.NA)
        * 100
    ).fillna(0)

    for _, row in grouped.iterrows():

        if pd.isna(row[column]):
            continue

        risk_segments.append({
            "Risk Factor": label,
            "Segment": str(row[column]),
            "Total Customers": int(row["TotalCustomers"]),
            "Churned Customers": int(row["ChurnedCustomers"]),
            "Churn Rate (%)": float(row["ChurnRate"])
        })


# Create the risk table
risk_table = pd.DataFrame(risk_segments)

risk_table = risk_table.sort_values(
    "Churn Rate (%)",
    ascending=False
).reset_index(drop=True)


# Prepare table rows
table_rows = ""

for _, row in risk_table.iterrows():

    table_rows += (
        '<tr>'
        f'<td>{row["Risk Factor"]}</td>'
        f'<td>{row["Segment"]}</td>'
        f'<td>{row["Total Customers"]:,}</td>'
        f'<td>{row["Churned Customers"]:,}</td>'
        f'<td>{row["Churn Rate (%)"]:.2f}%</td>'
        '</tr>'
    )


# Display styled HTML table

st.markdown(
    '<style>'
    '.risk-table-wrapper {'
    'width:100%;'
    'overflow-x:auto;'
    'border:1px solid #34354B;'
    'border-radius:10px;'
    'margin-top:12px;'
    '}'
    '.risk-table {'
    'width:100%;'
    'border-collapse:collapse;'
    'background:#191A2A;'
    'color:#F5F3FF;'
    'font-size:12px;'
    'line-height:1.2;'
    '}'
    '.risk-table th {'
    'background:#303148;'
    'color:#C4B5FD;'
    'font-weight:800;'
    'text-align:left;'
    'padding:9px 12px;'
    'border:1px solid #414259;'
    'white-space:nowrap;'
    '}'
    '.risk-table td {'
    'padding:8px 12px;'
    'border:1px solid #414259;'
    'color:#E5E7EB;'
    'white-space:nowrap;'
    '}'
    '.risk-table tbody tr:nth-child(odd) {'
    'background:#191A2A;'
    '}'
    '.risk-table tbody tr:nth-child(even) {'
    'background:#26283B;'
    '}'
    '.risk-table tbody tr:hover {'
    'background:#303148;'
    '}'
    '</style>'
    '<div class="risk-table-wrapper">'
    '<table class="risk-table">'
    '<thead><tr>'
    '<th>Risk Factor</th>'
    '<th>Customer Segment</th>'
    '<th>Total Customers</th>'
    '<th>Churned Customers</th>'
    '<th>Churn Rate (%)</th>'
    '</tr></thead>'
    f'<tbody>{table_rows}</tbody>'
    '</table>'
    '</div>',
    unsafe_allow_html=True
)





# ==========================================
# 12. AUTOMATIC BUSINESS INSIGHTS
# ==========================================

st.markdown("## Key Risk Insights")

highest_age = age_summary.loc[
    age_summary["ChurnRate"].idxmax()
]

highest_geo = geo_summary.loc[
    geo_summary["ChurnRate"].idxmax()
]

highest_product = product_summary.loc[
    product_summary["ChurnRate"].idxmax()
]

insights = [
    (
        "Engagement Risk",
        f"Inactive customers have a churn rate of "
        f"{inactive_churn_rate:.2f}%, compared with "
        f"{active_churn_rate:.2f}% among active customers."
    ),
    (
        "Age-Based Risk",
        f"The {highest_age['AgeGroup']} age group has the highest "
        f"observed churn rate at {highest_age['ChurnRate']:.2f}%."
    ),
    (
        "Geographical Risk",
        f"{highest_geo['Geography']} has the highest observed "
        f"geographical churn rate at {highest_geo['ChurnRate']:.2f}%."
    ),
    (
        "Product-Based Risk",
        f"Customers holding {int(highest_product['NumOfProducts'])} "
        f"products have the highest product-group churn rate at "
        f"{highest_product['ChurnRate']:.2f}%."
    )
]

for heading, description in insights:

    st.markdown(
        f'<div style="'
        f'background:#202133;'
        f'border:1px solid #34354B;'
        f'border-left:4px solid #A78BFA;'
        f'border-radius:10px;'
        f'padding:16px 20px;'
        f'margin-bottom:12px;'
        f'">'
        f'<div style="color:#C4B5FD;'
        f'font-size:14px;font-weight:800;'
        f'margin-bottom:6px;">'
        f'{heading}'
        f'</div>'
        f'<div style="color:#D1D1E0;font-size:14px;">'
        f'{description}'
        f'</div>'
        f'</div>',
        unsafe_allow_html=True
    )


# ==========================================
# 13. RETENTION RECOMMENDATIONS
# ==========================================

st.markdown("## Recommended Retention Actions")

recommendations = [
    (
        "Improve Customer Engagement",
        "Identify inactive customers and consider personalized "
        "communication, relevant offers, and feedback collection."
    ),
    (
        "Investigate High-Churn Age Groups",
        "Study the needs and service experiences of age groups "
        "showing elevated churn before designing targeted campaigns."
    ),
    (
        "Review Geographical Differences",
        "Investigate whether service quality, customer needs, "
        "or regional business practices explain geographical differences."
    ),
    (
        "Investigate Product Usage",
        "Understand why some product groups show high churn. "
        "Do not assume that holding more products automatically "
        "means stronger customer loyalty."
    )
]

for heading, description in recommendations:

    st.markdown(
        f'<div style="'
        f'background:#172B2A;'
        f'border:1px solid #28504A;'
        f'border-left:4px solid #10B981;'
        f'border-radius:10px;'
        f'padding:16px 20px;'
        f'margin-bottom:12px;'
        f'">'
        f'<div style="color:#6EE7B7;'
        f'font-size:14px;font-weight:800;'
        f'margin-bottom:6px;">'
        f'{heading}'
        f'</div>'
        f'<div style="color:#D1D1E0;font-size:14px;">'
        f'{description}'
        f'</div>'
        f'</div>',
        unsafe_allow_html=True
    )


# ==========================================
# 14. DATA LIMITATIONS
# ==========================================

st.markdown("## Analysis Limitations")

with st.expander("Important considerations before making decisions"):

    st.markdown(
        """
        - **Historical analysis:** These results describe past customer
          behavior. They do not predict future churn.
        - **No individual prediction:** This dashboard identifies
          customer segments, not the probability that a specific
          customer will leave.
        - **Association, not causation:** A high churn rate in a
          segment does not prove that the segment characteristic
          caused customers to leave.
        - **Product information:** The dataset records the number
          of products, not the actual products or how frequently
          customers use them.
        - **Sample size:** Very small customer groups can show
          extreme churn rates. Always consider their customer count.
        - **Engagement measurement:** IsActiveMember is a limited
          indicator of engagement, not a complete measure of
          customer activity.
        """
    )


# ==========================================
# 15. FOOTER
# ==========================================

st.divider()

st.caption(
    "Customer Risk Analysis | European Bank Customer Dataset | "
    "Historical Churn Analysis"
)
