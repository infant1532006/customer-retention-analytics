
import sys
from pathlib import Path
from app.components.sidebar import render_sidebar
import streamlit as st
import pandas as pd

# --------------------------------------------------
# 1. PROJECT PATH CONFIGURATION
# --------------------------------------------------

PROJECT_ROOT = Path(__file__).resolve().parents[2]

if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))


# --------------------------------------------------
# 2. IMPORT BACKEND MODULES
# --------------------------------------------------

from src.data.preprocessing import load_and_validate_data
from src.features.feature_engineering import create_customer_features


# --------------------------------------------------
# 3. PAGE CONFIGURATION
# --------------------------------------------------

st.set_page_config(
    page_title="Engagement Overview",
    page_icon="👥",
    layout="wide"
)
# Render shared sidebar
render_sidebar()

# --------------------------------------------------
# 4. CUSTOM DESIGN
# --------------------------------------------------

st.markdown("""
<style>
/* SIDEBAR DESIGN */

.sidebar-brand {
    display: flex;
    align-items: center;
    gap: 12px;
    padding: 15px 5px 12px 5px;
}

.sidebar-logo {
    width: 48px;
    height: 48px;
    min-width: 48px;
    display: flex;
    align-items: center;
    justify-content: center;
    border-radius: 14px;
    background: linear-gradient(135deg, #7C3AED, #2563EB);
    font-size: 25px;
}

.brand-title, .brand-subtitle {
    font-size: 14px;
    font-weight: 800;
    color: #F5F3FF;
}

.sidebar-description, .sidebar-section {
    color: #A78BFA;
    font-size: 10px;
    font-weight: 700;
    padding: 10px 5px;
}
.stApp {
    background: linear-gradient(135deg, #11121B, #151626);
    color: #F5F3FF;
}

.block-container {
    max-width: 1450px;
    padding-top: 2rem;
    padding-bottom: 3rem;
}

.metric-card {
    background: linear-gradient(145deg, #222338, #1B1C2B);
    border: 1px solid #34354B;
    padding: 18px;
    border-radius: 14px;
}
.kpi-card {
    background: linear-gradient(145deg, #25263B, #1B1C2B);
    border: 1px solid #3B3C55;
    border-radius: 16px;
    padding: 22px 20px;
    min-height: 125px;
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
    font-size: 30px;
    font-weight: 800;
}

.kpi-accent {
    width: 38px;
    height: 4px;
    border-radius: 5px;
    background: #8B5CF6;
    margin-top: 12px;
}
.section-title {
    font-size: 22px;
    font-weight: 800;
    color: #F5F3FF;
    margin-top: 25px;
    margin-bottom: 15px;
}

.insight-card {
    background: #202132;
    border: 1px solid #34354B;
    border-left: 4px solid #8B5CF6;
    border-radius: 10px;
    padding: 16px;
    margin-bottom: 12px;
    color: #E5E7EB;
}
/* CUSTOM DATA TABLE */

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

/* =========================================
   CUSTOMER ENGAGEMENT TABLE
========================================= */

.engagement-table,
.actions-table {
    width: 100%;
    border-collapse: separate;
    border-spacing: 0;
    background: #1B1C2B;
    border: 1px solid #383950;
    border-radius: 12px;
    overflow: hidden;
    margin: 12px 0 24px 0;
}

.engagement-table th,
.actions-table th {
    background: #30314A;
    color: #C4B5FD;
    font-size: 12px;
    font-weight: 700;
    text-align: left;
    padding: 14px 16px;
    border-bottom: 1px solid #454660;
    white-space: nowrap;
}

.engagement-table td,
.actions-table td {
    color: #E5E7EB;
    font-size: 13px;
    padding: 15px 16px;
    border-bottom: 1px solid #34354B;
    vertical-align: middle;
}

.engagement-table tr:last-child td,
.actions-table tr:last-child td {
    border-bottom: none;
}

.engagement-table tr:hover,
.actions-table tr:hover {
    background: #292A40;
}

/* Engagement status labels */

.status-pill {
    display: inline-block;
    padding: 5px 11px;
    border-radius: 20px;
    font-size: 11px;
    font-weight: 700;
}

.status-active {
    color: #6EE7B7;
    background: rgba(16, 185, 129, 0.14);
    border: 1px solid rgba(16, 185, 129, 0.35);
}

.status-inactive {
    color: #FCA5A5;
    background: rgba(239, 68, 68, 0.14);
    border: 1px solid rgba(239, 68, 68, 0.35);
}

/* Percentage progress bar */

.share-track {
    width: 120px;
    height: 7px;
    background: #383950;
    border-radius: 10px;
    overflow: hidden;
    display: inline-block;
    vertical-align: middle;
    margin-right: 9px;
}

.share-fill {
    height: 100%;
    border-radius: 10px;
}

.share-active {
    background: #10B981;
}

.share-inactive {
    background: #F59E0B;
}

/* Business action priority */

.priority-pill {
    display: inline-block;
    padding: 5px 10px;
    border-radius: 6px;
    font-size: 10px;
    font-weight: 800;
    letter-spacing: 0.5px;
}

.priority-high {
    color: #FCA5A5;
    background: rgba(239, 68, 68, 0.15);
}

.priority-medium {
    color: #FCD34D;
    background: rgba(245, 158, 11, 0.15);
}

.priority-low {
    color: #6EE7B7;
    background: rgba(16, 185, 129, 0.15);
}

.table-wrapper {
    width: 100%;
    overflow-x: auto;
}

</style>
""", unsafe_allow_html=True)


# --------------------------------------------------
# 5. LOAD CUSTOMER DATA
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


try:

    df = load_customer_data()

except Exception as error:

    st.error(f"Customer data loading failed: {error}")
    st.stop()


# --------------------------------------------------
# 6. VALIDATE REQUIRED COLUMNS
# --------------------------------------------------

required_columns = [
    "CustomerId",
    "IsActiveMember",
    "Exited"
]

missing_columns = [
    column for column in required_columns
    if column not in df.columns
]

if missing_columns:

    st.error(f"Missing required columns: {missing_columns}")
    st.stop()


# --------------------------------------------------
# 7. MAIN PAGE HEADER
# --------------------------------------------------

st.title("👥 Customer Engagement Overview")

st.markdown(
    """
    <div style="background-color:#202132; padding:20px; border-radius:12px;">
        <p style="color:#A5A5BA; font-size:15px;">
            Understand customer activity.
            Discover engagement patterns.
            Strengthen customer retention.
        </p>
        <span style="color:#6EE7B7; font-weight:bold;">
            ● ENGAGEMENT ANALYSIS
        </span>
    </div>
    """,
    unsafe_allow_html=True
)



# --------------------------------------------------
# 8. ENGAGEMENT CALCULATIONS
# --------------------------------------------------

total_customers = len(df)

active_df = df[df["IsActiveMember"] == 1]

inactive_df = df[df["IsActiveMember"] == 0]

active_customers = len(active_df)

inactive_customers = len(inactive_df)

active_percentage = (
    active_customers / total_customers * 100
    if total_customers else 0
)

inactive_percentage = (
    inactive_customers / total_customers * 100
    if total_customers else 0
)

active_churn_rate = (
    active_df["Exited"].mean() * 100
    if active_customers else 0
)

inactive_churn_rate = (
    inactive_df["Exited"].mean() * 100
    if inactive_customers else 0
)

overall_churn_rate = (
    df["Exited"].mean() * 100
    if total_customers else 0
)

churn_difference = inactive_churn_rate - active_churn_rate


# --------------------------------------------------
# 9. ENGAGEMENT PERFORMANCE
# --------------------------------------------------

st.markdown(
    '<div class="section-title">Engagement Performance</div>',
    unsafe_allow_html=True
)

col1, col2, col3, col4 = st.columns(4)

kpi_data = [
    ("Total Customers", f"{total_customers:,}"),
    ("Active Customers", f"{active_customers:,}"),
    ("Inactive Customers", f"{inactive_customers:,}"),
    ("Active Customer %", f"{active_percentage:.2f}%")
]

for col, (label, value) in zip(
    [col1, col2, col3, col4],
    kpi_data
):
    with col:
        st.markdown(
            f"""
            <div class="kpi-card">
                <div class="kpi-label">{label}</div>
                <div class="kpi-value">{value}</div>
                <div class="kpi-accent"></div>
            </div>
            """,
            unsafe_allow_html=True
        )


# --------------------------------------------------
# 10. CUSTOMER ENGAGEMENT DISTRIBUTION
# --------------------------------------------------

st.markdown(
    '<div class="section-title">Customer Engagement Distribution</div>',
    unsafe_allow_html=True
)

engagement_summary = pd.DataFrame({
    "Engagement Status": ["Active", "Inactive"],
    "Customer Count": [
        active_customers,
        inactive_customers
    ],
    "Customer Percentage (%)": [
        f"{active_percentage:.2f}%",
        f"{inactive_percentage:.2f}%"
    ]
})

engagement_html = engagement_summary.to_html(
    index=False,
    classes="custom-table",
    border=0
)

st.markdown(
    engagement_html,
    unsafe_allow_html=True
)

# --------------------------------------------------
# 11. CHURN COMPARISON
# --------------------------------------------------

st.markdown(
    '<div class="section-title">Engagement vs Customer Churn</div>',
    unsafe_allow_html=True
)

churn_comparison = pd.DataFrame({
    "Customer Group": [
        "Active Customers",
        "Inactive Customers",
        "All Customers"
    ],
    "Customer Count": [
        active_customers,
        inactive_customers,
        total_customers
    ],
    "Churn Rate (%)": [
        f"{active_churn_rate:.2f}%",
        f"{inactive_churn_rate:.2f}%",
        f"{overall_churn_rate:.2f}%"
    ]
})

churn_html = churn_comparison.to_html(
    index=False,
    classes="custom-table",
    border=0
)

st.markdown(
    churn_html,
    unsafe_allow_html=True
)

col1, col2 = st.columns(2)

with col1:
    st.markdown(
        f"""
        <div class="kpi-card">
            <div class="kpi-label">Active Customer Churn Rate</div>
            <div class="kpi-value">{active_churn_rate:.2f}%</div>
            <div style="color:#6EE7B7; font-size:12px; font-weight:700; margin-top:10px;">
                ● LOWER CHURN
            </div>
            <div style="width:38px; height:4px; border-radius:5px; background:#10B981; margin-top:12px;"></div>
        </div>
        """,
        unsafe_allow_html=True
    )

with col2:
    st.markdown(
        f"""
        <div class="kpi-card">
            <div class="kpi-label">Inactive Customer Churn Rate</div>
            <div class="kpi-value">{inactive_churn_rate:.2f}%</div>
            <div style="color:#FCA5A5; font-size:12px; font-weight:700; margin-top:10px;">
                ● HIGHER CHURN (+{churn_difference:.2f} percentage points)
            </div>
            <div style="width:38px; height:4px; border-radius:5px; background:#EF4444; margin-top:12px;"></div>
        </div>
        """,
        unsafe_allow_html=True
    )


# --------------------------------------------------
# 12. BUSINESS INSIGHTS
# --------------------------------------------------

st.markdown(
    '<div class="section-title">Key Business Insights</div>',
    unsafe_allow_html=True
)

if inactive_churn_rate > active_churn_rate:

    st.markdown(f"""
    <div class="insight-card">
        <b>1. Higher Churn Among Inactive Customers</b><br><br>
        Inactive customers have a churn rate of
        <b>{inactive_churn_rate:.2f}%</b>, compared with
        <b>{active_churn_rate:.2f}%</b> among active customers.
        The difference is {churn_difference:.2f} percentage points.
    </div>
    """, unsafe_allow_html=True)

else:

    st.markdown("""
    <div class="insight-card">
        <b>1. Engagement and Churn Pattern</b><br><br>
        Inactive customers do not have a higher observed churn rate
        than active customers in this dataset.
    </div>
    """, unsafe_allow_html=True)


st.markdown(f"""
<div class="insight-card">
    <b>2. Customer Activity Distribution</b><br><br>
    {active_percentage:.2f}% of customers are active,
    while {inactive_percentage:.2f}% are inactive.
</div>
""", unsafe_allow_html=True)


st.markdown(f"""
<div class="insight-card">
    <b>3. Overall Customer Churn</b><br><br>
    The overall customer churn rate is
    {overall_churn_rate:.2f}%.
    Customer engagement should be monitored as part of
    the bank's retention strategy.
</div>
""", unsafe_allow_html=True)


# --------------------------------------------------
# 13. BUSINESS RECOMMENDATIONS
# --------------------------------------------------

st.markdown(
    '<div class="section-title">Recommended Business Actions</div>',
    unsafe_allow_html=True
)

recommendations = pd.DataFrame({

    "Recommended Action": [
        "Identify inactive customers",
        "Develop engagement campaigns",
        "Monitor customer activity",
        "Evaluate retention performance"
    ],

    "Business Objective": [
        "Identify customers requiring additional attention",
        "Encourage meaningful customer interactions",
        "Track changes in customer activity",
        "Measure improvements in customer retention"
    ]

})

st.dataframe(
    recommendations,
    use_container_width=True,
    hide_index=True
)


# --------------------------------------------------
# 14. DATA LIMITATIONS
# --------------------------------------------------

with st.expander("Important Data Limitations"):

    st.markdown("""
    - IsActiveMember is a basic activity indicator.
    - It does not represent every aspect of customer engagement.
    - This analysis describes historical customer records.
    - Observed relationships do not prove causation.
    - Campaign effectiveness cannot be measured without campaign data.
    - This page does not predict future customer churn.
    """)


# --------------------------------------------------
# 15. FOOTER
# --------------------------------------------------

st.divider()

st.caption(
    "Customer Engagement Overview | Unified Mentor Project"
)
